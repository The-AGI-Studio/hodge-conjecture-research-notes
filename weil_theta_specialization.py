"""Check an exact place of the marked Fermat elliptic quotient above 19."""

from argparse import ArgumentParser

from sympy import I, Poly, oo, resultant, sqrt, symbols

from weil_jacobian_divisors import ETA, require
from weil_mixed_theta import add, cm, marking_polynomial, mul, multiples, neg


def main():
    arguments = ArgumentParser(description=__doc__)
    arguments.add_argument("--wrong-height", action="store_true",
                           help="claim the height 6 above the selected x-coordinate")
    options = arguments.parse_args()

    x, y = symbols("x y")
    h = x**8 - 12*x**6 - 26*x**4 + 52*x**2 + 1
    curve = y**2 - x**3 + x
    x_polynomial = Poly(h, x)
    require(x_polynomial.count_roots(3, 4) == 1
            and x_polynomial.count_roots(4, oo) == 0,
            "the largest positive real root is isolated between 3 and 4")

    g = Poly(resultant(h, curve, x), y, extension=[I, sqrt(2)])
    expected = y**16 - 2128*y**12 - 97696*y**8 + 11008*y**4 + 256
    require(g.as_expr() == expected, "unexpected elimination polynomial")
    require(g.is_irreducible and g.degree() == 16,
            "expected a degree-sixteen factor over Q(i,sqrt(2))")
    print("Elimination polynomial:", g.as_expr())
    print("Irreducible over Q(i,sqrt(2)); degree:", g.degree())

    i = 19
    require(ETA == 73 and mul(ETA, ETA) == i and mul(i, i) == 18,
            "incorrect images of eta or i")
    ax, ay = 5, (6 if options.wrong_height else 5)
    require(marking_polynomial(ax) == 0, "selected x is not a root")
    difference = add(mul(ay, ay), neg(add(mul(mul(ax, ax), ax), neg(ax))))
    require(difference == 0, f"elliptic equation gives residual difference {difference}")
    require(cm((ax, ay)) == (14, 95) and multiples((ax, ay), 6)[-1] is None,
            "unexpected CM companion or order")

    roots = [value for value in range(19**2) if marking_polynomial(value) == 0]
    h_prime = x_polynomial.diff()
    require(len(roots) == 8, "expected eight distinct residual x roots")
    points = []
    for root in roots:
        right = add(mul(mul(root, root), root), neg(root))
        heights = [height for height in range(19**2) if mul(height, height) == right]
        require(len(heights) == 2 and all(heights),
                "each residual x must have two distinct nonzero heights")
        points.extend((root, height) for height in heights)
    require((ax, ay) in points, "selected point is absent")
    derivative = int(h_prime.eval(ax)) % 19
    jacobian = derivative * (2*ay) % 19
    require(derivative == 15 and jacobian == 17, "selected point is not simple")
    print("Distinct residual x roots and elliptic points:", len(roots), len(points))
    print("Selected (eta, i, a, b):", (ETA, i, (ax, ay), cm((ax, ay))))
    print("Selected derivative and Jacobian determinant modulo 19:", derivative, jacobian)


if __name__ == "__main__":
    main()
