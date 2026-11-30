"""Check the possible normalized characteristic components on the marked sixfold."""

from argparse import ArgumentParser
from fractions import Fraction

from weil_fourfold import combine, coordinate, require, wedge
from weil_marked_path import BLOCKS, PLUS_SIGNS


WEIGHTS = (1, 1, -1, -3, 1, -3)


def pair(j):
    # Indices encode the plus and minus embedding one-forms of coordinate j.
    # Multiplying this pair by i/2 gives the real area form in that coordinate.
    return wedge(coordinate(j), coordinate(j, True))


def bidegrees(form):
    def holomorphic(index):
        return PLUS_SIGNS[index // 2] == (1 if index % 2 == 0 else -1)

    types = set()
    for indices in form:
        p = sum(holomorphic(index) for index in indices)
        types.add((p, len(indices) - p))
    return types


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-coordinate-product", action="store_true")
    args = parser.parse_args()

    h = combine(*[(weight, pair(j)) for j, weight in enumerate(WEIGHTS)])
    powers = [{(): 1}]
    for _ in WEIGHTS:
        powers.append(wedge(powers[-1], h))
    require([len(form) for form in powers] == [1, 6, 15, 20, 15, 6, 1],
            "weights give 1, 6, 15, 20, 15, 6, 1 polarization monomials")
    require(all(bidegrees(form) == {(j, j)} for j, form in enumerate(powers))
            and next(iter(powers[-1].values())) == -6480,
            "the power in degree 2j has type (j,j), and the sixth power has coefficient -6480")

    plus = {tuple(range(0, 12, 2)): 1}
    minus = {tuple(range(1, 12, 2)): 1}
    require(bidegrees(plus) == bidegrees(minus) == {(3, 3)}
            and powers[3].keys().isdisjoint(plus.keys() | minus.keys()),
            "the middle invariant span has three independent directions, all of type (3,3)")

    (first, third), weight, n, d, _, _ = BLOCKS[0]
    fifth = 4
    midpoint_scale = 4 * d - n
    diagonal = 4 * d + n
    off_square = Fraction(16 * n * d, weight)
    require((midpoint_scale, diagonal, off_square) == (11, 13, 48)
            and diagonal**2 - weight * off_square == midpoint_scale**2,
            "at halfway the first block has c=13/11 and s=4 sqrt(3)/11")
    # The two later boosts leave coordinates 1 and 5 unchanged. Pullback of
    # their product of area forms therefore only uses the first boost.
    first -= 1
    third -= 1
    cross = combine(
        (1, wedge(coordinate(first), coordinate(third, True))),
        (1, wedge(coordinate(third), coordinate(first, True))),
    )
    off_type = wedge(cross, pair(fifth))
    cross_scale = Fraction(diagonal * 4, midpoint_scale**2)
    require(bidegrees(wedge(pair(first), pair(fifth))) == {(2, 2)}
            and bidegrees(off_type) == {(3, 1), (1, 3)}
            and cross_scale == Fraction(52, 121),
            "coordinate product develops types (3,1) and (1,3), each with factor 52 sqrt(3)/121")

    degree_four = bidegrees(powers[2])
    if args.use_coordinate_product:
        degree_four = bidegrees(off_type) | {(2, 2)}
    require(degree_four == {(2, 2)},
            f"the candidate degree-four component has only type (2,2): observed {sorted(degree_four)}")


if __name__ == "__main__":
    main()
