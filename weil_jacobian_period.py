"""Place the Fermat Jacobian period in the rational Cycle 20 frame."""

from argparse import ArgumentParser

from weil_fourfold import require
from weil_hermitian_frames import COLUMNS, determinant, gram, sum_pairs
from weil_sixfold_projector import multiply


def period_vector(first, second, sign):
    # (2,-i) and (2,+i) are the eigenvectors of the source block.
    return tuple(sum_pairs((multiply((2, 0), a), multiply((0, -sign), b)))
                 for a, b in zip(first, second, strict=True))


def build_planes(reflect_first):
    signs = (-1, 1, 1) if reflect_first else (1, 1, 1)
    positive, negative = [], []
    for index, sign in enumerate(signs):
        first, second = COLUMNS[2 * index:2 * index + 2]
        positive.append(period_vector(first, second, sign))
        negative.append(period_vector(first, second, -sign))
    return positive, negative


def diagonal(matrix):
    return tuple(row[index][0] for index, row in enumerate(matrix))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--reflect-first", action="store_true")
    args = parser.parse_args()

    # The three distinct quotient eigenspaces each contribute two real
    # coordinates. The degree-two pullbacks double the alternating pairing.
    characters = ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))
    require(len(set(characters)) == 3 and all(row.count(1) == 1 for row in characters),
            "three different nontrivial quotient characters give three blocks")
    genus, cover_degree, fixed_points = 3, 2, 4
    twice_quotient_genus = (2 * genus - 2 - fixed_points) // cover_degree + 2
    require(twice_quotient_genus == 2, "four ramification points give quotient genus one")
    upper, lower = -4, 1
    require(upper * lower == -4 and (8 * lower, -8 * upper) == (8, 32),
            "the doubled period block squares to -4 and has positive signed entries 8,32")

    positive, negative = build_planes(False)
    both = gram(positive + negative)
    require(diagonal(both) == (288, 288, 288, -288, -288, -288)
            and all(entry == (0, 0) for i, row in enumerate(both) for j, entry in enumerate(row) if i != j),
            "the two transported planes are orthogonal with Gram entries +288 and -288")
    positive_rows = (0, 1, 4)
    projection = [tuple(column[k] for k in positive_rows) for column in positive]
    require(determinant(projection) == (5400, 0) and positive[0][2] == (-6, 0),
            "projection to the positive coordinate plane has determinant 5400; the period differs from that plane")

    tested, _ = build_planes(args.reflect_first)
    norms = diagonal(gram(tested))
    require(norms == (288, 288, 288),
            f"candidate has positive Gram entries: observed {norms}")


if __name__ == "__main__":
    main()
