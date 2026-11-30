"""Check a marked path to the mixed sixfold and a polarized failing variant."""

from argparse import ArgumentParser
from fractions import Fraction

from weil_fourfold import require
from weil_sixfold_projector import multiply_polynomials


# Pair, negative weight, q numerator, q denominator, endpoint c, endpoint s squared.
BLOCKS = (
    ((1, 3), 1, 1, 3, 2, 3),
    ((2, 3), 1, 1, 2, 3, 8),
    ((2, 4), 3, 3, 5, 4, 5),
)
PLUS_SIGNS = (1, 1, -1, -1, 1, -1)


def determinant_coefficients(n, d):
    """Coefficients in t² after clearing the common denominator squared."""
    numerator = multiply_polynomials([d, n], [d, n])
    numerator[1] -= 4 * d * n
    return numerator


def hodge_type(signs):
    return signs.count(1), signs.count(-1)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-squeeze", action="store_true")
    args = parser.parse_args()
    margins = []
    midpoints = []
    for pair, weight, n, d, endpoint_c, endpoint_s_squared in BLOCKS:
        expected = multiply_polynomials([d, -n], [d, -n])
        require(determinant_coefficients(n, d) == expected,
                f"pair {pair}: determinant is one as a polynomial identity")
        q = Fraction(n, d)
        require(0 < q < 1, f"pair {pair}: denominator never vanishes on [0,1]")
        margins.append(1 - q)
        midpoints.append(1 - q / 4)
        c = (1 + q) / (1 - q)
        s_squared = 4 * q / (weight * (1 - q)**2)
        require((c, s_squared) == (endpoint_c, endpoint_s_squared),
                f"pair {pair}: endpoint matches c={c}, s^2={s_squared} with s>0")

    require(min(margins) == Fraction(2, 5), "all normalized denominators are at least 2/5")
    print("At t=1/2 the three denominators are", ", ".join(map(str, midpoints)))

    minus_signs = tuple(-sign for sign in PLUS_SIGNS)
    balanced = (hodge_type(PLUS_SIGNS), hodge_type(minus_signs))
    conjugate_first = (hodge_type((-PLUS_SIGNS[0], *PLUS_SIGNS[1:])),
                       hodge_type((-minus_signs[0], *minus_signs[1:])))
    x_scale, y_scale = Fraction(2), Fraction(1, 2)
    require(x_scale * y_scale == 1, "the squeeze preserves the first symplectic block")
    squeeze_same = (x_scale + y_scale) / 2
    squeeze_other = (x_scale - y_scale) / 2
    require((squeeze_same, squeeze_other) == (Fraction(5, 4), Fraction(3, 4))
            and conjugate_first == ((2, 4), (4, 2)),
            "squeeze has opposite-embedding coefficient 3/4 and types (2,4) and (4,2)")
    wrong_type = squeeze_other if args.use_squeeze else 0
    require(balanced == ((3, 3), (3, 3)) and wrong_type == 0,
            f"both Weil generators have type (3,3) only: off-type coefficient {wrong_type}")


if __name__ == "__main__":
    main()
