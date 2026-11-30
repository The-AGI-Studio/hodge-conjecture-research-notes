"""Test the geometry of three theta translates for the (5, 5) residual marking."""

from argparse import ArgumentParser
from collections import defaultdict
from functools import cache

import weil_conjugate_divisors as extension
import weil_jacobian_divisors as jac
import weil_mixed_theta as base
from weil_jacobian_divisors import add, inverse, mul, neg, require


def difference(a, b):
    return add(a, neg(b))


@cache
def gauss_line(divisor):
    (x, y, z), (u, v, w) = divisor
    if (x, y, z) == (u, v, w):
        coefficients = tuple(mul(mul(c, c), c) for c in (x, y, z))
    else:
        coefficients = (difference(mul(y, w), mul(z, v)),
                        difference(mul(z, u), mul(x, w)),
                        difference(mul(x, v), mul(y, u)))
    leading = inverse(next(c for c in coefficients if c))
    return tuple(mul(c, leading) for c in coefficients)


def normal_determinant(lines):
    (a, b, c), (d, e, f), (g, h, i) = lines
    return add(difference(mul(a, difference(mul(e, i), mul(f, h))),
                          mul(b, difference(mul(d, i), mul(f, g)))),
               mul(c, difference(mul(d, h), mul(e, g))))


def run_control(claim_transverse):
    first = ((60, 0, 1), (73, 0, 1))
    second = ((60, 0, 1), (307, 0, 1))
    equal = gauss_line(first) == gauss_line(second)
    require(first != second and equal and gauss_line(first) == (0, 1, 0),
            "shared line for distinct control divisors")
    print("Nontransverse control:", first, second, gauss_line(first), flush=True)
    if claim_transverse:
        require(not equal, "deliberately false claim of distinct control lines")


def shift_divisor(norm, by_label):
    return sum((jac.pullback(j, by_label[base.scale(norm[2*j:2*j+2], 3)])
                for j in range(3)), ())


def point_difference_candidates(norm, labels):
    images = defaultdict(list)
    for point in base.fermat_points(jac.FOURTHS):
        image = tuple(c for j in range(3)
                      for c in labels[base.quotient(point[j:] + point[:j], jac.ETA)])
        images[image].append(point)
    return [(a, b) for image, points in images.items() for a in points
            for b in images.get(base.plus(image, base.scale(norm, -1)), ())]


def run():
    elliptic = base.elliptic_points()
    require(len(elliptic) == 400, "elliptic point count gives Frobenius trace -38")
    labels = base.elliptic_labels(elliptic)
    by_label = {value: point for point, value in labels.items()}
    a = (5, 5)
    require(base.marking_polynomial(a[0]) == 0 and base.multiples(a, 6)[-1] is None,
            "selected marking parameter lies on the nonzero five-torsion")
    p = labels[a] * 3
    b = labels[base.cm(a)]
    q = b + base.scale(b, 2) + base.scale(b, 3)
    origins = sum((jac.pullback(j, None) for j in range(3)), ())
    p_pull, q_pull = (shift_divisor(shift, by_label) for shift in (p, q))
    pq = base.plus(p, q)
    pq_negative = base.scale(pq, -1)
    pq_pull = shift_divisor(pq, by_label)
    roots = extension.extension_fourths()
    section = extension.extension_sections(roots)
    pairs = extension.degree_two_norms(roots, labels)

    def same_class(first, second, pulled):
        return jac.nullity(jac.section_matrix(first + origins, second + pulled, section)) == 1

    diffs = point_difference_candidates(p, labels)
    exact_diffs = sum(same_class((a,), (b,), p_pull) for a, b in diffs)
    print("Point difference norm candidates and exact matches:", len(diffs), exact_diffs, flush=True)
    require(not exact_diffs, "the selected shift is a difference of two rational points")

    # The hyperflex line X = 73 Z cuts 4 times the point (73, 0, 1).
    require(base.power(73, 4) == base.neg(1), "rational hyperflex coefficient")
    p_negative, q_negative = base.scale(p, -1), base.scale(q, -1)
    norm_pairs = tangent_pairs = exact_tangencies = triple_norms = triple_pairs = 0
    outside_example = None
    inside_examples = []
    for norm in base.screen_norms(pairs, (p_negative,)):
        p_choices = pairs[base.plus(norm, p_negative)]
        q_choices = pairs.get(base.plus(norm, q_negative), ())
        triple_norms += bool(q_choices)
        for first in pairs[norm]:
            first_normal = gauss_line(first)
            for partner in p_choices:
                norm_pairs += 1
                same_line = first_normal == gauss_line(partner)
                tangent_pairs += same_line
                if not (same_line or q_choices or outside_example is None):
                    continue
                if not same_class(first, partner, p_pull):
                    continue
                exact_tangencies += same_line
                q_hits = [s for s in q_choices if same_class(first, s, q_pull)]
                if q_hits:
                    triple_pairs += len(q_hits)
                    inside_examples.extend((norm, first, partner, s) for s in q_hits)
                elif outside_example is None:
                    outside_example = (norm, first, partner, len(q_choices))

    print("Norm-compatible pairs, matching lines, exact tangencies:",
          norm_pairs, tangent_pairs, exact_tangencies, flush=True)
    print("Pair point outside the third translate:", outside_example, flush=True)
    print("Triple norms, exact base-field triple points:", triple_norms, triple_pairs, flush=True)
    require(exact_tangencies == 0, "the two theta translates have a rational tangency")
    require(outside_example is not None, "no pair point outside the third translate was found")
    require(len({first for _, first, _, _ in inside_examples}) == triple_pairs,
            "triple points have distinct base divisors")
    fourth_comparisons = fourth_matches = 0
    for norm, *divisors in inside_examples:
        lines = tuple(map(gauss_line, divisors))
        det = normal_determinant(lines)
        require(det != 0, "triple point has independent tangent normals")
        fourth = pairs.get(base.plus(norm, pq_negative), ())
        fourth_comparisons += len(fourth)
        fourth_matches += sum(same_class(divisors[0], option, pq_pull) for option in fourth)
        print("Base-field triple:", divisors, "lines:", lines, "determinant:", det, flush=True)
    residue_bound = 6 - triple_pairs
    require(0 <= residue_bound <= 6, "base-field point count exceeds the length of six")
    print("Residual degree bound after base-field points:", residue_bound, flush=True)
    print("Fourth-translate comparisons and matches:", fourth_comparisons, fourth_matches, flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--claim-control-transverse", action="store_true")
    args = parser.parse_args()
    run_control(args.claim_control_transverse)
    run()


if __name__ == "__main__":
    main()
