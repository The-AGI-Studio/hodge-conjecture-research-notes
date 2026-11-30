"""Check each remaining fourth shift after the six-point Fermat triple."""

import argparse
import json
from pathlib import Path

from count_marked_theta_symmetries import POINTS, orbit, representative
from check_second_mixed_quadruple import base, divisor_norm, extension, jac, read_replay
from weil_theta_triple import shift_divisor


TRIPLE = ((0, 0), (1, 0), (0, 1))
FOURTH_SHIFTS = tuple(shift for shift in POINTS if shift not in TRIPLE)
ACTIONS = tuple(((c, 0), (0, sign * c % 5)) for c in range(1, 5) for sign in (1, -1))


def count_partners(shift, starting, by_label, pairs, section, origins):
    pulled = shift_divisor(shift, by_label)
    negative = base.scale(shift, -1)
    counts = []
    for divisor, norm in starting:
        options = pairs.get(base.plus(norm, negative), ())
        hits = []
        for other in options:
            matrix = jac.section_matrix(divisor + origins, other + pulled, section)
            if jac.nullity(matrix) == 1:
                hits.append(other)
        counts.append((len(options), tuple(hits)))
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path, help="stdout from weil_theta_triple.py")
    parser.add_argument("--json-output", type=Path)
    parser.add_argument("--claim-control-empty", action="store_true")
    args = parser.parse_args()

    triples = read_replay(args.replay)
    labels = base.elliptic_labels(base.elliptic_points())
    by_label = {label: point for point, label in labels.items()}
    a = (5, 5)
    b = labels[base.cm(a)]
    p = labels[a] * 3
    q = b + base.scale(b, 2) + base.scale(b, 3)
    starting = [(divisors[0], sum(divisor_norm(divisors[0], labels), ()))
                for divisors, _, _ in triples]
    origins = shift_divisor(base.scale(p, 0), by_label)
    roots = extension.extension_fourths()
    pairs = extension.degree_two_norms(roots, labels)
    section = extension.extension_sections(roots)

    control = count_partners(q, starting, by_label, pairs, section, origins)
    control_counts = tuple(len(hits) for _, hits in control)
    control_norm_counts = tuple(candidates for candidates, _ in control)
    print("Repeated-Q norm counts:", control_norm_counts)
    print("Repeated-Q exact counts:", control_counts)
    jac.require(all(tuple(sorted(divisors[2])) in hits
                    for (divisors, _, _), (_, hits) in zip(triples, control, strict=True)),
                "the full comparison lost a known Q-partner")
    if args.claim_control_empty:
        jac.require(not any(control_counts), "false emptiness of the repeated-Q control")

    rows = []
    for x, y in FOURTH_SHIFTS:
        shift = base.plus(base.scale(p, x), base.scale(q, y))
        matches = count_partners(shift, starting, by_label, pairs, section, origins)
        norm_counts = tuple(candidates for candidates, _ in matches)
        exact_counts = tuple(len(hits) for _, hits in matches)
        witnesses = [(j, hit) for j, (_, hits) in enumerate(matches, 1) for hit in hits]
        print(f"Shift ({x},{y}): norm {norm_counts}; exact {exact_counts}")
        for point_number, witness in witnesses:
            print(f"  Witness for triple point {point_number}: {witness}")
        rows.append({"shift": (x, y), "norm_counts": norm_counts, "exact_counts": exact_counts,
                     "witnesses": witnesses})

    representatives = {min(orbit(TRIPLE + (shift,), ACTIONS)) for shift in FOURTH_SHIFTS}
    empty = sum(not any(row["exact_counts"]) for row in rows)
    print("Shifts checked, empty, nonempty:", len(rows), empty, len(rows) - empty)
    print("Norm candidates and exact equalities:", sum(sum(row["norm_counts"]) for row in rows),
          sum(sum(row["exact_counts"]) for row in rows))
    print("Distinct symmetry classes represented:", len(representatives))
    print("Distinct translation classes:",
          len({representative(TRIPLE + (shift,)) for shift in FOURTH_SHIFTS}))
    if args.json_output:
        args.json_output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
