"""Compute the sixfold cohomological transfer on a non-isogenous fibre."""

from argparse import ArgumentParser
from math import isqrt

from weil_fourfold import combine, coordinate, direct_expansion, hodge_type, origin_pullbacks, require, wedge
from weil_transfer_nonsplit import determinant, pushforward


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-ample-divisor", action="store_true", help="plant a divisor with zero Weil pairing")
    arguments = parser.parse_args()

    # c = diagonal / scale, s = cross * sqrt(radicand) / scale.
    diagonal, cross, radicand, scale = 7, 2, 2, 5
    require(diagonal**2 - 3 * cross**2 * radicand == scale**2,
            "the boost has determinant one and preserves the Hermitian block")
    j_diagonal = diagonal**2 + 3 * cross**2 * radicand
    upper_cross = -6 * diagonal * cross
    lower_cross = 2 * diagonal * cross
    require((j_diagonal, upper_cross, lower_cross, scale**2) == (73, -84, 28, 25)
            and j_diagonal**2 + upper_cross * lower_cross * radicand == scale**4,
            "the conjugated complex structure has the stated block and squares to minus identity")
    require(upper_cross != 0 and isqrt(radicand)**2 != radicand,
            "the complex structure has the irrational coefficient -84*sqrt(2)/25")

    a_signs, b_signs = (1, 1, -1, -1), (1, -1)
    a_weights, b_weights = (1, 1, 1, 3), (1, 3)
    a_det = determinant(a_signs, a_weights)
    b_det = determinant(b_signs, b_weights)
    require((a_det, b_det, a_det * b_det) == (3, -3, -9) and -a_det * b_det == 3**2,
            "fourfold, surface and split sixfold determinants are 3, -3, -9")
    require(hodge_type(a_signs) == (2, 2) and hodge_type(a_signs + b_signs) == (3, 3),
            "the transported embedding types are (2,2) and (3,3)")

    u, v = direct_expansion(a_signs)
    real, imaginary = direct_expansion(a_signs + b_signs)
    r, s = origin_pullbacks(4, 5)
    first = wedge(coordinate(4), coordinate(4, True))
    second = wedge(coordinate(5), coordinate(5, True))
    ample = combine((b_weights[0], first), (b_weights[1], second))
    divisor = ample if arguments.use_ample_divisor else r
    require((pushforward(real, divisor), pushforward(imaginary, divisor))
            == (combine((-2, u)), combine((-2, v))) and set(u).isdisjoint(v),
            "the chosen divisor returns -2u and -2v, with rank 2 and determinant 4")
    require((pushforward(real, s), pushforward(imaginary, s)) == (combine((2, v)), combine((-2, u))),
            "the other graph-divisor difference also recovers both directions")
    require((pushforward(real, ample), pushforward(imaginary, ample)) == ({}, {}),
            "the weighted ample control returns two zero vectors, rank 0")


if __name__ == "__main__":
    main()
