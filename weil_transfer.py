"""Compute the rank of the sixfold-to-fourfold transfer on a split surface."""

from weil_fourfold import Form, combine, coordinate, origin_pullbacks, require, wedge


def integral(form: Form) -> int:
    return form.get((0, 1, 2, 3), 0)


def main() -> None:
    real, imaginary = origin_pullbacks(0, 1)
    first = wedge(coordinate(0), coordinate(0, True))
    second = wedge(coordinate(1), coordinate(1, True))
    polarization = combine((1, first), (1, second))
    cases = (
        ("real graph-divisor difference", real, (-2, 0), 4),
        ("imaginary graph-divisor difference", imaginary, (0, -2), 4),
        ("product polarization", polarization, (0, 0), 0),
    )
    for label, divisor, expected_pairings, expected_determinant in cases:
        p = integral(wedge(real, divisor))
        q = integral(wedge(imaginary, divisor))
        determinant = p * p + q * q
        require((p, q) == expected_pairings and determinant == expected_determinant,
                f"{label}: pairings=({p}, {q}), determinant={determinant}, "
                f"rank={2 if determinant else 0}")


if __name__ == "__main__":
    main()
