"""Compare exact Weil-class coefficients with divisor products on E^4."""

from collections import Counter
from itertools import combinations, product


Form = dict[tuple[int, ...], int]


def combine(*terms: tuple[int, Form]) -> Form:
    coefficients: Counter[tuple[int, ...]] = Counter()
    for scale, form in terms:
        for indices, coefficient in form.items():
            coefficients[indices] += scale * coefficient
    return {indices: value for indices, value in coefficients.items() if value}


def wedge(left: Form, right: Form) -> Form:
    coefficients: Counter[tuple[int, ...]] = Counter()
    for first, left_value in left.items():
        for second, right_value in right.items():
            if set(first).intersection(second):
                continue
            inversions = sum(a > b for a in first for b in second)
            indices = tuple(sorted(first + second))
            coefficients[indices] += (-1) ** inversions * left_value * right_value
    return {indices: value for indices, value in coefficients.items() if value}


def coordinate(factor: int, imaginary: bool = False) -> Form:
    return {(2 * factor + int(imaginary),): 1}


def origin_pullbacks(j: int, k: int) -> tuple[Form, Form]:
    """Get real and imaginary cross terms from the two origin pullbacks."""
    a, b = coordinate(j), coordinate(j, True)
    c, d = coordinate(k), coordinate(k, True)
    first_origin, second_origin = wedge(a, b), wedge(c, d)
    sum_origin = wedge(combine((1, a), (1, c)), combine((1, b), (1, d)))
    rotated_origin = wedge(combine((1, a), (-1, d)), combine((1, b), (1, c)))
    real = combine((1, rotated_origin), (-1, first_origin), (-1, second_origin))
    imaginary = combine((1, first_origin), (1, second_origin), (-1, sum_origin))
    return real, imaginary


def direct_expansion(signs: tuple[int, ...]) -> tuple[Form, Form]:
    """Expand factors already ordered by j, using only integer phases."""
    real: Form = {}
    imaginary: Form = {}
    phases = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for choices in product((0, 1), repeat=len(signs)):
        indices = tuple(2 * j + choice for j, choice in enumerate(choices))
        power = sum(sign * choice for sign, choice in zip(signs, choices))
        real_part, imaginary_part = phases[power % 4]
        if real_part:
            real[indices] = real_part
        if imaginary_part:
            imaginary[indices] = imaginary_part
    return real, imaginary


def hodge_type(signs: tuple[int, ...]) -> tuple[int, int]:
    return signs.count(1), signs.count(-1)


def require(condition: bool, description: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL {description}")
    print(f"PASS {description}")


def main() -> None:
    signs = (1, 1, -1, -1)
    real, imaginary = direct_expansion(signs)
    t13, s13 = origin_pullbacks(0, 2)
    t24, s24 = origin_pullbacks(1, 3)

    pulled_real = combine((-1, wedge(t13, t24)), (1, wedge(s13, s24)))
    pulled_imaginary = combine((-1, wedge(t13, s24)), (-1, wedge(s13, t24)))
    require(real == pulled_real, "real Weil direction equals the divisor expression")
    require(imaginary == pulled_imaginary, "imaginary Weil direction equals the divisor expression")
    for form in (real, imaginary):
        require(len(form) == 8 and set(abs(v) for v in form.values()) == {1},
                "direction has eight unit coefficients")
    require(set(real).isdisjoint(imaginary), "directions have disjoint nonempty support")

    coordinate_span = {
        (2 * j, 2 * j + 1, 2 * k, 2 * k + 1)
        for j, k in combinations(range(4), 2)
    }
    require(not set(real) <= coordinate_span and not set(imaginary) <= coordinate_span,
            "coordinate-divisor span rejects both Weil directions")
    require(real != combine((-1, pulled_real)) and imaginary != combine((-1, pulled_imaginary)),
            "reversing the reordering sign fails both comparisons")
    require(hodge_type(signs) == (2, 2), "balanced embedding wedge has type (2, 2)")
    unbalanced = (1, 1, 1, -1)
    conjugate = tuple(-sign for sign in unbalanced)
    require(hodge_type(unbalanced) == (3, 1) and hodge_type(conjugate) == (1, 3),
            "unbalanced control gives types (3, 1) and (1, 3)")


if __name__ == "__main__":
    main()
