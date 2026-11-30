"""Compute the split sixfold transfer into the simple fourfold's missing directions."""

from argparse import ArgumentParser

from weil_deformation import polarization
from weil_divisor_products import product_rank
from weil_fourfold import combine, coordinate, direct_expansion, hodge_type, origin_pullbacks, require, wedge
from weil_transfer_nonsplit import determinant, pushforward


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-ample-divisor", action="store_true",
                        help="substitute the weighted polarization for the first graph difference")
    args = parser.parse_args()

    boosts = ((2, 1, 1, 3), (3, 1, 2, 2), (4, 3, 1, 5))
    require(all(c * c - weight * cross * cross * radicand == 1
                for c, weight, cross, radicand in boosts),
            "all three Cycle 10 Hermitian boosts have determinant one")

    a_signs, b_signs = (1, 1, -1, -1), (1, -1)
    a_det = determinant(a_signs, (1, 1, 1, 3))
    b_det = determinant(b_signs, (1, 3))
    require((a_det, b_det, a_det * b_det) == (3, -3, -9) and -(a_det * b_det) == 3**2,
            "determinants are 3, -3 and -9, with split ratio norm(3) = 9")
    require(hodge_type(a_signs) == (2, 2) and hodge_type(a_signs + b_signs) == (3, 3),
            "the embedding volumes have types (2,2) and (3,3)")

    u, v = direct_expansion(a_signs)
    r, s = origin_pullbacks(4, 5)
    real, imaginary = direct_expansion(a_signs + b_signs)
    require((real, imaginary) == (
        combine((1, wedge(u, r)), (-1, wedge(v, s))),
        combine((1, wedge(u, s)), (1, wedge(v, r))),
    ), "the two sixfold input columns agree with the product expansion")

    h = polarization()
    square = wedge(h, h)
    ample = combine((1, wedge(coordinate(4), coordinate(4, True))),
                    (3, wedge(coordinate(5), coordinate(5, True))))
    u_index, v_index = (0, 2, 4, 6), (1, 2, 4, 6)
    require((u.get(u_index), v.get(u_index, 0), u.get(v_index, 0), v.get(v_index))
            == (1, 0, 0, 1), "the extraction coordinates distinguish the target basis")
    cases = (
        ("first graph difference", ample if args.use_ample_divisor else r, -2, 0, 2, 4, 3),
        ("second graph difference", s, 0, -2, 2, 4, 3),
        ("sum of graph differences", combine((1, r), (1, s)), -2, -2, 2, 8, 3),
        ("weighted surface polarization", ample, 0, 0, 0, 0, 1),
    )
    for label, divisor, p, q, expected_rank, expected_det, expected_span in cases:
        first, second = pushforward(real, divisor), pushforward(imaginary, divisor)
        rank = product_rank((first, second))
        det = first.get(u_index, 0) * second.get(v_index, 0) - first.get(v_index, 0) * second.get(u_index, 0)
        span = product_rank((square, first, second))
        require((rank, det, span) == (expected_rank, expected_det, expected_span)
                and (first, second) == (combine((p, u), (-q, v)), combine((q, u), (p, v)))
                and not wedge(h, first) and not wedge(h, second),
                f"{label}: rank {rank}, determinant {det}, dimension with polarization square {span} "
                f"(expected {expected_rank}, {expected_det}, {expected_span})")


if __name__ == "__main__":
    main()
