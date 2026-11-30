"""Check two fourth theta translates at a second marked place above 19."""

from argparse import ArgumentParser

from check_all_fourth_theta_shifts import count_partners
from weil_theta_triple import gauss_line, normal_determinant, point_difference_candidates, shift_divisor
import weil_conjugate_divisors as extension
import weil_jacobian_divisors as jac
import weil_mixed_theta as base


ORIGINAL = (5, 5)
SECOND_PLACE = (5, 14)
QUARTER_TURN = (14, 95)


def verify_residue(a):
    x, y = a
    f = base.add(base.mul(base.mul(x, x), x), base.neg(x))
    jac.require(base.mul(y, y) == f, "the proposed height fails the elliptic equation")
    jac.require(base.marking_polynomial(x) == 0, "the proposed x is not a marked root")
    derivative = 0
    for coefficient in (8, 0, -72, 0, -104, 0, 104, 0):
        derivative = base.add(base.mul(derivative, x), coefficient % 19)
    determinant = base.mul(derivative, base.mul(2, y))
    jac.require(determinant != 0 and base.mul(jac.ETA, jac.ETA) == base.I,
                "the residue point fails the etale Jacobian check")
    jac.require(base.multiples(a, 6)[-1] is None and base.cm(a) not in base.multiples(a, 5),
                "the residue point and its CM image must form a five-torsion basis")
    print("Marked point, CM point, derivative, determinant:", a, base.cm(a), derivative, determinant)


def find_triples(p, q, labels, pairs, section, origins):
    by_label = {label: point for point, label in labels.items()}
    p_pull = shift_divisor(p, by_label)
    q_pull = shift_divisor(q, by_label)
    p_negative, q_negative = base.scale(p, -1), base.scale(q, -1)

    def same_class(first, second, pulled):
        matrix = jac.section_matrix(first + origins, second + pulled, section)
        return jac.nullity(matrix) == 1

    differences = point_difference_candidates(p, labels)
    exact_differences = sum(same_class((a,), (b,), p_pull) for a, b in differences)
    triple_points = []
    outside = None
    normal_pairs = exact_tangencies = 0
    for norm in base.screen_norms(pairs, (p_negative,)):
        p_choices = pairs[base.plus(norm, p_negative)]
        q_choices = pairs.get(base.plus(norm, q_negative), ())
        for first in pairs[norm]:
            for partner in p_choices:
                same_line = gauss_line(first) == gauss_line(partner)
                normal_pairs += same_line
                if not (same_line or q_choices or outside is None):
                    continue
                if not same_class(first, partner, p_pull):
                    continue
                exact_tangencies += same_line
                q_hits = [other for other in q_choices if same_class(first, other, q_pull)]
                if not q_hits and outside is None:
                    outside = (first, partner, len(q_choices))
                for other in q_hits:
                    det = normal_determinant(tuple(map(gauss_line, (first, partner, other))))
                    triple_points.append((first, norm, other, det))
    print("Point-difference norm candidates and equalities:", len(differences), exact_differences)
    print("Equal-normal pairs and exact tangencies:", normal_pairs, exact_tangencies)
    print("Pair point outside third translate:", outside)
    print("Distinct triple supports and determinants:", len({d for d, _, _, _ in triple_points}),
          tuple(det for _, _, _, det in triple_points))
    complete = (exact_differences == exact_tangencies == 0 and outside is not None
                and len({d for d, _, _, _ in triple_points}) == len(triple_points) == 6
                and all(det for _, _, _, det in triple_points))
    print("Finite length-six certificate conditions:", complete)
    return triple_points, complete


def main():
    parser = ArgumentParser(description=__doc__)
    places = parser.add_mutually_exclusive_group()
    places.add_argument("--original-place", action="store_true")
    places.add_argument("--quarter-turn", action="store_true")
    parser.add_argument("--wrong-height", action="store_true")
    parser.add_argument("--claim-control-empty", action="store_true")
    args = parser.parse_args()
    a = SECOND_PLACE
    if args.original_place:
        a = ORIGINAL
    if args.quarter_turn:
        a = QUARTER_TURN
    if args.wrong_height:
        a = (a[0], base.add(a[1], 1))
    verify_residue(a)

    labels = base.elliptic_labels(base.elliptic_points())
    by_label = {label: point for point, label in labels.items()}
    p = labels[a] * 3
    b = labels[base.cm(a)]
    q = b + base.scale(b, 2) + base.scale(b, 3)
    origins = shift_divisor(base.scale(p, 0), by_label)
    roots = extension.extension_fourths()
    section = extension.extension_sections(roots)
    pairs = extension.degree_two_norms(roots, labels)
    triples, complete = find_triples(p, q, labels, pairs, section, origins)

    starting = [(first, norm) for first, norm, _, _ in triples]
    control = count_partners(q, starting, by_label, pairs, section, origins)
    print("Repeated-Q exact counts:", tuple(len(hits) for _, hits in control))
    jac.require(triples and all(known in hits for (_, _, known, _), (_, hits)
                                in zip(triples, control, strict=True)),
                "the repeated-Q control must recover every known partner")
    if args.claim_control_empty:
        jac.require(not any(hits for _, hits in control), "false emptiness of the repeated-Q control")

    for name, shift in (("2Q", base.scale(q, 2)), ("4P", base.scale(p, 4))):
        matches = count_partners(shift, starting, by_label, pairs, section, origins)
        print(name, "norm and exact counts:",
              tuple(n for n, _ in matches), tuple(len(hits) for _, hits in matches))
        print(name, "witnesses:", tuple((first, partner)
              for (first, _), (_, hits) in zip(starting, matches, strict=True) for partner in hits))
    jac.require(complete, "the rational scan alone did not exhaust the geometric triple")


if __name__ == "__main__":
    main()
