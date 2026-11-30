"""Lift the quarter-turn theta witness over the unramified ring modulo 19 squared."""

from argparse import ArgumentParser
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import weil_conjugate_divisors as extension
import weil_jacobian_divisors as jac
import weil_mixed_theta as base
from weil_theta_triple import shift_divisor


PRIME = 19
M = PRIME * PRIME
WITNESS = (
    ((50909, 86287, 1), (86287, 50909, 1)),
    ((37351, 118015, 1), (100165, 19823, 1)),
    ((27623, 96088, 1), (103072, 34357, 1)),
    ((19823, 100165, 1), (118015, 37351, 1)),
)


def residue_lift(encoded):
    digits = []
    for _ in range(4):
        encoded, digit = divmod(encoded, PRIME)
        digits.append(digit)
    return tuple(digits)


def constant(n):
    return (n % M, 0, 0, 0)


def reduce(z):
    return sum((digit % PRIME) * PRIME**j for j, digit in enumerate(z))


def add(a, b):
    return tuple((u + v) % M for u, v in zip(a, b, strict=True))


def scale(n, z):
    return tuple(n * u % M for u in z)


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    # Basis 1, i, u, iu, with i^2 = -1 and u^2 = 1+i.
    terms = [0] * 4
    for index, x in enumerate(a):
        for position, y in enumerate(b):
            i = (index & 1) + (position & 1)
            u = (index >> 1) + (position >> 1)
            value = (-1 if i == 2 else 1) * x * y
            i %= 2
            if u == 2:
                terms[i] += value
                terms[1-i] += (-1 if i else 1) * value
            else:
                terms[2*u+i] += value
    return tuple(value % M for value in terms)


def power(z, n):
    value = constant(1)
    for _ in range(n):
        value = mul(value, z)
    return value


def inverse(z):
    jac.require(reduce(z) != 0, "local chart denominator must be a unit")
    initial = residue_lift(jac.inverse(reduce(z)))
    return mul(initial, sub(constant(2), mul(z, initial)))


def correct(z, value, derivative):
    jac.require(reduce(value) == 0, "the Hensel input does not solve the residue equation")
    return sub(z, mul(value, inverse(derivative)))


def horner(z, coefficients):
    result = constant(0)
    for coefficient in coefficients:
        result = add(mul(z, result), constant(coefficient))
    return result


def curve_height(x, y):
    return correct(y, sub(power(y, 2), sub(power(x, 3), x)), scale(2, y))


def marked_values():
    eta = residue_lift(jac.ETA)
    eta = correct(eta, add(power(eta, 4), constant(1)), scale(4, power(eta, 3)))
    polynomial = (1, 0, -12, 0, -26, 0, 52, 0, 1)
    derivative = tuple((8-j) * c for j, c in enumerate(polynomial[:-1]))
    x = residue_lift(14)
    x = correct(x, horner(x, polynomial), horner(x, derivative))
    y = curve_height(x, residue_lift(95))
    i = residue_lift(base.I)
    jac.require(power(eta, 2) == i and horner(x, polynomial) == constant(0)
                and power(y, 2) == sub(power(x, 3), x), "marked ring equations")
    return eta, (x, y), (scale(-1, x), mul(i, y))


def point_lift(point, correction):
    x, y, z = tuple(map(residue_lift, point))
    jac.require(z == constant(1) and reduce(y) != 0, "affine quartic chart must use x as parameter")
    x = add(x, scale(PRIME, residue_lift(correction)))
    y = correct(y, add(add(power(x, 4), power(y, 4)), constant(1)), scale(4, power(y, 3)))
    jac.require(add(add(power(x, 4), power(y, 4)), constant(1)) == constant(0),
                "the lifted point is on the quartic")
    return x, y, z


def quotient(point, eta):
    x, y, z = point
    i = residue_lift(base.I)
    numerator = add(power(z, 2), mul(i, power(x, 2)))
    inv = inverse(mul(mul(eta, y), add(constant(1), i)))
    return mul(scale(2, numerator), power(inv, 2)), mul(scale(4, mul(z, numerator)), power(inv, 3))


def elliptic_add(left, right, double=False):
    x, y = left
    a, b = right
    if double:
        slope = mul(sub(scale(3, power(x, 2)), constant(1)), inverse(scale(2, y)))
    else:
        slope = mul(sub(b, y), inverse(sub(a, x)))
    w = sub(power(slope, 2), add(x, a))
    return w, sub(mul(slope, sub(x, w)), y)


def elliptic_negative(point):
    return point[0], scale(-1, point[1])


