"""Check graph-divisor types under an exact determinant-3 Weil deformation."""

from itertools import combinations

from weil_fourfold import Form, combine, coordinate, direct_expansion, origin_pullbacks, require, wedge


def boost(diagonal: int, cross: int, scale: int) -> tuple[Form, ...]:
    """Images of the period one-forms under the scaled map mixing 1 and 4."""
    images = [coordinate(j, imaginary) for j in range(4) for imaginary in (False, True)]
    a, b, c, d = images[0], images[1], images[6], images[7]
    for index in range(2, 6):
        images[index] = combine((scale, images[index]))
    images[0] = combine((diagonal, a), (3 * cross, c))
    images[1] = combine((diagonal, b), (-3 * cross, d))
    images[6] = combine((cross, a), (diagonal, c))
    images[7] = combine((-cross, b), (diagonal, d))
    return tuple(images)


def pullback(form: Form, images: tuple[Form, ...]) -> Form:
    """Extend a map on degree-one forms to the exterior algebra."""
    terms = []
    for indices, coefficient in form.items():
        monomial: Form = {(): 1}
        for index in indices:
            monomial = wedge(monomial, images[index])
        terms.append((coefficient, monomial))
    return combine(*terms)


def rotation(signs: tuple[int, ...]) -> tuple[Form, ...]:
    return tuple(
        form
        for j, sign in enumerate(signs)
        for form in (combine((-sign, coordinate(j, True))), combine((sign, coordinate(j))))
    )


def type_residual(form: Form) -> Form:
    """Return J0* form minus form. Zero is the real degree-two type (1,1) test."""
    return combine((1, pullback(form, rotation((1, 1, 1, 1)))), (-1, form))


def polarization() -> Form:
    return combine(*[
        (weight, wedge(coordinate(j), coordinate(j, True)))
        for j, weight in enumerate((1, 1, 1, 3))
    ])


def graph_divisors() -> tuple[Form, ...]:
    return origin_pullbacks(0, 2) + origin_pullbacks(1, 3)


def main() -> None:
    graph = graph_divisors()
    h = polarization()
    weil = direct_expansion((1, 1, -1, -1))
    require(all(not type_residual(form) for form in graph), "original fibre: 4 of 4 graph classes are (1,1)")
    field_action = rotation((1, 1, -1, -1))
    for diagonal, cross, scale in ((19, 8, 13), (14, 5, 11)):
        images = boost(diagonal, cross, scale)
        require(diagonal**2 - 3 * cross**2 == scale**2, f"scale {scale}: determinant-one field block")
        require(all(pullback(form, field_action) == pullback(action, images)
                    for form, action in zip(images, field_action, strict=True)),
                f"scale {scale}: commutes with the quadratic action")
        require(pullback(h, images) == combine((scale**2, h)), f"scale {scale}: preserves polarization")
        residuals = tuple(type_residual(pullback(form, images)) for form in graph)
        expected = (6 * cross * scale,) * 2 + (2 * cross * scale,) * 2
        require(all(len(form) == 2 and {abs(c) for c in form.values()} == {size}
                    for form, size in zip(residuals, expected, strict=True)),
                f"scale {scale}: 0 of 4 graph classes remain (1,1); residual sizes={expected}")
        require(all(set(left).isdisjoint(right) for left, right in combinations(residuals, 2)),
                f"scale {scale}: residuals independent, no nonzero combination stays (1,1)")
        require(all(pullback(form, images) == combine((scale**4, form)) for form in weil),
                f"scale {scale}: both fixed Weil directions survive")


if __name__ == "__main__":
    main()
