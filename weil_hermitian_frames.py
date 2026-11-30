"""Compare the d=4 Jacobian frame and the Cycle 14 Hermitian frame."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import permutations

from weil_fourfold import require
from weil_sixfold_projector import multiply


WEIGHTS = (1, 1, -1, -3, 1, -3)
ZERO = (0, 0)
I = (0, 1)
COLUMNS = (
    ((3, 0), ZERO, (3, 0), ZERO, ZERO, ZERO),
    ((0, 12), ZERO, (0, -12), ZERO, ZERO, ZERO),
    (ZERO, (3, 3), ZERO, (3, 0), (3, 0), ZERO),
    (ZERO, (-4, 4), ZERO, (0, -4), (0, 4), ZERO),
    (ZERO, (-3, 0), ZERO, ZERO, (3, -3), (3, 0)),
    (ZERO, (0, -4), ZERO, ZERO, (4, 4), (0, -4)),
)


def conjugate(value):
    return value[0], -value[1]


def sum_pairs(values):
    real, imaginary = 0, 0
    for a, b in values:
        real += a
        imaginary += b
    return real, imaginary


def gram(columns):
    return tuple(tuple(sum_pairs(
        multiply((weight, 0), multiply(conjugate(a), b))
        for a, b, weight in zip(first, second, WEIGHTS, strict=True)
    ) for second in columns) for first in columns)


def determinant(columns):
    size = len(columns)
    terms = []
    for order in permutations(range(size)):
        parity = sum(order[i] > order[j] for i in range(size) for j in range(i + 1, size))
        product = ((-1)**parity, 0)
        for column, row in zip(columns, order, strict=True):
            product = multiply(product, column[row])
        terms.append(product)
    return sum_pairs(terms)


def real_action(scalar, vector):
    """Apply a multiplier on the complex generator to its real and imaginary parts."""
    a, b = scalar
    x, y = vector
    return a*x + b*y, -b*x + a*y


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-real-partner", action="store_true",
                        help="replace the first imaginary partner by a real one of equal norm")
    args = parser.parse_args()

    first, second, *rest = COLUMNS
    chosen = (first, tuple(multiply((0, -1), x) for x in second), *rest) if args.use_real_partner else COLUMNS
    numerator_det = determinant(chosen)
    norm = multiply(numerator_det, conjugate(numerator_det))[0]
    require(9 * norm == (72**6), "the determinant norm agrees with the two Gram determinants")

    expected = tuple(tuple((0, 72) if j == (i ^ 1) and i % 2 == 0
                           else (0, -72) if j == (i ^ 1) else ZERO
                           for j in range(6)) for i in range(6))
    observed = gram(chosen)
    require(observed == expected, f"first Gram pairing is {observed[0][1]}, expected 72i")
    require(numerator_det == (0, -124_416), "the integral frame determinant is -124416i")
    scalar = tuple(Fraction(value, 3**6) for value in numerator_det)
    require(scalar == (0, Fraction(-512, 3)), "the chosen change of basis has determinant -512i/3")

    twisted = tuple((multiply(I, c[0]), *c[1:]) for c in chosen)
    twisted_det = determinant(twisted)
    require(gram(twisted) == expected and twisted_det == (124_416, 0),
            "an equally valid unitary phase choice changes the determinant to 512/3")

    first_image = real_action(scalar, (Fraction(-5, 8), 0))
    second_image = real_action(scalar, (Fraction(-585, 8), Fraction(55, 2)))
    pair_det = first_image[0] * second_image[1] - first_image[1] * second_image[0]
    require((first_image, second_image, pair_det)
            == ((0, Fraction(-320, 3)), (Fraction(-14080, 3), -12480), Fraction(-4_505_600, 9)),
            f"the Cycle 18 columns in the chosen target frame have determinant {pair_det}")


if __name__ == "__main__":
    main()
