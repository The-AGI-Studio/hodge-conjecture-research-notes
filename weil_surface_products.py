"""Check the surface-product formula for both Weil classes in Cycle 8."""

from argparse import ArgumentParser

from weil_deformation import boost, polarization, type_residual
from weil_fourfold import Form, combine, direct_expansion, origin_pullbacks, require, wedge
from weil_transfer_nonsplit import pushforward


def pullback_two_form(form: Form, rational: tuple[Form, ...], radical: tuple[Form, ...]) -> tuple[Form, Form]:
    """Return the rational and square-root-of-two parts of the pullback."""
    constant, irrational = [], []
    for (i, j), coefficient in form.items():
        constant.extend((
            (coefficient, wedge(rational[i], rational[j])),
            (2 * coefficient, wedge(radical[i], radical[j])),
        ))
        irrational.extend((
            (coefficient, wedge(rational[i], radical[j])),
            (coefficient, wedge(radical[i], rational[j])),
        ))
    return combine(*constant), combine(*irrational)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-polarization", action="store_true", help="substitute the first surface polarization")
    arguments = parser.parse_args()

    a, b = origin_pullbacks(0, 3)
    c, d = origin_pullbacks(1, 2)
    rational, radical = boost(7, 0, 5), boost(0, 2, 0)
    require(all(pullback_two_form(form, rational, radical) == (combine((25, form)), {})
                and not type_residual(form) for form in (a, b, c, d)),
            "all four surface factors stay of type (1,1) at the irrational fibre")

    h = polarization()
    h_first = {indices: value for indices, value in h.items() if indices[0] in (0, 6)}
    h_second = combine((1, h), (-1, h_first))
    first_real = h_first if arguments.use_polarization else a
    products = (
        combine((1, wedge(first_real, c)), (-1, wedge(b, d))),
        combine((1, wedge(first_real, d)), (1, wedge(b, c))),
    )
    signs = (1, 1, -1, -1)
    expected = direct_expansion(signs)
    require(products == expected, "the direct surface products recover both Weil directions")
    require(all(len(form) == 8 and {abs(value) for value in form.values()} == {1} for form in products)
            and set(products[0]).isdisjoint(products[1]),
            "the two independent real directions each have eight signed unit coefficients")
    require(all(set(wedge(h_first, h_second)).isdisjoint(form) for form in expected),
            "the product of the two surface polarizations misses both Weil directions")

    auxiliary_divisor, _ = origin_pullbacks(4, 5)
    transferred = tuple(pushforward(form, auxiliary_divisor) for form in direct_expansion(signs + (1, -1)))
    require(transferred == tuple(combine((-2, form)) for form in products),
            "the direct products match the normalized Cycle 6 transfer")


if __name__ == "__main__":
    main()
