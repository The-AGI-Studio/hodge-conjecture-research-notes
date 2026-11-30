"""Calculate the degree-four reach of rational divisors on two Weil models."""

from argparse import ArgumentParser
from itertools import combinations, combinations_with_replacement

from weil_deformation import polarization
from weil_endomorphisms import conjugate, diagonal, rational_rank, real_coefficient, satisfies
from weil_fourfold import combine, coordinate, direct_expansion, origin_pullbacks, require, wedge


PAIRS = tuple(combinations(range(8), 2))
QUADRUPLES = tuple(combinations(range(8), 4))
PERIOD_SIGNS = (1, 1, 1, 1, 1, -1, 1, -1)


def coefficients(form, monomials):
    return [form.get(indices, 0) for indices in monomials]


def invariant_rows(model, masks):
    """Alternating entries of J transpose F + F J in the original lattice basis."""
    rows = []
    for mask in masks:
        matrix = real_coefficient(model, mask)
        j = [[value * PERIOD_SIGNS[a] * PERIOD_SIGNS[b] for b, value in enumerate(row)]
             for a, row in enumerate(matrix)]
        for u, v in PAIRS:
            rows.append([
                (j[a][u] if b == v else 0) - (j[b][u] if a == v else 0)
                + (j[b][v] if a == u else 0) - (j[a][v] if b == u else 0)
                for a, b in PAIRS
            ])
    return rows


def product_rank(forms):
    return rational_rank(coefficients(form, QUADRUPLES) for form in forms)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--expect-weil-in-simple-span", action="store_true",
                        help="deliberately require the simple divisor products to reach both Weil directions")
    args = parser.parse_args()

    original = diagonal([1, 1, -1, -1])
    mixed = conjugate(original, 0, 2, 1, 2, 1, 1)
    mixed = conjugate(mixed, 1, 2, 1, 3, 2, 2)
    mixed = conjugate(mixed, 1, 3, 3, 4, 1, 4)
    product = diagonal([73, 25, -25, -73])
    product[0][3] = {2: -84}
    product[3][0] = {2: 28}

    h = polarization()
    first = {indices: value for indices, value in h.items() if indices[0] in (0, 6)}
    second_axes = [wedge(coordinate(factor), coordinate(factor, True)) for factor in (1, 2)]
    product_divisors = (first, *origin_pullbacks(0, 3), *second_axes, *origin_pullbacks(1, 2))

    for label, model, masks, basis, rank in (
        ("simple", mixed, range(8), (h,), 27),
        ("product", product, (0, 2), product_divisors, 21),
    ):
        rows = invariant_rows(model, masks)
        vectors = [coefficients(form, PAIRS) for form in basis]
        require(rational_rank(rows) == rank and rational_rank(vectors) == len(basis)
                and 28 - rank == len(basis) and all(satisfies(rows, vector) for vector in vectors),
                f"{label}: rank {rank} on 28 alternating entries, divisor dimension {len(basis)}")

    u, v = direct_expansion((1, 1, -1, -1))
    square = wedge(h, h)
    require(len(square) == 6 and sorted(square.values()) == [2, 2, 2, 6, 6, 6]
            and wedge(square, square) == {tuple(range(8)): 72},
            "the polarization square has coefficients 2,2,2,6,6,6 and its square is 72 times the volume")
    require(not wedge(h, u) and not wedge(h, v),
            "wedging with the polarization kills both Weil directions")

    rank_with_weil = product_rank((square, u, v))
    expected = 1 if args.expect_weil_in_simple_span else 3
    require(product_rank((square,)) == 1 and rank_with_weil == expected,
            f"simple: divisor-product span rank 1, rank after adding both Weil directions {rank_with_weil} "
            f"(expected {expected})")
    products = [wedge(a, b) for a, b in combinations_with_replacement(product_divisors, 2)]
    require(product_rank(products) == 14 and product_rank((*products, u, v)) == 14,
            "product: divisor-product span rank 14 and contains both Weil directions")
    a, b = origin_pullbacks(0, 3)
    c, d = origin_pullbacks(1, 2)
    require((combine((1, wedge(a, c)), (-1, wedge(b, d))),
             combine((1, wedge(a, d)), (1, wedge(b, c)))) == (u, v),
            "the product control realizes both directions by the Cycle 8 formulas")


if __name__ == "__main__":
    main()
