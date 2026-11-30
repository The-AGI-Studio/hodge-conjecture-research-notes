"""Read the projected d=4 characteristic class in Markman's spinor basis."""

from argparse import ArgumentParser
from fractions import Fraction

from weil_fourfold import require
from weil_sixfold_projector import DENOMINATOR, evaluate, multiply, multiply_polynomials, power


def coordinates(plus, minus):
    """Read a rational vector in the real and imaginary parts of the plus generator."""
    return plus[0] + minus[0], minus[1] - plus[1]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-polarization-cube", action="store_true",
                        help="replace the characteristic class with the polarization cube")
    args = parser.parse_args()

    a = (Fraction(1, 2), Fraction(-1, 4))
    b = (Fraction(1, 2), Fraction(1, 4))
    pure = multiply(a, b)
    require(pure == (Fraction(5, 16), 0)
            and multiply(a, a) == (Fraction(3, 16), Fraction(-1, 4))
            and multiply(b, b) == (Fraction(3, 16), Fraction(1, 4)),
            "the pure coefficients are 5/16; the mixed coefficients are 3/16 +/- i/4")

    q = multiply_polynomials([-125, 1], multiply_polynomials([15_625, 150, 1], [15_625, 70, 1]))
    numerator = multiply_polynomials([609_029, -9_881], q)
    positive = power((1, 2), 6)
    negative = power((1, -2), 6)
    balanced = multiply(power((1, 2), 3), power((1, -2), 3))
    require((positive, negative, balanced) == ((117, 44), (117, -44), (125, 0)),
            "the eigenvalues are 117+44i, 117-44i and 125")

    values = [evaluate(numerator, eigenvalue) for eigenvalue in (positive, negative, balanced)]
    require(values == [(DENOMINATOR, 0), (DENOMINATOR, 0), (0, 0)],
            "the projector fixes the pure terms and kills any coefficient of the polarization cube")

    # Passage from Phi to the dual sheaf E negates the degree-six class.
    coefficient = (0, 0) if args.use_polarization_cube else (-pure[0], 0)
    plus, minus = [
        multiply(coefficient, (Fraction(value[0], DENOMINATOR), Fraction(value[1], DENOMINATOR)))
        for value in values[:2]
    ]
    first = coordinates(plus, minus)
    second = coordinates(multiply(plus, positive), multiply(minus, negative))
    determinant = first[0] * second[1] - first[1] * second[0]
    expected = ((Fraction(-5, 8), 0), (Fraction(-585, 8), Fraction(55, 2)), Fraction(-275, 16))
    require((first, second, determinant) == expected,
            f"projected columns {first}, {second} have determinant {determinant} (expected -275/16)")


if __name__ == "__main__":
    main()
