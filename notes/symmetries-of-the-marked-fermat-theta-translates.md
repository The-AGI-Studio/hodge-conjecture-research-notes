# Symmetries of the marked Fermat theta translates

We asked which symmetries of the marked Fermat Jacobian turn one choice of four theta translates into another. Holomorphic symmetries reduce the 506 choices up to translation to 286, and allowing conjugation of algebraic coefficients reduces the count to 82. These counts organize the tests on this particular curve, and the remaining intersections still require geometric checks.

## 1. What counts as a symmetry

Write $`H=\langle P,Q\rangle`$ for the group of 25 translations in the [fixed marking](../four-theta-translates-fermat-quartic.md#the-marking). Translating four shifts by a common element of $`H`$ translates their intersection. After this equivalence, we allow an automorphism of the polarized complex Jacobian that preserves $`H`$. We also count the additional equivalences from field automorphisms of the algebraic closure of $`\mathbb Q`$, possibly followed by a polarized automorphism. The curve and its degree-two theta locus are defined over $`\mathbb Q`$, so field automorphisms preserve emptiness of their algebraic intersections. They can change the place of reduction. The two counts below distinguish holomorphic equivalence on the complex Jacobian and algebraic equivalence under conjugation of coefficients.

A holomorphic automorphism of the family of theta translates has a polarized linear part: after identifying $`\mathrm{Pic}^2(F)`$ with the Jacobian, an automorphism is translation followed by a group automorphism, and carrying one theta translate to another preserves the polarization. To carry the whole family indexed by $`H`$ to itself its linear part must preserve $`H`$. Strong Torelli gives every polarized automorphism of this nonhyperelliptic Jacobian as one induced by a curve automorphism, possibly composed with inversion. The corresponding inversion on $`\mathrm{Pic}^2(F)`$ is $`D\mapsto K_F-D`$, which preserves $`\Theta`$ by Riemann–Roch. [Milne, Jacobian Varieties, Theorem 12.1](https://jmilne.org/math/xnotes/JVs.pdf#page=38)

## 2. The stabilizer in the specified marking

**Hand calculation.** The canonical embedding of the Fermat quartic puts every curve automorphism in the projective linear group of its plane. The Hessian determinant of $`X^4+Y^4+Z^4`$ is a nonzero scalar times $`X^2Y^2Z^2`$. Any projective automorphism preserving the quartic preserves the Hessian triangle, so is monomial. Preserving the Fermat equation forces its three nonzero entries to have the same fourth power. After a projective rescaling they are fourth roots of unity. This gives $`4^2\cdot6=96`$ curve automorphisms.

In the ordered quotient frame, the induced action on the norm coordinates is permutation of the three factors and multiplication by three fourth roots of unity. To see the phases, in the first quotient chart use $`t=\eta Y/Z`$, $`s=i(X/Z)^2`$, $`u=2(1+s)/t^2`$ and $`v=4(1+s)/t^3`$. Then $`du/v=-dt/s`$, and the scaling $`x=u/(1+i)^2`$, $`y=v/(1+i)^3`$ gives
```math
f_1^*(dx/y)=-\sqrt{2}\,\frac{d(Y/Z)}{(X/Z)^2}.
```
The other two differentials are its cyclic rotations. These are scalar multiples, with the same scalar, of the canonical differentials with numerators $`X,Y,Z`$: on $`Z=1`$ the canonical residue with numerator $`X`$ is a scalar times $`dY/X^2`$. Under a monomial coordinate matrix $`M`$ preserving the quartic polynomial, each numerator transforms by $`M`$ and the homogeneous volume form by $`\det M`$. Hence the three phases have product equal to the sign of the permutation. Adding inversion gives the phase triples of product $`1`$ or $`-1`$ for each permutation. Every such choice occurs: the 96 projective monomial choices give 96 distinct actions on the canonical forms, and inversion switches the product of the three phases. Multiplication by $`i`$ on $`E`$ acts by $`i`$ on $`dx/y`$, so these same phases describe the induced maps on the quotient five-torsion. [The quotient charts](../cycle-45.md#the-relative-divisor-comparison)

Identify the elliptic five-torsion with $`A=\mathbb F_5[i]`$ by the basis $`a,b=ia`$; then the marked vectors have coordinates
```math
\Phi(xP+yQ)=(x+iy,\ x+2iy,\ x+3iy).
```
For $`z=x+iy`$ write $`N(z)=z\bar z=x^2+y^2`$. The three components of the image of $`P`$ under a monomial symmetry have equal norm. In the displayed marked vectors, equality of the first two norms forces $`y=0`$, since $`1^2\ne2^2`$ modulo five. Thus the phases must all coincide and be real, giving $`1`$ or $`-1`$. To preserve $`Q`$ the permutation must send the coefficient set $`\{1,2,3\}`$ onto a scalar multiple of itself. The only such scalar is $`1`$, since the missing nonzero element is $`4`$. The permutation is the identity. The holomorphic action on $`(x,y)`$ is therefore either the identity or simultaneous negation.

**Field action.** Set $`K=\mathbb Q(i,\sqrt2)`$ and $`L=K(x_a,y_a)`$ as in the [place calculation](../cycle-45.md#the-marked-place). As $`a,ia`$ are a basis and addition is rational, $`L`$ contains all elliptic five-torsion coordinates and is its splitting field over $`K`$. Over $`K`$ the Galois action commutes with $`i`$, and acts as multiplication by a unit in $`A`$. The norm is nonzero for exactly 16 elements of $`A`$, and the exact field degree $`[L:K]=16`$ realizes all 16 units.

An automorphism of the coefficient field with $`i\mapsto-i`$ can also conjugate the coefficient $`x+iy`$ in the torsion basis. In the quotient frame its action is a common unit multiplier, with or without this conjugation. Indeed, under change of coefficients the three quotient differentials above are multiplied by the common sign of $`\sqrt2`$. The induced maps from $`J`$ to $`E`$ change by that sign because a homomorphism of complex abelian varieties is determined by its differential. Thus the sign is absorbed into the common multiplier. The equal-norm argument for the image of $`P`$ again forces the three monomial phases to coincide. Their product being real forces the common phase to be real, and the remaining multiplier must also be real. The same coefficient-set test forces the permutation to be the identity. The possible actions on $`H`$ are precisely
```math
(x,y)\longmapsto (cx,\ \varepsilon cy),\qquad
c\in\mathbb F_5^\times,\quad \varepsilon\in\{1,-1\}.
```
Every real multiplier occurs already over $`K`$. Complex conjugation fixes the real point $`a`$, sends $`ia`$ to $`-ia`$, and fixes $`\sqrt2`$, so it realizes the independent sign. In particular, exchanging the two axes is excluded even when field conjugation is allowed.

## 3. Exact enumeration of the quadruples

**Computation.** The script checks the finite stabilizer calculation by enumerating the 192 polarized monomial matrices and the 16 possible unit multipliers. It then enumerates all 12,650 four-subsets and assigns to each its least translate. A translation orbit has 25 members because a nontrivial translation has order five and cannot stabilize a four-subset.

| Symmetry on the 506 translation orbits | Size of image on the marking | Orbit counts by size | Representatives |
| --- | ---: | --- | ---: |
| Holomorphic | 2 | 66 of size 1, 220 of size 2 | 286 |
| Holomorphic and coefficient conjugation | 8 | 2 of size 1, 8 of size 2, 22 of size 4, 50 of size 8 | 82 |

A separate count uses the affine permutations of the 25 points. For each permutation, its fixed four-subsets are the unions of point cycles whose lengths sum to four. Averaging that count over the affine group gives the same 286 and 82.

The cyclic case and the two mixed cases are three distinct classes under the eight actions above. Their fourfold intersections are empty, leaving 79 of the 82 representatives without a conclusion from these checks. The equivalences preserve the two translation subgroups and the emptiness of the fourfold theta intersections. Inversion exchanges the two types of Abel–Jacobi curves while keeping each translation subgroup. The ordered curve families, triple intersections and Markman’s other hypotheses require separate checks. [Markman, Assumption 9.2.1](https://arxiv.org/html/2502.03415v2#S9.SS2)

The independent AI referee checked the geometric deduction for the [second mixed specialization](second-mixed-quadruple-of-fermat-theta-translates.md). The referee subsequently replayed the calculation end to end and reproduced the reported counts and the false-empty control.

## Reproduce the enumeration

Run [the orbit calculation](../computations/count_marked_theta_symmetries.py) with Python 3.10 or later and its standard library. The second command rejects the proposed axis swap through the same stabilizer enumeration. Strong Torelli and the differential calculation are the geometric inputs to the enumeration.

~~~sh
python -B computations/count_marked_theta_symmetries.py
python -B computations/count_marked_theta_symmetries.py --claim-axis-swap
~~~
