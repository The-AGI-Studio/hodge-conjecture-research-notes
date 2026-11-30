"""Audit the marked degree-two equations against the six-point replay."""

import argparse
import ast
from itertools import combinations_with_replacement, permutations
from pathlib import Path
import sys

# Earlier calculation files keep their public locations at the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import weil_conjugate_divisors as extension
import weil_jacobian_divisors as jac
import weil_mixed_theta as base


def subtract(a, b):
    return jac.add(a, jac.neg(b))


def divide(a, b):
    return jac.mul(a, jac.inverse(b))


def multiply(*entries):
    result = 1
    for entry in entries:
        result = jac.mul(result, entry)
    return result


def reduce_quotient(point):
    """Reduce the affine, zero and infinity charts of the proper family."""
    x, y, z = point
    if z == 0:
        w = 0
        r = multiply(divide(x, y), divide(x, y))
        u = multiply(2, jac.add(multiply(w, w), r))
        v = multiply(4, w, jac.add(multiply(w, w), r))
    else:
        t = divide(multiply(jac.ETA, y), z)
        s = multiply(base.I, divide(x, z), divide(x, z))
        if t == 0:
            jac.require(s in (1, jac.neg(1)), "unexpected zero chart")
            return None if s == 1 else (0, 0)
        u = divide(multiply(2, jac.add(1, s)), multiply(t, t))
        v = divide(multiply(4, jac.add(1, s)), multiply(t, t, t))
    scale = jac.add(1, base.I)
    return divide(u, multiply(scale, scale)), divide(v, multiply(scale, scale, scale))


def matching_normal(pair, line):
    first, second = pair
    if first == second:
        raw = tuple(multiply(entry, entry, entry) for entry in first)
    else:
        raw = tuple(subtract(multiply(first[j], second[k]), multiply(first[k], second[j]))
                    for j, k in ((1, 2), (2, 0), (0, 1)))
    return any(line) and any(raw) and all(
        multiply(raw[j], line[k]) == multiply(raw[k], line[j])
        for j, k in ((1, 2), (2, 0), (0, 1))
    )


def determinant(rows):
    """Use the permutation formula for a three-row determinant."""
    value = 0
    for order in permutations(range(3)):
        inversions = sum(order[j] > order[k] for j in range(3) for k in range(j + 1, 3))
        term = multiply(*(rows[j][order[j]] for j in range(3)))
        value = jac.add(value, jac.neg(term) if inversions % 2 else term)
    return value


def read_replay(path):
    rows = path.read_text(encoding="utf-8-sig").splitlines()
    expected_counts = (
        "Point difference norm candidates and exact matches: 3 0",
        "Norm-compatible pairs, matching lines, exact tangencies: 5481 3 0",
        "Triple norms, exact base-field triple points: 131 6",
        "Residual degree bound after base-field points: 0",
        "Fourth-translate comparisons and matches: 0 0",
    )
    jac.require(all(line in rows for line in expected_counts), "six-point replay counts differ")
    triples = []
    for line in rows:
        if line.startswith("Base-field triple: "):
            data, stated = line.removeprefix("Base-field triple: ").split(" determinant: ")
            divisors, lines = data.split(" lines: ")
            triples.append((ast.literal_eval(divisors), ast.literal_eval(lines), int(stated)))
    jac.require(len(triples) == 6 and len({row[0][0] for row in triples}) == 6,
                "six distinct replay points are required")
    return triples


def extra_norm_check(base_points, fourths, targets, labels):
    """Count the six requested fourth norms and one known occupied norm."""
    counts = dict.fromkeys(targets, 0)
    first_coordinates = {norm[0] for norm in targets}
    base_norms = [
        tuple(labels[reduce_quotient(point[j:] + point[:j])] for j in range(3))
        for point in base_points
    ]
    for left, right in combinations_with_replacement(base_norms, 2):
        norm = tuple(base.plus(a, b) for a, b in zip(left, right, strict=True))
        if norm in counts:
            counts[norm] += 1
    for point in extension.extension_curve_points(fourths):
        if point >= extension.frobenius(point):
            continue
        first = labels[extension.elliptic_trace(reduce_quotient(point))]
        if first not in first_coordinates:
            continue
        norm = (first,) + tuple(
            labels[extension.elliptic_trace(reduce_quotient(point[j:] + point[:j]))]
            for j in (1, 2)
        )
        if norm in counts:
            counts[norm] += 1
    return tuple(counts[target] for target in targets)



