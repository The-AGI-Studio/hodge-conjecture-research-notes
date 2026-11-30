"""Reduce the marked triple tests to the collinear class and check that class at 19."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from check_all_fourth_theta_shifts import ACTIONS, FOURTH_SHIFTS, TRIPLE
from count_marked_theta_symmetries import POINTS, orbit
from weil_theta_triple import point_difference_candidates, shift_divisor
import weil_conjugate_divisors as extension
import weil_jacobian_divisors as jac
import weil_mixed_theta as base


COLLINEAR = ((0, 0), (1, 2), (2, 4))


def class_key(points):
    return min(orbit(points, ACTIONS))


def count_covered(report):
    rows = json.loads(report.read_text(encoding="utf-8"))
    row_by_shift = {tuple(row["shift"]): row["exact_counts"] for row in rows}
    jac.require(len(rows) == 22 and set(row_by_shift) == set(FOURTH_SHIFTS)
                and all(len(counts) == 6 and all(count in (0, 1) for count in counts)
                        for counts in row_by_shift.values()), "unexpected fourth-shift data")
    empty = [shift for shift, counts in row_by_shift.items() if not any(counts)]
    all_triples = {class_key(t) for t in combinations(POINTS, 3)}
    covered = {class_key(t) for shift in empty for t in combinations(TRIPLE + (shift,), 3)}
    missing = all_triples - covered
    print("Empty fourth shifts, triple classes, covered classes:", len(empty), len(all_triples), len(covered), flush=True)
    print("Uncovered triple classes:", sorted(missing), flush=True)
    jac.require(len(empty) == 20 and len(all_triples) == 16 and missing == {COLLINEAR},
                "unexpected set of triple classes covered by the fourth-shift record")


def norm(point, labels):
    return tuple(component for j in range(3)
                 for component in labels[base.quotient(point[j:] + point[:j], jac.ETA)])


def half_norms(doubled):
    halves = [[candidate for candidate in range(base.ORDER) if 2*candidate % base.ORDER == n]
              for n in doubled]
    return product(*halves)


def tangencies(shift, by_label, pairs, section, origins, hyperflex, hyperflex_norm):
    # By Riemann–Roch, an effective D with 2D = K + shift has companion K - D.
    candidates = [d for n in half_norms(base.plus(hyperflex_norm, shift)) for d in pairs.get(n, ())]
    canonical = (hyperflex,) * 4
    shifted = canonical + shift_divisor(shift, by_label)
    hits = [d for d in candidates if jac.nullity(jac.section_matrix(d + d + origins, shifted, section)) == 1]
    return len(candidates), hits


def split_pairs(target, point_norms, points_by_norm):
    for left, left_norm in point_norms.items():
        wanted = base.plus(target, base.scale(left_norm, -1))
        for right in points_by_norm.get(wanted, ()):
            if left <= right:
                yield left, right


def outside_candidates(first_shift, third_shift, by_label, point_norms, points_by_norm, section, origins):
    pulled = shift_divisor(first_shift, by_label)
    first_negative = base.scale(first_shift, -1)
    third_negative = base.scale(third_shift, -1)
    candidates = []
    for left, right in combinations(point_norms, 2):
        n = base.plus(point_norms[left], point_norms[right])
        companions = split_pairs(base.plus(n, first_negative), point_norms, points_by_norm)
        partner = next(companions, None)
        if partner is None:
            continue
        missing = base.plus(n, third_negative)
        if next(split_pairs(missing, point_norms, points_by_norm), None) is not None:
            continue
        d = tuple(sorted((left, right)))
        if jac.nullity(jac.section_matrix(d + origins, partner + pulled, section)) == 1:
            candidates.append((d, partner, n, missing))
            if len(candidates) == 4:
                break
    return candidates


def targeted_pairs(norms, roots, labels, point_norms, points_by_norm):
    pairs = {n: list(split_pairs(n, point_norms, points_by_norm)) for n in norms}
    full_points = fixed_points = conjugate_pairs = 0
    for point in extension.extension_curve_points(roots):
        full_points += 1
        other = extension.frobenius(point)
        if other == point:
            fixed_points += 1
        elif point < other:
            conjugate_pairs += 1
            n = extension.orbit_norm(point, labels)
            if n in pairs:
                pairs[n].append((point, other))
    jac.require((full_points, fixed_points, conjugate_pairs) == (128156, 476, 63840),
                "complete quadratic-extension point scan")
    print("Targeted norm keys, rational points and conjugate pairs covered:", len(norms), fixed_points,
          conjugate_pairs, flush=True)
    return pairs


def check_collinear(claim_control_smooth):
    elliptic = base.elliptic_points()
    jac.require(len(elliptic) == 400, "elliptic point count for scalar Frobenius")
    labels = base.elliptic_labels(elliptic)
    by_label = {label: point for point, label in labels.items()}
    a = (5, 5)
    b = labels[base.cm(a)]
    q = b + base.scale(b, 2) + base.scale(b, 3)
    r = base.plus(labels[a] * 3, base.scale(q, 2))
    third = base.scale(r, 2)
    origins = shift_divisor(base.scale(r, 0), by_label)
    hyperflex = (jac.ETA, 0, 1)
    jac.require(base.power(jac.ETA, 4) == base.neg(1), "rational hyperflex")
    hyperflex_norm = base.scale(norm(hyperflex, labels), 4)
    roots = extension.extension_fourths()
    section = extension.extension_sections(roots)
    point_norms = {pt: norm(pt, labels) for pt in base.fermat_points(jac.FOURTHS)}
    points_by_norm = defaultdict(list)
    for point, n in point_norms.items():
        points_by_norm[n].append(point)
    jac.require(len(point_norms) == 476, "complete base-field point scan")

    # The quarter-turn P pair is an independently known bad input to the half-class test.
    control = labels[(14, 95)] * 3
    candidate_pairs = {
        first: outside_candidates(first, last, by_label, point_norms, points_by_norm, section, origins)
        for first, last in ((r, third), (third, r))
    }
    targets = {n for shift in (control, r, third) for n in half_norms(base.plus(hyperflex_norm, shift))}
    targets.update(record[-1] for records in candidate_pairs.values() for record in records)
    pairs = targeted_pairs(targets, roots, labels, point_norms, points_by_norm)
    candidate_count, control_hits = tangencies(control, by_label, pairs, section, origins, hyperflex, hyperflex_norm)
    print("Quarter-turn control, half-class candidates and exact matches:", candidate_count, len(control_hits), flush=True)
    jac.require(len(control_hits) == 1, "the known quarter-turn tangency disappeared")
    if claim_control_smooth:
        jac.require(not control_hits, "false smoothness of the quarter-turn control")

    for first in (r, third):
        pulled = shift_divisor(first, by_label)
        differences = point_difference_candidates(first, labels)
        exact = sum(jac.nullity(jac.section_matrix((x,) + origins, (y,) + pulled, section)) == 1
                    for x, y in differences)
        candidates, hits = tangencies(first, by_label, pairs, section, origins, hyperflex, hyperflex_norm)
        label = "R" if first == r else "2R"
        print(f"{label} point-difference candidates and exact matches:", len(differences), exact, flush=True)
        print(f"{label} half-class candidates and exact matches:", candidates, len(hits), flush=True)
        if exact or hits:
            continue
        witness = next((record for record in candidate_pairs[first] if not pairs[record[-1]]), None)
        print(f"{label} pair point and absent third norm:", witness, flush=True)
        if witness is not None:
            return
    raise SystemExit("the present certificate left the collinear class open")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("fourths", type=Path, help="JSON from check_all_fourth_theta_shifts.py")
    parser.add_argument("--claim-control-smooth", action="store_true")
    args = parser.parse_args()
    count_covered(args.fourths)
    check_collinear(args.claim_control_smooth)


if __name__ == "__main__":
    main()
