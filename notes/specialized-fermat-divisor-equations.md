# Matching the six Fermat points to the specialized divisor equations

We checked whether a six-point calculation on a finite-field model used the same divisor equations as the family built from the complex marking. The calculation again found six points, and a separate check matched the quotient maps and the signs of the shifts. The result concerns one marking of the finite-field model and supplies inputs for an independent review of the complex question.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## The equations being compared

Over the ring used in [the comparison at 19](../cycle-45.md#the-relative-divisor-comparison), write $`D_0,D_P,D_Q,D_{P+Q}`$ for the four effective divisors of degree two. The incidence equations are $`[D_0-D_S]=S`$ for $`S=P,Q,P+Q`$. The special fibre uses the same signs and supports. In the residue field $`\mathbb F_{361}`$ write $`\Phi`$ for the three elliptic norm maps, $`\Psi`$ for the sum of their pullbacks, and $`O`$ for the elliptic origin. The identity $`\Phi\Psi=[2]`$ and the fact that $`[6]`$ is the identity on five-torsion give the representative
```math
S=\left[\sum_j f_j^*([3]s_j)-\sum_j f_j^*(O)\right],\qquad (s_1,s_2,s_3)=\Phi(S).
```
The three equations therefore use the same sign when written as linear equivalences:
```math
D_0+\sum_j f_j^*(O)\ \sim\ D_S+\sum_j f_j^*([3]s_j).
```
Both sides have degree eight. The finite code compares these two effective divisors and searches for a nonzero section of their degree-zero difference. Such a section exists exactly when the class is zero, and its space is one-dimensional in that case. The function-space calculation uses the [homogeneous-section method](../cycle-38.md#use-an-exact-comparison). Field extension to represent a pullback point leaves the matrix rank unchanged.

The quotient formula in the proper family uses three charts. For $`Z\ne0`$ and $`Y\ne0`$, substituting $`t=\eta Y/Z`$ and $`s=i(X/Z)^2`$ and cancelling denominators gives the homogeneous formulas in the finite search. For $`Y=0`$, $`s`$ is $`1`$ or $`-1`$; the corresponding values are $`O`$ and $`(0,0)`$. At $`Z=0`$, the infinity chart gives $`u=2X^2/Y^2`$ and $`v=0`$ before scaling by $`1+i`$. The comparison checks all three rotations at the 476 base-field points, for 1,428 agreements, and at the support of all eighteen effective divisors in the six triples. It also checks the six pullback points, with multiplicity, for each of $`O`$, $`P`$, $`Q`$ and $`P+Q`$ against the chart formulas. [The marked quotients](../cycle-36.md#fix-the-elliptic-marking)

## What the finite calculation returned

The original [six-point computation](../cycle-42.md) reproduced 5,481 norm-compatible pairs for the first two translates, with three sharing a tangent line and none sharing a line and satisfying the full class equality. It again found a point in the first pair outside the third translate. The three-translate screen returned 131 norm candidates and six distinct base divisors. The six independently recomputed tangent determinants, in the original field encoding, are $`212,39,349,308,250,112`$. For each point, both of the class matrices above have nullity one. Reversing $`Q`$ gives nullity zero for its equation at the first point.

The earlier intersection argument accounts for all six units of the geometric triple-intersection length for this marking. On these six base divisors the fourth condition requires the norm of $`D_0`$ minus $`\Phi(P+Q)`$. A separate targeted enumeration of base-field effective degree-two divisors found no occurrence of any of those six norms. It found one occurrence of the known occupied norm supplied by the first base divisor. This confirms the sign and arithmetic of the fourth filter alongside the earlier geometric length argument. The tangent argument for geometric finiteness of the triple intersection and the deduction about the complex mixed intersection remain matters of mathematical review.

## Appendix. Reproducing the checks

Use Python 3.10 or later with its standard library. The [original enumeration](../weil_theta_triple.py) and the [equation check](../computations/verify_theta_specialization.py) run from the repository root. The first command writes the full replay. The third command must reject the opposite shift with a message about the first triple’s class equality. The original enumeration’s nontransverse comparison can also be rerun separately.

```sh
python -B weil_theta_triple.py > theta-replay.txt
python -B computations/verify_theta_specialization.py theta-replay.txt
python -B computations/verify_theta_specialization.py theta-replay.txt --reverse-q
python -B weil_theta_triple.py --claim-control-transverse
```

The [Lean arithmetic](../WeilThetaTriple.lean) checks the displayed support and line certificates and the length subtraction. The Python equation check rebuilds the comparison matrices through the earlier section routine and evaluates the chart formulas separately. Its geometric use depends on the earlier smoothness, connectedness and intersection-length arguments.
