"""Compare the surviving split divisor pairs in the full reduced Fermat Jacobian."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement

import weil_mixed_theta as base


SIZE = base.Q
SQUARES = base.roots_table(2)
FOURTHS = base.roots_table(4)
NONSQUARE = next(x for x in range(1, SIZE) if not SQUARES[x])
ETA = 73


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def add(a, b):
    return base.add(a % SIZE, b % SIZE) + SIZE * base.add(a // SIZE, b // SIZE)


def neg(a):
    return base.neg(a % SIZE) + SIZE * base.neg(a // SIZE)


def mul(a, b):
    if a < SIZE and b < SIZE:
        return base.mul(a, b)
    y, x = divmod(a, SIZE)
    v, u = divmod(b, SIZE)
    real = base.add(base.mul(x, u), base.mul(NONSQUARE, base.mul(y, v)))
    imag = base.add(base.mul(x, v), base.mul(y, u))
    return real + SIZE * imag


def inverse(a):
    if a < SIZE:
        return base.inv(a)
    y, x = divmod(a, SIZE)
    norm = base.add(base.power(x, 2), base.neg(base.mul(NONSQUARE, base.power(y, 2))))
    reciprocal = base.inv(norm)
    return base.mul(x, reciprocal) + SIZE * base.mul(base.neg(y), reciprocal)


def affine(point):
    unit = inverse(point[2] or point[1])
    return tuple(mul(coordinate, unit) for coordinate in point)


def curve_value(point):
    x, y, z = (mul(c, c) for c in point)
    return add(add(mul(x, x), mul(y, y)), mul(z, z))


@cache
def pullback(index, point):
    if point is None:
        fibre = [(x, 0, 1) for x in FOURTHS[base.neg(1)] if base.quotient((x, 0, 1), ETA) is None]
    else:
        x, y = point
        c = base.add(1, base.I)
        u, v = base.mul(base.power(c, 2), x), base.mul(base.power(c, 3), y)
        t = base.divide(base.mul(2, u), v)
        s = base.add(base.divide(base.mul(u, base.power(t, 2)), 2), base.neg(1))
        x_squared = base.divide(s, base.I)
        if SQUARES[x_squared]:
            root = SQUARES[x_squared][0]
        else:
            root = SIZE * SQUARES[base.divide(x_squared, NONSQUARE)][0]
        yy = base.divide(t, ETA)
        fibre = [(root, yy, 1), (neg(root), yy, 1)]
        require(mul(root, root) == x_squared, "quadratic pullback coordinate")
        # Check both sides of the original quotient equations, including the sign of y.
        den = base.mul(base.mul(ETA, yy), c)
        for xx, _, _ in fibre:
            num = add(1, mul(base.I, mul(xx, xx)))
            require(mul(2, num) == base.mul(x, base.power(den, 2))
                    and mul(4, num) == base.mul(y, base.power(den, 3)), "pullback quotient")
    require(len(fibre) == 2 and all(curve_value(pt) == 0 for pt in fibre), "degree-two fibre")
    return tuple(affine(pt[-index:] + pt[:-index]) for pt in fibre)


@cache
def line_section(y):
    if y is None:
        return Counter((x, 1, 0) for x in FOURTHS[base.neg(1)])
    roots = FOURTHS[base.neg(base.add(base.power(y, 4), 1))]
    if roots == [0]:
        return Counter({(0, y, 1): 4})
    require(len(roots) == 4, "horizontal line through a rational point splits")
    return Counter((x, y, 1) for x in roots)


def truncated_product(left, right):
    result = [0] * len(left)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right[:len(left) - i]):
                if y:
                    result[i + j] = add(result[i + j], mul(x, y))
    return result


def fourth(series):
    square = truncated_product(series, series)
    return truncated_product(square, square)


@cache
def jet_rows(point, length, degree):
    chart = 2 if point[2] else 1
    dependent = next(i for i, value in enumerate(point) if i != chart and value)
    free = next(i for i in range(3) if i not in (chart, dependent))
    one = [1] + [0] * (length - 1)
    coords = [[value] + [0] * (length - 1) for value in point]
    if length > 1:
        coords[free][1] = 1
        target = fourth(coords[free])
        value = point[dependent]
        reciprocal = inverse(mul(4, mul(mul(value, value), value)))
        for n in range(1, length):
            known = fourth(coords[dependent])[n]
            coords[dependent][n] = mul(neg(add(target[n], known)), reciprocal)
    powers = []
    for coordinate in coords:
        series = [one]
        for _ in range(degree):
            series.append(truncated_product(series[-1], coordinate))
        powers.append(series)
    monomials = [truncated_product(truncated_product(powers[0][i], powers[1][j]),
                                   powers[2][degree - i - j])
                 for i in range(min(4, degree + 1)) for j in range(degree - i + 1)]
    return tuple(zip(*monomials))


def section_matrix(a, b, section=line_section):
    require(len(a) == len(b), "comparison divisors have the same degree")
    line_powers = {}
    for point, count in Counter(a).items():
        y = point[1] if point[2] else None
        multiplicity = section(y)[point]
        copies = (count + multiplicity - 1) // multiplicity
        line_powers[y] = max(line_powers.get(y, 0), copies)
    degree = sum(line_powers.values())
    if degree < 2:
        line_powers[None] = line_powers.get(None, 0) + 2 - degree
        degree = 2
    zeros = Counter()
    for y, copies in line_powers.items():
        for point, count in section(y).items():
            zeros[point] += copies * count
    zeros.subtract(a)
    require(min(zeros.values()) >= 0, "denominator vanishes on the first divisor")
    zeros.update(b)
    require(zeros.total() == 4 * degree, "total jet multiplicity")
    return [row for point, count in sorted(zeros.items()) if count
            for row in jet_rows(point, count, degree)]


def matrix_rank(rows):
    pivots = {}
    for row in rows:
        row = list(row)
        for i, value in enumerate(row):
            if not value:
                continue
            if i not in pivots:
                reciprocal = inverse(value)
                pivots[i] = [mul(x, reciprocal) for x in row]
                break
            for j in range(i + 1, len(row)):
                row[j] = add(row[j], neg(mul(value, pivots[i][j])))
    return len(pivots)


def nullity(rows):
    result = len(rows[0]) - matrix_rank(rows)
    require(result in (0, 1), "degree-zero section dimension")
    return result


def run_control(claim_wrong_shift_matches, print_matrices):
    a, b = (5, 5), (14, 95)
    d0 = ((60, 0, 1), (320, 0, 1))
    ds = (((180, 13, 1), (200, 13, 1)), ((180, 247, 1), (200, 247, 1)),
          ((100, 240, 1), (280, 240, 1)))
    first = d0 + pullback(0, None)
    matrices = [section_matrix(first, divisor + pullback(0, shift))
                for divisor, shift in zip(ds, (a, b, base.elliptic_add(a, b)), strict=True)]
    results = [nullity(matrix) for matrix in matrices]
    require(results == [1, 1, 1], f"published nonempty control nullities: {results}")
    print("Published nonempty control nullities:", results)
    wrong = section_matrix(first, ds[0] + pullback(0, b))
    wrong_nullity = nullity(wrong)
    if claim_wrong_shift_matches:
        require(wrong_nullity == 1, "deliberately false class equality after switching the first shift")
    require(wrong_nullity == 0, f"switched first-shift nullity: {wrong_nullity}")
    print("Switched first-shift nullity:", wrong_nullity)
    if print_matrices:
        for matrix in [*matrices, wrong]:
            print(matrix)


def run_mixed(show_pairs):
    elliptic = base.elliptic_points()
    labels = base.elliptic_labels(elliptic)
    by_label = {v: k for k, v in labels.items()}
    markings = [a for a in elliptic[1:] if base.marking_polynomial(a[0]) == 0]
    points = base.fermat_points(FOURTHS)
    images = {pt: tuple(c for j in range(3)
                        for c in labels[base.quotient(pt[j:] + pt[:j], ETA)]) for pt in points}
    pairs = defaultdict(list)
    for first, second in combinations_with_replacement(points, 2):
        pairs[base.plus(images[first], images[second])].append((first, second))
    require((len(markings), len(points), sum(map(len, pairs.values())), len(pairs))
            == (16, 476, 113526, 112012), "Cycle 36 enumeration reproduced")
    print("Markings, rational points, split divisors, distinct norms:", 16, 476, 113526, 112012)
    origins = sum((pullback(j, None) for j in range(3)), ())
    norm_counts, base_counts, complete_counts = [], [], []
    comparisons, passes = [0, 0, 0], [0, 0, 0]
    for a in markings:
        A, B = labels[a], labels[base.cm(a)]
        p, q = A * 3, B + base.scale(B, 2) + base.scale(B, 3)
        shifts = (p, q, base.plus(p, q))
        residues = tuple(base.scale(s, -1) for s in shifts)
        # Multiplication by 3 inverts multiplication by 2 on 5-torsion.
        pullbacks = [sum((pullback(j, by_label[base.scale(shift[2*j:2*j+2], 3)])
                          for j in range(3)), ()) for shift in shifts]
        norms = bases = complete = 0
        for norm, divisors in pairs.items():
            partners = [pairs.get(base.plus(norm, residue)) for residue in residues]
            if not all(partners):
                continue
            norms += 1
            for divisor in divisors:
                bases += 1
                counts = []
                for j, (choices, pull) in enumerate(zip(partners, pullbacks, strict=True)):
                    valid = 0
                    for choice in choices:
                        comparisons[j] += 1
                        result = nullity(section_matrix(divisor + origins, choice + pull))
                        if show_pairs:
                            print(f"marking={a} shift={j + 1} base={divisor}"
                                  f" partner={choice} nullity={result}")
                        valid += result
                    passes[j] += valid
                    counts.append(valid)
                complete += counts[0] * counts[1] * counts[2]
        norm_counts.append(norms)
        base_counts.append(bases)
        complete_counts.append(complete)
        print("marking", a, "norms, base divisors, complete tuples:", norms, bases, complete)
    require(sorted(norm_counts) == [0]*4 + [1]*4 + [2]*2 + [5]*2 + [7]*4,
            "Cycle 36 per-marking survivor distribution reproduced")
    require((sum(norm_counts), sum(base_counts), sum(complete_counts)) == (46, 46, 0),
            "unexpected number of triples, bases or complete tuples")
    require(comparisons == [46, 46, 46] and passes == [4, 2, 10],
            "unexpected numbers of mixed comparisons or equalities")
    print("total norm triples, base divisors, complete tuples:",
          sum(norm_counts), sum(base_counts), sum(complete_counts))
    print("comparisons by shift:", comparisons, "equalities:", passes)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--claim-wrong-shift-matches", action="store_true")
    parser.add_argument("--control-matrices", action="store_true")
    parser.add_argument("--show-pairs", action="store_true")
    args = parser.parse_args()
    run_control(args.claim_wrong_shift_matches, args.control_matrices)
    run_mixed(args.show_pairs)


if __name__ == "__main__":
    main()