def norms(divisor, corrections, eta):
    left, right = (point_lift(point, tangent) for point, tangent in zip(divisor, corrections, strict=True))
    return tuple(elliptic_add(quotient(left[j:] + left[:j], eta), quotient(right[j:] + right[:j], eta))
                 for j in range(3))


def verify_residual_witness(a, b):
    labels = base.elliptic_labels(base.elliptic_points())
    by_label = {label: point for point, label in labels.items()}
    p = labels[tuple(map(reduce, a))] * 3
    image = labels[tuple(map(reduce, b))]
    q = image + base.scale(image, 2) + base.scale(image, 3)
    section = extension.extension_sections(extension.extension_fourths())
    origins = shift_divisor(base.scale(p, 0), by_label)
    for divisor, shift in zip(WITNESS[1:], (p, q, base.scale(p, 4)), strict=True):
        pulled = shift_divisor(shift, by_label)
        jac.require(jac.nullity(jac.section_matrix(WITNESS[0] + origins, divisor + pulled, section)) == 1,
                    "full Jacobian equality in the residue field")


def system(eta, divisors, shifts):
    """Use one local elliptic parameter per norm equality at the shared residue point."""
    columns = [norms(divisor, (0, 0), eta) for divisor in divisors]

    def equation(index, dst, src):
        values = []
        for left, right, shift in zip(dst, src, shifts[index-1], strict=True):
            right = elliptic_add(right, shift)
            jac.require(tuple(map(reduce, left)) == tuple(map(reduce, right)), "shared residual elliptic point")
            parameter = 0 if reduce(left[1]) else 1
            value = sub(left[parameter], right[parameter])
            jac.require(all(c % PRIME == 0 for c in value), "first-order equation has zero residue")
            values.append(reduce(tuple(c // PRIME for c in value)))
        return values

    def evaluate(group, values):
        return sum((equation(index, values if group == 0 else columns[0],
                             values if group == index else columns[index])
                    for index in range(1, len(divisors))), [])

    offset = evaluate(0, columns[0])
    basis = []
    for group, divisor in enumerate(divisors):
        for tangent in ((1, 0), (0, 1)):
            perturbed = evaluate(group, norms(divisor, tangent, eta))
            basis.append([jac.add(v, jac.neg(c)) for c, v in zip(offset, perturbed, strict=True)])
    rows = list(map(list, zip(*basis, strict=True)))
    return rows, offset


def ranks(rows, offset):
    augmented = [row + [jac.neg(c)] for row, c in zip(rows, offset, strict=True)]
    return jac.matrix_rank(rows), jac.matrix_rank(augmented)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--claim-control-lifts", action="store_true")
    args = parser.parse_args()
    jac.require(jac.NONSQUARE == 20, "the residue extension uses the expected basis")
    eta, a, b = marked_values()
    verify_residual_witness(a, b)
    twice = elliptic_add(b, b, double=True)
    thrice = elliptic_add(twice, b)
    jac.require(thrice == elliptic_negative(twice), "the CM companion is five-torsion modulo 19 squared")
    twice_a = elliptic_add(a, a, double=True)
    jac.require(elliptic_add(twice_a, a) == elliptic_negative(twice_a), "the marked point is five-torsion modulo 19 squared")
    p, q, fourth = (a,) * 3, (b, twice, thrice), (elliptic_negative(a),) * 3
    triple = ranks(*system(eta, WITNESS[:3], (p, q)))
    target = ranks(*system(eta, WITNESS, (p, q, fourth)))
    repeat = ranks(*system(eta, WITNESS[:3] + (WITNESS[2],), (p, q, q)))
    print("Marked lifts (eta, a, ia):", eta, a, b)
    print("Three translates, ranks:", triple)
    print("Fourth translate 4P, ranks:", target)
    print("Repeated-Q positive control, ranks:", repeat)
    jac.require(triple == (6, 6) and repeat == (8, 8), "three translates and the positive control must lift")
    jac.require(target == (8, 9), "the reported fourth comparison has inconsistent lift equations")
    x, y = fourth[0]
    altered_x = add(x, constant(PRIME))
    altered = (altered_x, curve_height(altered_x, y))
    modified = (altered,) + fourth[1:]
    control = ranks(*system(eta, WITNESS, (p, q, modified)))
    print("Infinitesimal perturbation in quotient 1, ranks:", control)
    jac.require(control == (8, 9), "the infinitesimal control must be obstructed")
    if args.claim_control_lifts:
        jac.require(control[0] == control[1], "false lift of the infinitesimal control")


if __name__ == "__main__":
    main()
