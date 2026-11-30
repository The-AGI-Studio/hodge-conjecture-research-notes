"""Test the symmetry and point-difference criteria for the second Fermat family."""

from argparse import ArgumentParser
from itertools import permutations, product

from count_marked_theta_symmetries import ROOTS_OF_UNITY, multiply
from weil_theta_triple import point_difference_candidates, shift_divisor
import weil_conjugate_divisors as extension
import weil_jacobian_divisors as jac
import weil_mixed_theta as base


def curve_stabilizers():
    p = ((1, 0),) * 3
    q = ((0, 1), (0, 2), (0, 3))
    p_fixed = []
    q_line = []
    for permutation in permutations(range(3)):
        parity = sum(permutation[j] > permutation[k] for j in range(3) for k in range(j + 1, 3)) % 2
        for exponents in product(range(4), repeat=3):
            # For a curve automorphism the phase product is the sign of the permutation.
            if sum(exponents) % 4 != 2 * parity:
                continue
            phases = tuple(ROOTS_OF_UNITY[e] for e in exponents)
            p_image = tuple(multiply(phases[j], p[k]) for j, k in enumerate(permutation))
            q_image = tuple(multiply(phases[j], q[k]) for j, k in enumerate(permutation))
            if p_image == p:
                p_fixed.append((permutation, phases))
            for multiplier in range(1, 5):
                if q_image == tuple((0, multiplier * y % 5) for _, y in q):
                    q_line.append((permutation, phases, multiplier))
    return p_fixed, q_line


def compare_points(norm, left_extra, right_extra, labels, section):
    candidates = point_difference_candidates(norm, labels)
    hits = [(left, right) for left, right in candidates
            if jac.nullity(jac.section_matrix((left,) + left_extra,
                                             (right,) + right_extra, section)) == 1]
    return len(candidates), hits


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--claim-control-empty", action="store_true")
    args = parser.parse_args()

    p_fixed, q_line = curve_stabilizers()
    print("Curve automorphisms fixing P:", len(p_fixed))
    print("Curve automorphisms preserving the Q-line:", q_line)
    jac.require(len(p_fixed) == 3 and sorted(multiplier for _, _, multiplier in q_line) == [1, 4],
                "unexpected marked curve stabilizers")

    labels = base.elliptic_labels(base.elliptic_points())
    by_label = {label: point for point, label in labels.items()}
    section = extension.extension_sections(extension.extension_fourths())
    b = labels[base.cm((5, 5))]
    q = b + base.scale(b, 2) + base.scale(b, 3)
    origins = shift_divisor(base.scale(q, 0), by_label)

    def norm(point):
        return tuple(value for j in range(3)
                     for value in labels[base.quotient(point[j:] + point[:j], jac.ETA)])

    left, right = base.fermat_points(jac.FOURTHS)[:2]
    control_norm = base.plus(norm(left), base.scale(norm(right), -1))
    candidates, hits = compare_points(control_norm, (right,), (left,), labels, section)
    print("Known difference, candidates and exact matches:", (left, right), candidates, len(hits))
    jac.require(left != right and (left, right) in hits, "the known point difference was lost")
    if args.claim_control_empty:
        jac.require(not hits, "false emptiness of the known point difference")

    for k in range(1, 5):
        shift = base.scale(q, k)
        candidates, hits = compare_points(shift, origins, shift_divisor(shift, by_label),
                                          labels, section)
        print(f"{k}Q point-difference norm candidates and exact matches:", candidates, len(hits))


if __name__ == "__main__":
    main()
