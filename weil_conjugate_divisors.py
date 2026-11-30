"""Search all rational degree-two divisors in the characteristic-19 Fermat model."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement

import weil_jacobian_divisors as jac
import weil_mixed_theta as base
from weil_jacobian_divisors import ETA, SIZE, add, inverse, mul, neg, require


def conjugate(a):
    return a % SIZE + SIZE * base.neg(a // SIZE)


def frobenius(point):
    return tuple(map(conjugate, point))


def square(a):
    return mul(a, a)


def extension_fourths():
    roots = defaultdict(list)
    for a in range(SIZE * SIZE):
        roots[square(square(a))].append(a)
    return roots


def extension_curve_points(roots):
    for y in range(SIZE * SIZE):
        for x in roots.get(neg(add(square(square(y)), 1)), ()):
            yield x, y, 1
    for x in roots[neg(1)]:
        yield x, 1, 0


def quotient(point):
    x, y, z = point
    numerator = add(square(z), mul(base.I, square(x)))
    if not y:
        return None if numerator else (0, 0)
    den_inv = inverse(mul(mul(ETA, y), base.add(1, base.I)))
    den_sq = square(den_inv)
    return (mul(mul(2, numerator), den_sq),
            mul(mul(mul(4, z), numerator), mul(den_sq, den_inv)))


def elliptic_trace(point):
    """Add an elliptic point to its field conjugate by the exact chord law."""
    if point is None:
        return None
    x, y = point
    u, v = conjugate(x), conjugate(y)
    if x == u:
        if not add(y, v):
            return None
        require(y == v, "equal abscissae have equal or opposite ordinates")
        slope = mul(add(mul(3, square(x)), neg(1)), inverse(mul(2, y)))
    else:
        slope = mul(add(v, neg(y)), inverse(add(u, neg(x))))
    xx = add(square(slope), neg(add(x, u)))
    yy = add(mul(slope, add(x, neg(xx))), neg(y))
    require(xx < SIZE and yy < SIZE, "elliptic trace is rational")
    return xx, yy


def orbit_norm(point, labels):
    return tuple(c for index in range(3)
                 for c in labels[elliptic_trace(quotient(point[index:] + point[:index]))])


def degree_two_norms(roots, labels):
    pairs = defaultdict(list)
    rational = base.fermat_points(jac.FOURTHS)
    images = {point: tuple(c for index in range(3)
                           for c in labels[base.quotient(point[index:] + point[:index], ETA)])
              for point in rational}
    for first, second in combinations_with_replacement(rational, 2):
        pairs[base.plus(images[first], images[second])].append((first, second))
    total_points = fixed = nonsplit = 0
    for point in extension_curve_points(roots):
        total_points += 1
        other = frobenius(point)
        if point == other:
            fixed += 1
        elif point < other:
            nonsplit += 1
            pairs[orbit_norm(point, labels)].append((point, other))
    require((total_points, fixed, nonsplit) == (128156, len(rational), 63840),
            "extension point and Frobenius orbit counts")
    require(sum(map(len, pairs.values())) == 177366 and len(pairs) == 174100,
            "degree-two divisor and norm counts")
    print("Extension points, fixed points, conjugate pairs:", total_points, fixed, nonsplit)
    print("Rational degree-two divisors, distinct norms:", sum(map(len, pairs.values())), len(pairs))
    return pairs


def extension_sections(roots):
    @cache
    def section(y):
        if y is None:
            return Counter((x, 1, 0) for x in roots[neg(1)])
        values = roots.get(neg(add(square(square(y)), 1)), ())
        if values == [0]:
            return Counter({(0, y, 1): 4})
        require(len(values) == 4, "line through an extension point has four simple roots")
        return Counter((x, y, 1) for x in values)
    return section


def nonsplit_control(pairs, section, labels, false):
    a, b = (5, 5), (14, 95)
    plus = base.elliptic_add
    a_plus_b = plus(a, b)
    shifts = (None, a, b, a_plus_b)
    negative = tuple(None if e is None else (e[0], base.neg(e[1])) for e in shifts)
    for point in labels:
        targets = tuple(plus(point, e) for e in negative)
        if any(e is not None and (not e[0] or not e[1]) for e in targets):
            continue
        divisors = [tuple(sorted(jac.pullback(0, e))) for e in targets]
        if any(x != frobenius(x) for x, _ in divisors):
            break
    else:
        raise ArithmeticError("No nonsplit pullback control")

    def normalized_image(divisor):
        first, second = divisor
        if first != frobenius(first):
            return orbit_norm(first, labels)
        return tuple(c for index in range(3) for c in labels[plus(
            base.quotient(first[index:] + first[:index], ETA),
            base.quotient(second[index:] + second[:index], ETA))])

    norms = [normalized_image(divisor) for divisor in divisors]
    require(all(divisor in pairs[norm] for divisor, norm in zip(divisors, norms, strict=True)),
            "all four explicit control divisors are present")
    differences = tuple(base.scale(labels[e] + base.ZERO + base.ZERO, -2) for e in shifts[1:])
    control_survives = norms[0] in base.screen_norms(pairs, differences)
    require(control_survives, "nonsplit pullback control survives the norm comparison")
    start = divisors[0] + jac.pullback(0, None)
    checks = [jac.nullity(jac.section_matrix(start, divisor + jac.pullback(0, shift), section))
              for divisor, shift in zip(divisors[1:], shifts[1:], strict=True)]
    require(checks == [1, 1, 1], "all three nonsplit control equalities")
    print("Nonsplit control elliptic base and four fibres:", point, divisors)
    print("Nonsplit control nullities:", checks)
    if false:
        require(not all(checks), "deliberately false emptiness of the nonsplit control")


def mixed_search(pairs, section, labels):
    origins = sum((jac.pullback(j, None) for j in range(3)), ())
    by_label = {value: point for point, value in labels.items()}
    markings = [a for a in labels if a is not None and base.marking_polynomial(a[0]) == 0]
    require(len(markings) == 16, "all 16 markings are present")
    totals = [0, 0, 0]
    comparisons, passed = [0, 0, 0], [0, 0, 0]
    for a in markings:
        p = labels[a] * 3
        b = labels[base.cm(a)]
        q = b + base.scale(b, 2) + base.scale(b, 3)
        shifts = (p, q, base.plus(p, q))
        residues = tuple(base.scale(s, -1) for s in shifts)
        translated = [sum((jac.pullback(j, by_label[base.scale(s[2*j:2*j+2], 3)])
                           for j in range(3)), ()) for s in shifts]
        norms = bases = solutions = 0
        for norm in base.screen_norms(pairs, residues):
            norms += 1
            partners = [pairs[base.plus(norm, residue)] for residue in residues]
            for divisor in pairs[norm]:
                bases += 1
                hits = []
                for j, (choices, pull) in enumerate(zip(partners, translated, strict=True)):
                    valid = []
                    for choice in choices:
                        comparisons[j] += 1
                        if jac.nullity(jac.section_matrix(divisor + origins, choice + pull, section)):
                            valid.append(choice)
                    passed[j] += len(valid)
                    hits.append(valid)
                count = len(hits[0]) * len(hits[1]) * len(hits[2])
                solutions += count
                if count:
                    print("Exact mixed witness:", a, divisor, hits[0][0], hits[1][0], hits[2][0])
        print("Marking", a, "norms, bases, complete tuples:", norms, bases, solutions)
        for j, value in enumerate((norms, bases, solutions)):
            totals[j] += value
    print("Total norms, bases, complete tuples:", totals)
    print("Full comparisons:", comparisons, "equalities:", passed)
    require(totals == [124, 124, 0] and comparisons == [124, 124, 124]
            and passed == [16, 14, 12], "mixed comparison counts match the report")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--claim-nonsplit-control-empty", action="store_true")
    args = parser.parse_args()
    jac.run_control(False, False)
    roots = extension_fourths()
    labels = base.elliptic_labels(base.elliptic_points())
    pairs = degree_two_norms(roots, labels)
    sections = extension_sections(roots)
    nonsplit_control(pairs, sections, labels, args.claim_nonsplit_control_empty)
    mixed_search(pairs, sections, labels)


if __name__ == "__main__":
    main()
