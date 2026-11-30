"""Check the Fermat marking, then screen split degree-two divisors over F_361."""

from argparse import ArgumentParser
from itertools import combinations_with_replacement, product

from weil_fourfold import require


P = 19
Q = P * P
I = P  # u + v*i is encoded as u + 19*v, with i*i = -1.
ORDER = 20
ZERO = (0, 0)
ORIGIN = None


def add(a, b):
    return (a % P + b % P) % P + P * ((a // P + b // P) % P)


def neg(a):
    return -(a % P) % P + P * (-(a // P) % P)


def mul(a, b):
    x, y = a % P, a // P
    u, v = b % P, b // P
    return (x*u - y*v) % P + P * ((x*v + y*u) % P)


def inv(a):
    x, y = a % P, a // P
    norm_inv = pow((x*x + y*y) % P, -1, P)
    return x*norm_inv % P + P * (-y*norm_inv % P)


def power(a, n):
    result = 1
    for _ in range(n):
        result = mul(result, a)
    return result


def divide(a, b):
    return mul(a, inv(b))


def elliptic_add(a, b):
    if a is ORIGIN:
        return b
    if b is ORIGIN:
        return a
    x, y = a
    u, v = b
    if x == u:
        if add(y, v) == 0:
            return ORIGIN
        slope = divide(add(mul(3, mul(x, x)), neg(1)), mul(2, y))
    else:
        slope = divide(add(v, neg(y)), add(u, neg(x)))
    w = add(mul(slope, slope), neg(add(x, u)))
    return w, add(mul(slope, add(x, neg(w))), neg(y))


def multiples(a, count):
    values = [ORIGIN]
    for _ in range(1, count):
        values.append(elliptic_add(values[-1], a))
    return values


def roots_table(exponent):
    table = [[] for _ in range(Q)]
    for a in range(Q):
        table[power(a, exponent)].append(a)
    return table


def elliptic_points():
    squares = roots_table(2)
    return [ORIGIN] + [(x, y) for x in range(Q)
                       for y in squares[add(power(x, 3), neg(x))]]


def marking_polynomial(x):
    # The factor containing the largest positive real root of the 5-division polynomial.
    value = 0
    for coefficient in (1, -12, -26, 52, 1):
        value = add(mul(value, mul(x, x)), coefficient % P)
    return value


def cm(a):
    x, y = a
    return neg(x), mul(I, y)


def elliptic_labels(points):
    for a in points[1:]:
        first = multiples(a, ORDER + 1)
        if first[-1] is ORIGIN and len(set(first[:-1])) == ORDER:
            break
    else:
        raise ArithmeticError("No element of order 20")
    for b in points[1:]:
        second = multiples(b, ORDER + 1)
        if second[-1] is not ORIGIN or len(set(second[:-1])) != ORDER:
            continue
        labels = {elliptic_add(x, y): (j, k)
                  for (j, x), (k, y) in product(enumerate(first[:-1]), enumerate(second[:-1]))}
        if len(labels) == len(points):
            return labels
    raise ArithmeticError("No basis of the elliptic group")


def quotient(point, eta):
    X, Y, Z = point
    numerator = add(power(Z, 2), mul(I, power(X, 2)))
    if Y == 0:
        return ORIGIN if numerator else ZERO
    # Scaling by 1+i takes V^2=U^3+4U to y^2=x^3-x.
    denominator = mul(mul(eta, Y), add(1, I))
    x = divide(mul(2, numerator), power(denominator, 2))
    y = divide(mul(mul(4, Z), numerator), power(denominator, 3))
    return x, y


def fermat_points(fourths):
    affine = [(x, y, 1) for x in range(Q)
              for y in fourths[neg(add(power(x, 4), 1))]]
    infinity = [(x, 1, 0) for x in fourths[neg(1)]]
    return affine + infinity


def rotate(triple):
    return triple[1:] + triple[:1]


def scale(a, n, modulus=ORDER):
    return tuple(n*x % modulus for x in a)


def plus(a, b, modulus=ORDER):
    return tuple((x+y) % modulus for x, y in zip(a, b, strict=True))


def screen_norms(norms, shifts):
    """Yield base norms whose three translates also occur."""
    return (norm for norm in norms if all(plus(norm, shift) in norms for shift in shifts))


def control(abel_images, fibres, a, b, labels):
    # Search for four split fibres in the known degree-two pullback coset.
    A, B = labels[a], labels[b]
    points_by_label = {label: pt for pt, label in labels.items()}
    shifts = [ZERO, A, B, plus(A, B)]
    for base in sorted(points_by_label):
        divisors = [fibres.get(points_by_label[plus(base, scale(shift, -1))])
                    for shift in shifts]
        if any(divisor is None for divisor in divisors):
            continue
        norms = [plus(*(abel_images[pt] for pt in divisor)) for divisor in divisors]
        differences = tuple(plus(norms[0], scale(n, -1)) for n in norms[1:])
        expected = tuple(scale(shift + ZERO + ZERO, 2) for shift in shifts[1:])
        require(differences == expected,
                "nonempty control: three norm differences agree on four effective pullback divisors")
        return a, b, points_by_label[base], divisors, norms[0], expected
    return None


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--claim-control-empty", action="store_true",
                        help="deliberately assert emptiness for the explicit nonempty control")
    args = parser.parse_args()
    elliptic = elliptic_points()
    labels = elliptic_labels(elliptic)
    require(len(elliptic) == len(labels) == 400,
            "elliptic group has 400 points and labels in (Z/20)^2")
    markings = [a for a in elliptic[1:] if marking_polynomial(a[0]) == 0]
    require(len(markings) == 16 and all(
        multiples(a, 6)[-1] is ORIGIN and
        len({plus(scale(labels[a], j), scale(labels[cm(a)], k))
             for j, k in product(range(5), repeat=2)}) == 25 for a in markings),
        "16 algebraic marking candidates, each giving a 25-point elliptic torsion basis")
    fourths = roots_table(4)
    eta = next(root for root in fourths[neg(1)] if power(root, 2) == I)
    points = fermat_points(fourths)
    maps = {pt: (quotient(pt, eta), quotient(rotate(pt), eta), quotient(rotate(rotate(pt)), eta))
            for pt in points}
    images = {pt: tuple(coord for e in row for coord in labels[e]) for pt, row in maps.items()}
    fibres = {}
    for pt, row in maps.items():
        fibres.setdefault(row[0], []).append(pt)
    # Each rational singleton over a degree-two quotient is a doubled pullback divisor
    # only at a ramification point, which has X=0 for this quotient.
    fibres = {e: pts if len(pts) == 2 else pts * 2
              for e, pts in fibres.items() if len(pts) == 2 or (len(pts) == 1 and pts[0][0] == 0)}
    witness = next((w for a in markings if (w := control(images, fibres, a, cm(a), labels))), None)
    require(witness is not None, "nonempty control produced four explicit effective degree-two divisors")
    a, b, base, divisors, control_norm, control_differences = witness
    print("field encoding u+19v; eta, control a, b and base:", eta, a, b, base)
    print("control divisors:", divisors)
    # Necessary norm test on effective degree-two divisors with both points rational.
    # Equality in these three quotients alone does not identify a Jacobian class.
    norm_set = {plus(a, b) for a, b in combinations_with_replacement(images.values(), 2)}
    require(len(points) == 476, f"Fermat rational points: {len(points)}")
    print("unordered rational-support divisors:", len(points) * (len(points) + 1) // 2)
    require(len(norm_set) == 112012, f"distinct degree-two norm triples: {len(norm_set)}")
    control_shifts = tuple(scale(difference, -1) for difference in control_differences)
    control_survivors = set(screen_norms(norm_set, control_shifts))
    require(control_norm in control_survivors,
            "shared norm screen retains the explicit control's base triple")
    if args.claim_control_empty:
        require(not control_survivors, "deliberately false emptiness of the screened control")

    counts = []
    for a in markings:
        A, B = labels[a], labels[cm(a)]
        mixed_P = A * 3
        mixed_Q = B + scale(B, 2) + scale(B, 3)
        shifts = tuple(scale(s, -1) for s in (mixed_P, mixed_Q, plus(mixed_P, mixed_Q)))
        counts.append(sum(1 for _ in screen_norms(norm_set, shifts)))
    require(sorted(counts) == [0]*4 + [1]*4 + [2]*2 + [5]*2 + [7]*4,
            f"surviving norm triples by marking (sorted): {sorted(counts)}")


if __name__ == "__main__":
    main()
