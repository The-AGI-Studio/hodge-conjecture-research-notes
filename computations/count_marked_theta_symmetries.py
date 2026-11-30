"""Count quadruple orbits for the specified Fermat theta marking."""

import argparse
from collections import Counter
from itertools import combinations, permutations, product


FIELD = range(5)
POINTS = tuple(product(FIELD, repeat=2))
ROOTS_OF_UNITY = ((1, 0), (0, 1), (4, 0), (0, 4))
Q_IMAGINARY_PARTS = (1, 2, 3)
IDENTITY = ((1, 0), (0, 1))
INVERSION = ((4, 0), (0, 4))
SWAP = ((0, 1), (1, 0))
EXAMPLES = (
    ((0, 0), (1, 0), (2, 0), (3, 0)),
    ((0, 0), (1, 0), (0, 1), (1, 1)),
    ((0, 0), (1, 0), (0, 1), (2, 1)),
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def multiply(u, v):
    real, imag = u
    other_real, other_imag = v
    return ((real * other_real - imag * other_imag) % 5,
            (real * other_imag + imag * other_real) % 5)


def coordinates_in_marking(image):
    x, y = image[0]
    expected = tuple((x, coefficient * y % 5) for coefficient in Q_IMAGINARY_PARTS)
    return (x, y) if image == expected else None


def stabilizer(monomials, scalars, signs):
    actions = set()
    for perm, phases in monomials:
        for scalar, sign in product(scalars, signs):
            p_image = tuple(multiply(phase, scalar) for phase in phases)
            q_image = tuple(
                multiply(p_image[j], (0, sign * Q_IMAGINARY_PARTS[k] % 5))
                for j, k in enumerate(perm)
            )
            p_column = coordinates_in_marking(p_image)
            q_column = coordinates_in_marking(q_image)
            if p_column is not None and q_column is not None:
                actions.add((p_column, q_column))
    return actions


def representative(subset):
    # A least translate must contain (0, 0), so its origin is one of the four points.
    return min(tuple(sorted(((x - a) % 5, (y - b) % 5) for x, y in subset))
               for a, b in subset)


def transform(subset, matrix):
    (a, b), (c, d) = matrix
    return representative(tuple(((a*x + c*y) % 5, (b*x + d*y) % 5)
                                for x, y in subset))


def orbit(subset, actions):
    return {transform(subset, matrix) for matrix in actions}


def classify(representatives, actions):
    fixed = tuple(sum(transform(subset, matrix) == subset for subset in representatives)
                  for matrix in sorted(actions))
    unseen = set(representatives)
    sizes = Counter()
    while unseen:
        group = orbit(next(iter(unseen)), actions)
        require(group <= unseen, "two computed orbits overlap")
        sizes[len(group)] += 1
        unseen.difference_update(group)
    require(sum(fixed) == len(actions) * sizes.total(), "Burnside count disagrees")
    return sizes, fixed


def affine_burnside(actions):
    # Count fixed subsets directly from cycles on 25 points, before quotienting by translations.
    fixed_total = 0
    for ((a, b), (c, d)), (u, v) in product(actions, POINTS):
        unseen = set(POINTS)
        coefficients = [1, 0, 0, 0, 0]
        while unseen:
            point = next(iter(unseen))
            cycle_length = 0
            while point in unseen:
                unseen.remove(point)
                cycle_length += 1
                x, y = point
                point = ((a*x + c*y + u) % 5, (b*x + d*y + v) % 5)
            for size in range(4, cycle_length - 1, -1):
                coefficients[size] += coefficients[size - cycle_length]
        fixed_total += coefficients[4]
    count, remainder = divmod(fixed_total, len(actions) * len(POINTS))
    require(remainder == 0, "nonintegral affine Burnside count")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claim-axis-swap", action="store_true")
    args = parser.parse_args()

    monomials = tuple((perm, tuple(ROOTS_OF_UNITY[k] for k in exponents))
                      for perm in permutations(range(3))
                      for exponents in product(range(4), repeat=3)
                      if sum(exponents) % 2 == 0)
    units = tuple((x, y) for x, y in POINTS if (x*x + y*y) % 5)
    holomorphic = stabilizer(monomials, ((1, 0),), (1,))
    with_galois = stabilizer(monomials, units, (1, -1))
    expected = {((c, 0), (0, sign*c % 5)) for c, sign in product(range(1, 5), (1, -1))}
    print("Polarized monomial matrices and CM units:", len(monomials), len(units))
    print("Holomorphic and Galois-extended images:", len(holomorphic), len(with_galois))
    require(len(monomials) == 192 and len(units) == 16, "incorrect ambient counts")
    require(holomorphic == {IDENTITY, INVERSION}, "holomorphic image differs")
    require(with_galois == expected, "Galois-extended image differs")
    if args.claim_axis_swap:
        require(SWAP in with_galois, "the marking rules out exchanging P and Q")

    representatives = {representative(subset) for subset in combinations(POINTS, 4)}
    holomorphic_sizes, holomorphic_fixed = classify(representatives, holomorphic)
    galois_sizes, galois_fixed = classify(representatives, with_galois)
    examples = [orbit(sample, with_galois) for sample in EXAMPLES]
    require(len(representatives) == 506, "translation count differs")
    require(all(not left & right for left, right in combinations(examples, 2)),
            "two tested examples use the same symmetry orbit")
    require(not (SWAP in holomorphic or SWAP in with_galois), "axis-swap control leaked")
    affine_counts = tuple(affine_burnside(group) for group in (holomorphic, with_galois))
    require(affine_counts == (holomorphic_sizes.total(), galois_sizes.total()),
            "affine cycle counts disagree with the partition")
    print("Direct affine Burnside counts:", affine_counts)
    print("Translation orbits:", len(representatives))
    print("Holomorphic orbit histogram:", sorted(holomorphic_sizes.items()))
    print("Holomorphic fixed counts:", sorted(holomorphic_fixed))
    print("Galois-extended orbit histogram:", sorted(galois_sizes.items()))
    print("Galois-extended fixed counts:", sorted(galois_fixed))
    print("Sizes of the cyclic, first mixed and second mixed case orbits:",
          tuple(map(len, examples)))


if __name__ == "__main__":
    main()