def main():
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("replay", type=Path, help="stdout from weil_theta_triple.py")
    options.add_argument("--reverse-q", action="store_true",
                         help="substitute the opposite Q in the same class comparison")
    args = options.parse_args()
    triples = read_replay(args.replay)

    base_points = base.fermat_points(jac.FOURTHS)
    for point in base_points:
        for j in range(3):
            rotated = point[j:] + point[:j]
            jac.require(reduce_quotient(rotated) == base.quotient(rotated, jac.ETA),
                        "proper-family and finite quotient differ on a rational point")
    print("Rational quotient comparisons:", len(base_points) * 3)

    a = (5, 5)
    b = (base.neg(a[0]), base.mul(base.I, a[1]))
    two_b = base.elliptic_add(b, b)
    three_b = base.elliptic_add(two_b, b)
    p_coordinates = (a, a, a)
    q_coordinates = (b, two_b, three_b)
    pq_coordinates = tuple(map(base.elliptic_add, p_coordinates, q_coordinates))
    print("Elliptic coordinates of P, Q, P+Q:", p_coordinates, q_coordinates, pq_coordinates)

    def shift_fibres(coordinates):
        points = ()
        for j, point in enumerate(coordinates):
            argument = base.multiples(point, 4)[3]
            fibre = jac.pullback(j, argument)
            jac.require(all(reduce_quotient(value[j:] + value[:j]) == argument for value in fibre),
                        "a pullback point disagrees with the proper-family quotient")
            points += fibre
        return points

    origins = shift_fibres((None,) * 3)
    p_fibres = shift_fibres(p_coordinates)
    pq_fibres = shift_fibres(pq_coordinates)
    q_used = q_coordinates
    if args.reverse_q:
        q_used = tuple((x, base.neg(y)) for x, y in q_coordinates)
    q_fibres = shift_fibres(q_used)
    jac.require(len(origins) == len(p_fibres) == len(q_fibres) == len(pq_fibres) == 6,
                "wrong pullback degree")
    print("Pullback points counted with multiplicity for O, P, Q, P+Q:", (6, 6, 6, 6))

    fourths = extension.extension_fourths()
    section = extension.extension_sections(fourths)
    for j, ((start, at_p, at_q), lines, recorded) in enumerate(triples, 1):
        for pair, line in zip((start, at_p, at_q), lines, strict=True):
            jac.require(matching_normal(pair, line), "recorded tangent line differs")
            jac.require(all(jac.curve_value(point) == 0 for point in pair), "off-curve support")
            jac.require(sorted(map(extension.frobenius, pair)) == sorted(pair),
                        "degree-two divisor is not defined over the base field")
            for point in pair:
                for k in range(3):
                    rotated = point[k:] + point[:k]
                    jac.require(reduce_quotient(rotated) == extension.quotient(rotated),
                                "quotient differs on a certificate support point")
        left = start + origins
        p_nullity = jac.nullity(jac.section_matrix(left, at_p + p_fibres, section))
        q_nullity = jac.nullity(jac.section_matrix(left, at_q + q_fibres, section))
        observed = determinant(lines)
        print(f"Triple {j}: P nullity {p_nullity}; Q nullity {q_nullity}; determinant {observed}")
        jac.require((p_nullity, q_nullity) == (1, 1),
                    f"triple {j} fails a specialized class equality")
        jac.require(observed == recorded != 0, f"triple {j} has a different determinant")


    labels = base.elliptic_labels(base.elliptic_points())
    shift_labels = tuple(map(labels.__getitem__, pq_coordinates))

    def norm_of_divisor(pair):
        first, second = pair
        if extension.frobenius(first) != first:
            return tuple(labels[extension.elliptic_trace(reduce_quotient(first[j:] + first[:j]))]
                         for j in range(3))
        return tuple(labels[base.elliptic_add(reduce_quotient(first[j:] + first[:j]),
                                              reduce_quotient(second[j:] + second[:j]))]
                     for j in range(3))

    norms = tuple(norm_of_divisor(row[0][0]) for row in triples)
    wanted = tuple(tuple(base.plus(a, base.scale(b, -1)) for a, b in zip(norm, shift_labels, strict=True))
                   for norm in norms)
    counts = extra_norm_check(base_points, fourths, wanted + (norms[0],), labels)
    print("Fourth-norm hits for six triples, followed by an occupied norm:", counts)
    jac.require(counts[:-1] == (0,) * 6 and counts[-1] > 0, "fourth norm check differs")



if __name__ == "__main__":
    main()
