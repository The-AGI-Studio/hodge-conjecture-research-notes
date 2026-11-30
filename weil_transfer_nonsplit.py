"""Compute the transfer on an explicitly polarized non-split example."""

from math import prod

from weil_fourfold import Form, combine, coordinate, direct_expansion, origin_pullbacks, require, wedge


def determinant(signs: tuple[int, ...], weights: tuple[int, ...]) -> int:
    return prod(sign * weight for sign, weight in zip(signs, weights, strict=True))


def valuation_at_three(value: int) -> int:
    if value == 0:
        raise ValueError("Zero has no finite valuation")
    exponent = 0
    while value % 3 == 0:
        exponent += 1
        value //= 3
    return exponent


def pushforward(form: Form, divisor: Form) -> Form:
    surface_volume = (8, 9, 10, 11)
    return {
        indices[:4]: coefficient
        for indices, coefficient in wedge(form, divisor).items()
        if indices[4:] == surface_volume
    }


def main() -> None:
    a_signs, b_signs = (1, 1, -1, -1), (1, -1)
    a_weights, b_weights = (1, 1, 1, 3), (1, 3)
    a_det = determinant(a_signs, a_weights)
    b_det = determinant(b_signs, b_weights)
    product_det = a_det * b_det
    require((a_det, b_det, product_det) == (3, -3, -9),
            f"Hermitian determinants A={a_det}, B={b_det}, A times B={product_det}")
    require(valuation_at_three(a_det) % 2 == 1 and -product_det == 3**2,
            "target ratio to split is a non-norm at 3, product ratio to split is norm(3)=9")

    u, v = direct_expansion(a_signs)
    t13, s13 = origin_pullbacks(0, 2)
    t24, s24 = origin_pullbacks(1, 3)
    graph_u = combine((-1, wedge(t13, t24)), (1, wedge(s13, s24)))
    graph_v = combine((-1, wedge(t13, s24)), (-1, wedge(s13, t24)))
    r, s = origin_pullbacks(4, 5)
    graph_real = combine((1, wedge(graph_u, r)), (-1, wedge(graph_v, s)))
    graph_imaginary = combine((1, wedge(graph_u, s)), (1, wedge(graph_v, r)))
    real, imaginary = direct_expansion(a_signs + b_signs)
    require((real, imaginary) == (graph_real, graph_imaginary),
            "sixfold graph products agree with the direct six-form expansion")
    require(all(len(form) == 32 and {abs(c) for c in form.values()} == {1}
                for form in (real, imaginary)),
            "both sixfold directions have 32 unit coefficients")

    outputs_r = pushforward(real, r), pushforward(imaginary, r)
    require(outputs_r == (combine((-2, u)), combine((-2, v))) and set(u).isdisjoint(v),
            "graph divisor r returns -2u and -2v, rank 2 and determinant 4")
    outputs_s = pushforward(real, s), pushforward(imaginary, s)
    require(outputs_s == (combine((2, v)), combine((-2, u))),
            "graph divisor s returns 2v and -2u, rank 2")
    first = wedge(coordinate(4), coordinate(4, True))
    second = wedge(coordinate(5), coordinate(5, True))
    ample = combine((b_weights[0], first), (b_weights[1], second))
    require((pushforward(real, ample), pushforward(imaginary, ample)) == ({}, {}),
            "weighted ample divisor returns two zero vectors, rank 0")

    unmatched_product_det = a_det * determinant(b_signs, (1, 1))
    require(unmatched_product_det == -3 and valuation_at_three(-unmatched_product_det) % 2 == 1,
            "unmatched product determinant -3 fails the split-sixfold hypothesis")
    # The changed weights affect the Hermitian form only. The period basis and
    # graph classes used by pushforward are identical in the two examples.
    unmatched_outputs_r = pushforward(graph_real, r), pushforward(graph_imaginary, r)
    require(unmatched_outputs_r == outputs_r,
            "explicit graph classes on the unmatched product still transfer with rank 2")


if __name__ == "__main__":
    main()
