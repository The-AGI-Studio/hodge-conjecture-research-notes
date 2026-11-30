"""Reproduce the class totals by evidence kind for the fixed Fermat marking."""

import argparse
import json
from itertools import combinations
from pathlib import Path

from count_marked_theta_symmetries import POINTS, orbit, representative, require
from check_all_fourth_theta_shifts import ACTIONS, FOURTH_SHIFTS, TRIPLE


CYCLIC = ((0, 0), (1, 0), (2, 0), (3, 0))
FIRST_MIXED = TRIPLE + ((1, 1),)
SECOND_MIXED = TRIPLE + ((2, 1),)


def orbit_label(shifts):
    return min(orbit(shifts, ACTIONS))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", type=Path, help="JSON output from check_all_fourth_theta_shifts.py")
    parser.add_argument("--count-finite-only-as-complex", action="store_true")
    args = parser.parse_args()
    records = json.loads(args.batch.read_text(encoding="utf-8"))
    shifts = [tuple(row["shift"]) for row in records]
    require(len(shifts) == len(FOURTH_SHIFTS) and set(shifts) == set(FOURTH_SHIFTS),
            "the finite batch must contain each of the 22 fourth shifts")
    for row in records:
        norms, hits = row["norm_counts"], row["exact_counts"]
        require(len(norms) == len(hits) == 6 and all(0 <= h <= n for h, n in zip(hits, norms)),
                "a fourth shift must have six consistent norm and class counts")
        require(sum(hits) == len(row["witnesses"]), "exact counts require the corresponding witnesses")

    triples = tuple(combinations(POINTS, 3))
    quadruples = tuple(combinations(POINTS, 4))
    triple_labels = {orbit_label(shifts) for shifts in triples}
    quadruple_labels = {orbit_label(shifts) for shifts in quadruples}
    translations = (len({representative(shifts) for shifts in triples}),
                    len({representative(shifts) for shifts in quadruples}))

    empty_batch = {orbit_label(TRIPLE + (tuple(row["shift"]),)) for row in records
                   if not any(row["exact_counts"])}
    nonempty_batch = {orbit_label(TRIPLE + (tuple(row["shift"]),)) for row in records
                      if any(row["exact_counts"])}
    require(not (empty_batch & nonempty_batch) and
            len(empty_batch | nonempty_batch) == len(FOURTH_SHIFTS),
            "the 22 choices must cover distinct symmetry classes")

    # Only these two named examples have a recorded complex conclusion.
    complex_evidence = {orbit_label(CYCLIC), orbit_label(FIRST_MIXED)}
    declared_complex = set(complex_evidence)
    held = orbit_label(SECOND_MIXED)
    require(held in empty_batch - complex_evidence, "second mixed case has finite evidence only")
    if args.count_finite_only_as_complex:
        declared_complex.add(held)
    require(declared_complex <= complex_evidence, "a finite-only check cannot count as complex evidence")

    finite_empty_only = empty_batch - declared_complex
    finite_nonempty_only = nonempty_batch - declared_complex
    unreached = quadruple_labels - (declared_complex | empty_batch | nonempty_batch)
    remaining = len(quadruple_labels - declared_complex)
    require(remaining == len(finite_empty_only) + len(finite_nonempty_only) + len(unreached),
            "complex and finite evidence classes must account for the remaining cases")

    print("Triple and quadruple translation classes:", translations)
    print("Triple and quadruple symmetry classes:", (len(triple_labels), len(quadruple_labels)))
    print("Recorded complex fourfold cases and remaining cases:", len(declared_complex), remaining)
    print("Remaining cases by evidence: empty at 19, nonempty at 19, outside the checked cases:",
          len(finite_empty_only), len(finite_nonempty_only), len(unreached))


if __name__ == "__main__":
    main()
