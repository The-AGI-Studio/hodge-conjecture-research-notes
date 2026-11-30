"""Check the finite arithmetic for the Fermat theta-intersection certificate."""

from argparse import ArgumentParser
from itertools import product

from weil_fermat_torsion import P
from weil_fourfold import require


def multiply(u, v):
    # Coefficients in the basis 1, z with z² = -1 - z.
    a, b = u
    c, d = v
    return (a*c - b*d, a*d + b*c - b*d)


def fourth(u):
    square = multiply(u, u)
    return multiply(square, square)


def fermat_value(point):
    values = [fourth(u) for u in point]
    return tuple(map(sum, zip(*values, strict=True)))


def rotate(values):
    return values[1:] + values[:1]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--double-cover-control", action="store_true",
                        help="try the degree restriction on the ramified double-cover comparison")
    args = parser.parse_args()

    units = ((1, 0), (0, 1), (-1, -1))
    fixed_candidates = [(units[0], u, multiply(u, u)) for u in units]
    for u, point in zip(units, fixed_candidates, strict=True):
        require(rotate(point) == tuple(multiply(u, v) for v in point),
                f"projective eigenline for {u}")
    evaluations = [fermat_value(point) for point in fixed_candidates]
    require(evaluations == [(3, 0), (0, 0), (0, 0)],
            f"Fermat values at the three eigenlines: {evaluations}")

    contribution = evaluations.count((0, 0)) * (3 - 1)
    genera = [g for g in range(4) if 2*3 - 2 == 3*(2*g - 2) + contribution]
    require(contribution == 4 and genera == [1],
            f"ramification contribution {contribution}; quotient genera {genera}")

    labels = [tuple((k*a % 5, k*b % 5) for a, b in P) for k in range(5)]
    require(len(set(labels)) == 5 and all(rotate(p) == p for p in labels),
            "five distinct diagonal torsion labels, all fixed by cyclic permutation")
    require(2*3 % 5 == 1 and len(set(labels[:4])) == 4,
            "3 has inverse 2 modulo 5 and the four requested translates are distinct")

    total = 2 if args.double_cover_control else 3
    pairs = [(m, n) for m, n in product(range(1, total + 1), repeat=2) if m*n == total]
    require(all(n < 4 for _, n in pairs),
            f"pullback degree {total} gives factor pairs {pairs}, all restriction degrees below 4")
    candidates = [n for _, n in pairs]
    require(2 not in candidates,
            f"degree 2 for a contained elliptic coset is excluded by {candidates}")


if __name__ == "__main__":
    main()
