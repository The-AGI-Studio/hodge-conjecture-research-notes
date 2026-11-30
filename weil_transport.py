"""Test replacement graph-divisor factors for the rational Weil deformation."""

from weil_deformation import boost, graph_divisors, pullback, type_residual
from weil_fourfold import combine, coordinate, direct_expansion, require, wedge


def main() -> None:
    n = 13
    to_original = boost(19, -8, n)
    from_original = boost(19, 8, n)
    identity = boost(1, 0, 1)
    require(all(pullback(inverse, from_original) == combine((n**2, unit))
                for inverse, unit in zip(to_original, identity, strict=True)),
            "integral forward and inverse maps compose to multiplication by 169")
    original = graph_divisors()
    transported = tuple(pullback(form, to_original) for form in original)
    require(all(not type_residual(pullback(form, from_original)) for form in transported),
            "4 of 4 transported graph-divisor classes are (1,1)")

    extra = combine(
        (1, wedge(coordinate(2), coordinate(3))),
        (-1, wedge(coordinate(2, True), coordinate(3, True))),
    )
    require(transported[0] == combine((247, original[0]), (312, extra)),
            "first replacement has coefficients 247 on T13 and 312 on the mixed term")
    incomplete = combine((247, original[0]))
    require(bool(type_residual(pullback(incomplete, from_original))),
            "discarding the mixed term leaves the first replacement outside (1,1)")

    t13, s13, t24, s24 = transported
    product_real = combine((-1, wedge(t13, t24)), (1, wedge(s13, s24)))
    product_imaginary = combine((-1, wedge(t13, s24)), (-1, wedge(s13, t24)))
    u, v = direct_expansion((1, 1, -1, -1))
    require((product_real, product_imaginary) == (combine((n**4, u)), combine((n**4, v))),
            "both Weil directions are recovered after division by 28561")


if __name__ == "__main__":
    main()
