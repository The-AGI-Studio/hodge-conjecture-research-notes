"""Check the separate triple and fourfold counts and a concrete failure of their conflation."""

from argparse import ArgumentParser
from itertools import combinations
import json
from math import comb, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from check_all_fourth_theta_shifts import ACTIONS, TRIPLE
from count_marked_theta_symmetries import EXAMPLES, POINTS, orbit, representative, require


def classes(cardinality):
    subsets = tuple(combinations(POINTS, cardinality))
    translations = {representative(subset) for subset in subsets}
    marked = {min(orbit(subset, ACTIONS)) for subset in translations}
    return len(subsets), len(translations), marked


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("fourths", type=Path, help="JSON from check_all_fourth_theta_shifts.py")
    parser.add_argument("--claim-triple-implies-empty-fourth", action="store_true")
    args = parser.parse_args()
    triples, triple_translates, triple_classes = classes(3)
    quads, quad_translates, quad_classes = classes(4)
    completed_quads = {min(orbit(example, ACTIONS)) for example in EXAMPLES}
    require(triples == comb(25, 3) == 2300 and (triple_translates, len(triple_classes)) == (92, 16),
            "unexpected triple class counts")
    require(quads == comb(25, 4) == 12650 and (quad_translates, len(quad_classes)) == (506, 82),
            "unexpected fourfold class counts")
    require(completed_quads <= quad_classes and len(completed_quads) == 3, "the three check labels must be distinct")
    print("Triples, translation classes, marked classes:", triples, triple_translates, len(triple_classes))
    print("Four-sets, translation classes, marked classes:", quads, quad_translates, len(quad_classes))
    print("Fourfold classes outside the three recorded cases:", len(quad_classes - completed_quads))

    rows = json.loads(args.fourths.read_text(encoding="utf-8"))
    control, = [row for row in rows if row["shift"] == [4, 0]]
    require(tuple(control["exact_counts"]) == (0, 0, 1, 0, 0, 0), "the finite fourfold control has one common point")
    require(len(TRIPLE) == 3 and (4, 0) not in TRIPLE, "the fourth shift must be distinct")
    print("Finite control: triple length six, fourth partners:", sum(control["exact_counts"]))
    if args.claim_triple_implies_empty_fourth:
        require(not any(control["exact_counts"]), "a finite triple can have a nonempty fourfold extension")

    rank, order = 8 * 4, (4 + 1)**2
    require((rank, order, gcd(rank, order)) == (32, 25, 1), "rank and group-order arithmetic")
    print("Sheaf rank, group order, gcd:", rank, order, gcd(rank, order))


if __name__ == "__main__":
    main()
