"""Check the positive graph path from the Fermat period to the coordinate plane."""

from argparse import ArgumentParser
from fractions import Fraction

from weil_fourfold import require
from weil_hermitian_frames import conjugate, determinant, sum_pairs
from weil_jacobian_period import build_planes
from weil_sixfold_projector import multiply


GRAPH_NUMERATOR = (
    ((-5, 0), (0, 0), (0, 0)),
    ((0, 0), (1, -1), (1, 0)),
    ((0, 0), (-1, 0), (1, 1)),
)
DENOMINATOR = 15
WEIGHTS = (1, 3, 3)


def matrix_vector(matrix, column):
    return tuple(sum_pairs(multiply(a, b) for a, b in zip(row, column, strict=True))
                 for row in matrix)


def weighted_gram(matrix):
    cols = tuple(zip(*matrix, strict=True))
    return tuple(tuple(sum_pairs(
        multiply((weight, 0), multiply(conjugate(x), y))
        for weight, x, y in zip(WEIGHTS, first, second, strict=True)
    ) for second in cols) for first in cols)


def scaling(t, detour):
    return (1 - t) * (1 + (14 * t if detour else 0))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-detour", action="store_true")
    args = parser.parse_args()

    positive, _ = build_planes(False)
    top = [tuple(col[j] for j in (0, 1, 4)) for col in positive]
    bottom = [tuple(col[j] for j in (2, 3, 5)) for col in positive]
    require(determinant(top) == (5400, 0) and all(
        matrix_vector(GRAPH_NUMERATOR, b) == tuple(multiply((DENOMINATOR, 0), x) for x in n)
        for b, n in zip(top, bottom, strict=True)
    ), "the source plane has graph numerator L with L times B equal to 15 times N")
    gram = weighted_gram(GRAPH_NUMERATOR)
    losses = tuple(gram[j][j][0] for j in range(3))
    require(gram == tuple(tuple((loss, 0) if i == j else (0, 0) for j in range(3))
                          for i, loss in enumerate((25, 9, 9))),
            "the exact weighted Gram diagonal for L is 25,9,9")

    base = DENOMINATOR**2
    margin = Fraction(base - max(losses), base)
    require(margin == Fraction(8, 9), "the straight path has uniform lower bound 8/9")

    for variant in (False, True):
        require(scaling(0, variant) == 1 and scaling(1, variant) == 0,
                f"the {'detour' if variant else 'straight path'} has the same prescribed endpoints")
    midpoint = Fraction(1, 2)
    scale = scaling(midpoint, args.use_detour)
    values = tuple(1 - Fraction(loss, base) * scale**2 for loss in losses)
    expected = ((Fraction(-7, 9), Fraction(9, 25), Fraction(9, 25)) if args.use_detour
                else (Fraction(35, 36), Fraction(99, 100), Fraction(99, 100)))
    require(values == expected, "the midpoint diagonal matches its exact factors")
    require(min(values) > 0, f"the path stays positive at its midpoint: {', '.join(map(str, values))}")


if __name__ == "__main__":
    main()
