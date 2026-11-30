"""Project the middle cohomology of the Cycle 14 model onto its Weil plane."""

from argparse import ArgumentParser
from math import comb

from weil_deformation import polarization, pullback
from weil_fourfold import combine, coordinate, direct_expansion, origin_pullbacks, require, wedge


SIGNS = (1, 1, -1, -1, 1, -1)
DENOMINATOR = 57_000_000_000_000_000


def multiply(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def power(base, exponent):
    result = (1, 0)
    for _ in range(exponent):
        result = multiply(result, base)
    return result


def multiply_polynomials(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for j, a in enumerate(left):
        for k, b in enumerate(right):
            result[j + k] += a * b
    return result


def evaluate(coefficients, point):
    real, imaginary = (0, 0)
    for coefficient in reversed(coefficients):
        real, imaginary = multiply((real, imaginary), point)
        real += coefficient
    return real, imaginary


def degree_one_images(real, imaginary):
    return tuple(
        image
        for j, sign in enumerate(SIGNS)
        for a, b in ((coordinate(j), coordinate(j, True)),)
        for image in (combine((real, a), (-sign * imaginary, b)),
                      combine((sign * imaginary, a), (real, b)))
    )


def apply(coefficients, scalar, form):
    """Apply one polynomial in the degree-six pullback using integral forms."""
    terms = []
    scalar_power = (1, 0)
    for coefficient in coefficients:
        if coefficient:
            terms.append((coefficient, pullback(form, degree_one_images(*scalar_power))))
        scalar_power = multiply(scalar_power, scalar)
    return combine(*terms)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-i", action="store_true",
                        help="plant the inadequate minus-one projector for multiplication by i")
    args = parser.parse_args()

    scalar = (0, 1) if args.use_i else (1, 2)
    conjugate = (scalar[0], -scalar[1])
    eigenvalues = [multiply(power(scalar, k), power(conjugate, 6 - k)) for k in range(7)]
    q = multiply_polynomials([-125, 1], multiply_polynomials([15_625, 150, 1], [15_625, 70, 1]))
    coefficients = [1, -1] if args.use_i else multiply_polynomials([609_029, -9_881], q)
    denominator = 2 if args.use_i else DENOMINATOR
    values = [evaluate(coefficients, point) for point in eigenvalues]
    multiplicities = [comb(6, k) * comb(6, 6 - k) for k in range(7)]
    require(all(value in ((0, 0), (denominator, 0)) for value in values),
            "the proposed operator is idempotent on every embedding sector")
    require(values[0] == values[6] == (denominator, 0) and values[3] == (0, 0),
            "the proposed operator keeps the two pure sectors and kills the balanced sector")

    if not args.use_i:
        require(eigenvalues == [(117, -44), (-35, 120), (-75, -100), (125, 0),
                                (-75, 100), (-35, -120), (117, 44)],
                "the seven distinct eigenvalues match the listed Gaussian integers")
    rank = sum(size for value, size in zip(values, multiplicities, strict=True)
               if value == (denominator, 0))
    expected_rank = 452 if args.use_i else 2
    require(sum(multiplicities) == 924 and rank == expected_rank,
            f"the model has dimension 924 and the proposed operator has rank {rank}")

    real, imaginary = direct_expansion(SIGNS)
    h = polarization()
    r, _ = origin_pullbacks(4, 5)
    theta = combine((1, h), (1, wedge(coordinate(4), coordinate(4, True))),
                    (3, wedge(coordinate(5), coordinate(5, True))))
    balanced = wedge(wedge(theta, theta), theta)
    mixed = wedge(wedge(h, h), r)
    require(all((real, imaginary, balanced, mixed)), "both directions and both controls are nonzero")
    require(all(apply(coefficients, scalar, form) == combine((denominator, form))
                for form in (real, imaginary)),
            "the projector returns both original Weil vectors in the rational lattice basis")
    require(not apply(coefficients, scalar, balanced),
            "the projector removes the cube of the total polarization")
    mixed_output = apply(coefficients, scalar, mixed)
    if args.use_i:
        require(mixed_output == combine((denominator, mixed)),
                "the i-only operator incorrectly retains the whole mixed divisor product")
    require(not mixed_output, "the projector removes the mixed divisor product")


if __name__ == "__main__":
    main()
