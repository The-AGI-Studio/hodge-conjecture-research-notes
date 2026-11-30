"""Match the four tested differences to the original specialization of Q."""

from argparse import ArgumentParser
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from check_second_family_point_differences import compare_points
from check_second_fermat_place import ORIGINAL, SECOND_PLACE, verify_residue
from weil_theta_triple import shift_divisor
import weil_conjugate_divisors as extension
import weil_jacobian_divisors as jac
import weil_mixed_theta as base


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--swap-place", action="store_true")
    args = parser.parse_args()
    marked = SECOND_PLACE if args.swap_place else ORIGINAL
    verify_residue(marked)
    eta_squared = base.mul(jac.ETA, jac.ETA)
    a_x, a_y = marked
    companion = base.neg(a_x), base.mul(eta_squared, a_y)
    expected = ((14, 95), (13, 342), (13, 19), (14, 266))
    table = base.multiples(companion, 6)
    jac.require(tuple(table[1:5]) == expected, "wrong labelled specialization of Q")
    print("The four ordered CM multiples:", tuple(table[1:5]))

    labels = base.elliptic_labels(base.elliptic_points())
    by_label = {label: point for point, label in labels.items()}
    q = sum((labels[table[multiple]] for multiple in range(1, 4)), ())
    origins = shift_divisor(base.scale(q, 0), by_label)
    section = extension.extension_sections(extension.extension_fourths())
    expected_counts = (476, 1, 0, 0, 1)
    for k, expected_count in enumerate(expected_counts):
        shift = base.scale(q, k)
        actual_coordinates = tuple(by_label[shift[start:start + 2]] for start in range(0, 6, 2))
        jac.require(actual_coordinates == tuple(table[k * multiple % 5] for multiple in range(1, 4)),
                    "the tested norm shift must match the indicated section")
        candidates, matches = compare_points(shift, origins, shift_divisor(shift, by_label), labels, section)
        jac.require(candidates == expected_count, "unexpected number of norm candidates")
        if k == 0:
            jac.require(len(matches) == 476 and all(left == right for left, right in matches),
                        "the zero-shift incidence must recover the diagonal")
        else:
            jac.require(not matches, "a tested nonzero shift had an exact match")
        print(f"{k}Q norm coordinates, candidates, matches:", actual_coordinates, candidates, len(matches))


if __name__ == "__main__":
    main()
