# Cycle 45 · Specializing the Fermat marking at 19

We checked whether the prescribed complex point on the elliptic quotient can reduce to the point used in the finite-field theta model. Exact polynomial arithmetic gives a place above 19 with the required coordinates, and the four divisor comparisons fit in one proper family. This supplies the comparison for this marking; an independent mathematical check of the resulting complex intersection is still pending.

## The marked place

In the [explicit elliptic marking](cycle-36.md), $`\eta=\exp(\pi i/4)`$, $`i=\eta^2`$, and $`a=(x_a,y_a)`$ lies on $`E:y^2=x^3-x`$. The coordinate $`x_a`$ is the largest positive real root of
```math
H(x)=x^8-12x^6-26x^4+52x^2+1 .
```
The coordinate $`y_a`$ is negative. Set $`K=\mathbb Q(\eta)=\mathbb Q(i,\sqrt{2})`$ and $`L=K(x_a,y_a)`$. The resultant in $`x`$ is
```math
\mathrm{Res}_x(H(x),y^2-x^3+x)
=y^{16}-2128y^{12}-97696y^8+11008y^4+256 .
```
Exact factorization over $`K`$ gives a single irreducible factor of degree $`16`$. Since $`y_a`$ is a root, $`[K(y_a):K]=16`$. The two successive monic equations for $`x_a,y_a`$ give $`[L:K]\le 8\cdot2=16`$. Thus the degree is exactly $`16`$. The real choice fixes the embedding in $`\mathbb C`$; this degree argument accounts for every pair of coordinates in the field presentation, including the exact point with that real sign.

Indeed $`\mathbb Z[\eta][x,y]/(H(x),y^2-x^3+x)`$ is free of rank $`16`$ over $`\mathbb Z[\eta]`$ by monic division. Its natural evaluation in $`L`$ is injective because it becomes an isomorphism onto $`L`$ over $`K`$, and the original ring has no $`\mathbb Z[\eta]`$-torsion. It is therefore the order $`\mathbb Z[\eta,x_a,y_a]`$ in $`L`$.

Over $`\mathbb F_{19}[i]`$ with $`i^2=-1`$, assign $`\eta\mapsto16+3i`$, $`x_a\mapsto5`$, $`y_a\mapsto5`$. The square of $`16+3i`$ is $`i`$, and $`H(5)=0`$ and $`5^2=5^3-5`$ modulo $`19`$. These equations give a residue map onto $`\mathbb F_{19}[i]`$, since the image contains $`i`$. The kernel gives a maximal ideal of the order. The base prime in $`\mathbb Z[\eta]`$ is unramified at $`19`$ since $`T^4+1`$ is separable modulo $`19`$. Over its local ring, the Jacobian determinant of the two monic equations at the selected solution is $`H'(5)\cdot 10=17`$ modulo $`19`$, so the local algebra is étale there. Its localization at the selected maximal ideal is a discrete valuation ring with residue field $`\mathbb F_{19}[i]`$. This is a place of $`L`$ at which the complex marking specializes as prescribed. [Stacks Project, Lemma 29.37.15(8), the étale Jacobian criterion](https://stacks.math.columbia.edu/tag/02GU) · [Stacks Project, étale morphisms and regularity](https://stacks.math.columbia.edu/tag/0AH7)

In the field encoding $`r+19s`$ for $`r+si`$, the images are $`\eta=73`$, $`i=19`$, $`a=(5,5)`$ and $`b=(-x_a,iy_a)=(14,95)`$. These are the parameters of the [six-point residual computation](cycle-42.md). The script finds eight distinct roots of $`H`$ and sixteen distinct pairs in this residue field. The point $`(5,6)`$ fails the same elliptic-equation check, with nonzero residual difference $`11`$. This check does not reject the point $`(5,14)`$ with the opposite sign, which is another solution of the equations.

## The relative divisor comparison

Use the discrete valuation ring just identified. The affine charts of the relative Fermat quartic are flat, since each is defined by a polynomial monic in one variable. The quartic is smooth: the three partial derivatives $`4X^3,4Y^3,4Z^3`$ have no common projective zero in either fibre. Its fibres are geometrically integral, since distinct components of a plane curve meet and would give a singular point. The family is proper and has the section $`[\eta:0:1]`$. Its relative Jacobian is an abelian scheme, and subtraction of twice the section identifies its separated degree-two Picard scheme with the Jacobian. The elliptic equation has discriminant $`64`$, a unit at $`19`$, and $`a,b`$ are sections. [Conrad, Picard functors for curves, Theorem 4.4](https://math.stanford.edu/~conrad/248BPage/handouts/pic.pdf#page=4)

The three quotient maps used in the marking extend with the same formulas. On the first quotient set $`t=\eta Y/Z`$, $`s=i(X/Z)^2`$, $`s^2=1-t^4`$, and use $`u=2(1+s)/t^2`$, $`v=4(1+s)/t^3`$, followed by scaling by $`1+i`$ as in [the explicit marking](cycle-36.md). Near $`t=0`$, either $`1-s`$ or $`1+s`$ is a unit. In the first case use $`1+s=t^4/(1-s)`$ to remove both denominators. In the second case, write the projective coordinates on $`v^2=u^3+4u`$ as $`[2t(1+s):4(1+s):t^3]`$. At infinity use $`w=1/t`$ and $`r=s/t^2`$ so that $`u=2(w^2+r)`$ and $`v=4w(w^2+r)`$ are regular. On the Fermat chart at $`Z=0`$, these last coordinates use $`w=Z/(\eta Y)`$ and $`r=X^2/Y^2`$. Rotation gives the other two maps. All these expressions use units at $`19`$ where required, so they give the same maps on the special fibre. Hence the pullbacks defining $`P=[3]\Psi(a,a,a)`$ and $`Q=[3]\Psi(b,2b,3b)`$ also specialize to the computed shifts.

To state properness without a flatness assumption on the intersection, take eight ordered points on the relative Fermat curve, grouped into four pairs. Denote their four effective divisors by $`D_0,D_1,D_2,D_3`$. Impose the three equalities in the relative degree-two Picard scheme
```math
[D_0]=[D_1]+P,\qquad [D_0]=[D_2]+Q,\qquad [D_0]=[D_3]+P+Q .
```
The pair-to-class maps are morphisms since the sum of two sections of a smooth curve defines a relative effective divisor, including when the sections coincide. The equalities pull back the diagonal of a separated scheme, hence give a closed subscheme of the proper product of eight copies of the curve. It is proper over the valuation ring. In every geometric fibre its projection to the first class has image exactly the four-theta intersection: over an algebraically closed field every effective divisor of degree two is a sum of two points, with repetition allowed. This is the proper comparison to which the valuative criterion applies. No flatness or constancy of intersection length enters this construction. [Stacks Project, valuative criterion for properness](https://stacks.math.columbia.edu/tag/0BX5)

The arithmetic test and the proper comparison are recorded here. The deduction about the complex mixed intersection is awaiting review of the special-fibre calculation and its match to this incidence scheme. Even that deduction would concern one quadruple for one marking.

## Reproduce the computation

Use [the specialization script](weil_theta_specialization.py) with Python and SymPy 1.13.3. The second command rejects the wrong height through the same elliptic-equation check.

```sh
python -B weil_theta_specialization.py
python -B weil_theta_specialization.py --wrong-height
```
