"""Compute the rational centralizers of two exact Weil period models."""

from argparse import ArgumentParser
from fractions import Fraction
from math import prod

from weil_fourfold import require


RADICALS = (3, 2, 5)


def radical_product(left, right):
    overlap = left & right
    return left ^ right, prod(value for i, value in enumerate(RADICALS) if overlap & (1 << i))


def matrix_product(left, right):
    result = [[{} for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            entry = result[i][j]
            for k in range(4):
                for mask_a, a in left[i][k].items():
                    for mask_b, b in right[k][j].items():
                        mask, factor = radical_product(mask_a, mask_b)
                        entry[mask] = entry.get(mask, 0) + factor * a * b
            result[i][j] = {mask: value for mask, value in entry.items() if value}
    return result


def diagonal(values):
    return [[{0: values[i]} if i == j else {} for j in range(4)] for i in range(4)]


def conjugate(matrix, i, j, weight, c, s, mask):
    """Conjugate by a boost with s times the specified square root."""
    transform = diagonal([1] * 4)
    inverse = diagonal([1] * 4)
    for change, sign in ((transform, 1), (inverse, -1)):
        change[i][i] = change[j][j] = {0: c}
        change[i][j] = {mask: sign * weight * s}
        change[j][i] = {mask: sign * s}
    return matrix_product(matrix_product(transform, matrix), inverse)


def real_coefficient(matrix, mask):
    """Replace each scalar entry of the coefficient matrix by its multiple of R."""
    return [
        [
            0 if i % 2 == j % 2 else (1 if i % 2 else -1) * matrix[i // 2][j // 2].get(mask, 0)
            for j in range(8)
        ]
        for i in range(8)
    ]


def commutator_rows(matrix):
    """Coefficients of the equations X M = M X in row-major order."""
    for i in range(8):
        for j in range(8):
            yield [
                (matrix[b][j] if a == i else 0) - (matrix[i][a] if b == j else 0)
                for a in range(8) for b in range(8)
            ]


def rational_rank(rows):
    pivots = {}
    for coefficients in rows:
        row = [Fraction(value) for value in coefficients]
        for column in range(len(row)):
            value = row[column]
            if not value:
                continue
            if column not in pivots:
                pivots[column] = [entry / value for entry in row]
                break
            row = [entry - value * pivot for entry, pivot in zip(row, pivots[column], strict=True)]
    return len(pivots)


def satisfies(rows, vector):
    return all(sum(value * x for value, x in zip(row, vector, strict=True)) == 0 for row in rows)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--use-product", action="store_true", help="demand the new rank from the decomposable control")
    arguments = parser.parse_args()

    original = diagonal([1, 1, -1, -1])
    mixed = original
    for i, j, weight, c, s, mask in ((0, 2, 1, 2, 1, 1), (1, 2, 1, 3, 2, 2), (1, 3, 3, 4, 1, 4)):
        require(c * c - weight * s * s * RADICALS[mask.bit_length() - 1] == 1,
                f"boost {i + 1}-{j + 1} preserves the weighted Hermitian block")
        mixed = conjugate(mixed, i, j, weight, c, s, mask)

    require(matrix_product(mixed, mixed) == diagonal([1] * 4), "the mixed real matrix squares to identity")
    constants = [mixed[i][i].get(0, 0) for i in range(4)]
    edges = [mixed[0][2].get(1, 0), mixed[1][2].get(2, 0), mixed[1][3].get(4, 0)]
    require(constants == [7, 1055, -71, -991] and edges == [-12, -192, -792],
            f"constant diagonal {constants}; three connecting coefficients {edges}")

    product = diagonal([25] * 4)
    for i, value in enumerate((73, 25, -25, -73)):
        product[i][i] = {0: value}
    product[0][3] = {2: -84}
    product[3][0] = {2: 28}
    mixed_rows = [row for mask in range(8) for row in commutator_rows(real_coefficient(mixed, mask))]
    product_rows = [row for mask in (0, 2) for row in commutator_rows(real_coefficient(product, mask))]
    chosen_rank = rational_rank(product_rows if arguments.use_product else mixed_rows)
    require(chosen_rank == 62, f"the selected commutator system has rank 62 (computed {chosen_rank})")
    identity = [int(i == j) for i in range(8) for j in range(8)]
    rotation = [entry for row in real_coefficient(diagonal([1] * 4), 0) for entry in row]
    require(rational_rank((identity, rotation)) == 2
            and all(satisfies(mixed_rows, vector) for vector in (identity, rotation)),
            "identity and the common quarter-turn span the two-dimensional mixed centralizer")

    product_rank = rational_rank(product_rows)
    projector = [int(i == j and i // 2 in (0, 3)) for i in range(8) for j in range(8)]
    require(product_rank == 52 and satisfies(product_rows, projector)
            and set(projector[::9]) == {0, 1},
            "the product system has rank 52, nullity 12 and a nontrivial diagonal projector")


if __name__ == "__main__":
    main()
