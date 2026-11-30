"""Enumerate the finite conditions for two subgroups of the Fermat Jacobian."""

from argparse import ArgumentParser
from itertools import combinations, product
from math import comb

from weil_fourfold import require


POINTS = tuple(product(range(5), repeat=2))
P = ((1, 0), (1, 0), (1, 0))
Q = ((0, 1), (0, 2), (0, 3))
DEPENDENT = ((2, 0), (2, 0), (2, 0))
COLLAPSED_PROJECTION = ((0, 1), (0, 2), (2, 0))


def point(a, b, q):
    return tuple(((a*x + b*u) % 5, (a*y + b*v) % 5)
                 for (x, y), (u, v) in zip(P, q, strict=True))


def translate_labels(subset, anchor):
    a, b = anchor
    return tuple(sorted(((x - a) % 5, (y - b) % 5) for x, y in subset))


def representatives(size):
    # The lexicographically least representative contains the origin.
    return sorted({min(translate_labels(subset, anchor) for anchor in subset)
                   for subset in combinations(POINTS, size)})


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--pair", choices=("good", "dependent", "collapsed-projection"), default="good")
    parser.add_argument("--list-intersections", action="store_true",
                        help="print translation-orbit representatives as torsion labels")
    args = parser.parse_args()
    q = {"good": Q, "dependent": DEPENDENT, "collapsed-projection": COLLAPSED_PROJECTION}[args.pair]

    require(2 * 3 % 5 == 1, "pullback followed by the quotient norm has inverse factor 3 on five-torsion")
    first = {point(a, 0, q) for a in range(5)}
    second = {point(0, b, q) for b in range(5)}
    require(len(first) == len(second) == 5, "each subgroup has order 5")

    sums = {point(a, b, q) for a, b in POINTS}
    overlap = len(first & second)
    require(len(sums) == 25 and overlap == 1,
            f"sum grid has 25 points and intersection size 1: observed {len(sums)} and {overlap}")
    projection_sizes = tuple(len({p[j] for p in sums}) for j in range(3))
    dets = tuple((x*v - u*y) % 5 for (x, y), (u, v) in zip(P, q, strict=True))
    require(projection_sizes == (25, 25, 25) and all(dets),
            f"the grid projects injectively to all elliptic factors: sizes {projection_sizes}, determinants {dets}")

    # Markman uses x-y and x+y (the latter followed by theta duality).
    require(len({(point(a, -b, q), point(a, b, q)) for a, b in POINTS}) == 25,
            "the projected translation group on the sixfold has 25 elements")

    for size, expected in ((3, 92), (4, 506)):
        reps = representatives(size)
        require(len(reps) == expected and len(reps) * 25 == comb(25, size),
                f"{comb(25, size)} size-{size} label sets give {len(reps)} translation orbits")
        if args.list_intersections:
            for rep in reps:
                print(size, *rep)


if __name__ == "__main__":
    main()
