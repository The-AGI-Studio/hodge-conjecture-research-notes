# Cycle 38 · Comparing divisor classes in the full Fermat Jacobian

We recovered the actual pairs of points behind the candidates in our finite-field model and checked all three class equalities for each candidate. The known common point passed, while none of the 46 mixed candidates passed all three comparisons. This rules out a simultaneous match among the tested mixed markings when the base divisor and all three partner divisors are sums of points over the model’s base field, while cases with conjugate support and the complex intersection remain open.

## Use an exact comparison

Work with the Fermat quartic $`F`$ and three elliptic quotients $`f_j:F\to E`$ of [Cycle 36](cycle-36.md) over $`K=\mathbb F_{361}`$. Write $`O`$ for the elliptic origin, $`\Phi=(f_{j*})_j`$ for the tuple of norms, and $`\Psi`$ for the sum of the three pullback maps on degree-zero classes. With the coherent marking of [Cycle 30](cycle-30.md), $`\Phi\Psi`$ and $`\Psi\Phi`$ are multiplication by two. Thus for a shift $`S\in\{P,Q,P+Q\}`$ with $`\Phi(S)=(s_1,s_2,s_3)`$, the class of the divisor $`\sum_j(f_j^*([3]s_j)-f_j^*(O))`$ is $`S`$. Indeed, $`[6]S=S`$ on five-torsion. This keeps the shift in the full Jacobian. [Beauville, Example 3, on the sign quotients](https://www.numdam.org/article/JEP_2014__1__101_0.pdf#page=8)

For a recovered base divisor $`D_0`$ and a proposed shifted divisor $`D_S`$, the equality $`[D_0-D_S]=S`$ is the linear-equivalence test $`A\sim B`$, where

```math
A = D_0 + \sum_j f_j^*(O),\qquad B = D_S + \sum_j f_j^*([3]s_j).
```

The program evaluates the two points in each pullback fibre by inverting the quotient formulas and checks the resulting coordinates against the curve and the quotient. Pullback points may be in the quadratic extension of $`K`$, even though all searched $`D_0,D_S`$ are supported over $`K`$. A repeated root is counted twice in the fibre.

Choose a product $`\ell`$ of horizontal lines and, when needed, the line at infinity, whose divisor contains $`A`$. If $`n`$ is the degree of $`\ell`$, a homogeneous form $`H`$ of degree $`n`$ yields the test function $`H/\ell`$. We seek a nonzero section with $`\mathrm{div}(H)\ge \mathrm{div}(\ell)-A+B`$. The polynomial quotient by the Fermat equation supplies a basis, since $`H^1(\mathbb P^2,\mathcal O(n-4))=0`$. At each required point the program expands in a local parameter and imposes all vanishing coefficients up to the required order. The resulting matrix has nullity one exactly when the degree-zero line bundle $`\mathcal O_F(A-B)`$ is trivial. In that case the effective degree-zero divisor $`\mathrm{div}(H/\ell)+A-B`$ is zero. The matrix may be computed over the quadratic extension, since extending the field preserves rank. [Stacks Project, projective-space cohomology](https://stacks.math.columbia.edu/tag/01XS) · [Stacks Project, degrees on curves](https://stacks.math.columbia.edu/tag/0AYQ)

## Run the known nonempty control first

The four published divisors of [Cycle 36](cycle-36.md#run-the-nonempty-control) are fibres of the first quotient. For its shifts use just the first summand in the formula for $`A,B`$, with elliptic arguments $`a,b,a+b`$ in $`B`$. The three matrices are eight by six and have nullities 1, 1 and 1. Keeping the first partner but replacing its shift $`a`$ with $`b`$ gives nullity 0. The false variant which demands equality for that replacement exits with an error.

## Recover all split candidates

The program keeps the actual unordered pairs from the 476 rational points, including repetitions, as it rebuilds the 112,012 distinct norms of the 113,526 split divisors. Across 16 markings, the 46 surviving base norms each give one base divisor and one possible partner for each shift. The table gives the results of the full class comparisons.

| Shift | Comparisons | Class equalities |
| --- | ---: | ---: |
| $`P`$ | 46 | 4 |
| $`Q`$ | 46 | 2 |
| $`P+Q`$ | 46 | 10 |
| All three for the same base and marking | 46 | 0 |

For example, with $`a`$ encoded as `(5,5)`, the base `((4,15,1),(346,23,1))` passes the last comparison with partner `((286,34,1),(342,5,1))` but fails the first two. The script can print all 138 pair comparisons and nullities.

**Scope of the computation.** The mixed intersection is still inconclusive. A $`K`$-rational intersection point remains possible if at least one of the four effective divisors is a closed point of degree two, represented by a conjugate pair over $`\mathbb F_{361^2}`$ rather than two $`K`$-rational points. Every intersection point whose smallest residue field is $`\mathbb F_{361^d}`$ with $`d>1`$ also remains outside the search. Its four effective divisors may have split support over that field or need its quadratic extension. Using the quadratic field to evaluate the known pullback fibres only supplies coefficients for the class comparison. The search makes no assertion of emptiness over an algebraic closure or over $`\mathbb C`$.

Run [the full Jacobian computation](weil_jacobian_divisors.py) with `python -B weil_jacobian_divisors.py`. Add `--show-pairs` to print the actual point pairs and `--control-matrices` to print the four control matrices. The rejected variant is `python -B weil_jacobian_divisors.py --claim-wrong-shift-matches`.
