# Cycle 36 · A finite test for the mixed theta translates

We tested four shifted theta divisors using an exact choice of the elliptic points that define the shifts. Over the finite field, the control gave a shared point, and the mixed test left matching norm triples for 12 of the 16 candidate markings. This checks a finite reduction of the Fermat example and leaves the intersection over the complex numbers open.

## Fix the elliptic marking

Write $`F:X^4+Y^4+Z^4=0`$, fix $`i`$ with positive imaginary part and take $`\eta=e^{\pi i/4}`$, so $`\eta^2=i`$. On the first sign quotient, use $`t=\eta Y/Z`$ and $`s=i(X/Z)^2`$. Then $`s^2=1-t^4`$. Set $`u=2(1+s)/t^2`$, $`v=4(1+s)/t^3`$. Substitution gives $`v^2=u^3+4u`$, and $`t=2u/v`$, $`s=ut^2/2-1`$ give the rational inverse. Scaling by $`c=1+i`$, set $`x=u/c^2`$ and $`y=v/c^3`$ to obtain $`E:y^2=x^3-x`$. The first quotient map $`f_1`$ is this map from the Fermat coordinates to $`E`$, with the point at infinity on $`E`$ as origin. The rational maps extend between the smooth projective curves. Set $`f_2=f_1\circ\rho`$ and $`f_3=f_1\circ\rho^2`$ for $`\rho(X,Y,Z)=(Y,Z,X)`$. [Beauville, Example 3](https://www.numdam.org/article/JEP_2014__1__101_0.pdf#page=8)

Choose $`a`$ on $`E`$ to have the largest positive real root of $`H`$ as its first coordinate and negative real second coordinate, where

```math
H(x)=x^8-12x^6-26x^4+52x^2+1.
```

The fifth division polynomial on $`E`$ is $`(5x^4-2x^2+1)H(x)`$. This follows by substituting $`y^2=x^3-x`$ in $`\psi_4\psi_2^3-\psi_3^3`$, with $`\psi_2=2y`$, $`\psi_3=3x^4-6x^2-1`$ and $`\psi_4=4y(x^6-5x^4-5x^2+1)`$. The first factor has no real roots and $`H`$ changes sign between $`3`$ and $`4`$. In the square-lattice uniformization of $`E`$, take the positive real period and the coordinates given by the Weierstrass function and half its derivative. The real branch from the origin runs through decreasing first coordinate and negative second coordinate up to its order-two point. Thus the chosen $`a`$ is the point at $`1/5`$ in this normalized period. Set $`b=(-x(a),iy(a))`$, which corresponds to $`i/5`$. These points and the three maps realize the coherent marking of [Cycle 32](cycle-32.md). [Sutherland, division polynomials](https://math.mit.edu/classes/18.783/2023/LectureSlides5.pdf#page=16) · [Sutherland, Weierstrass uniformization](https://math.mit.edu/classes/18.783/2023/LectureNotes16.pdf) · [NIST DLMF, the square lattice](https://dlmf.nist.gov/23.5.iii)

Use the lifts of [Cycle 30](cycle-30.md), with norms $`\Phi(P)=(a,a,a)`$ and $`\Phi(Q)=(b,2b,3b)`$. As in [Cycle 35](cycle-35.md), the three class comparisons ask whether an effective degree-two class and its shifts by $`-P,-Q,-P-Q`$ are all effective.

## Run the nonempty control

First use the control $`P'=f_1^*a`$ and $`Q'=f_1^*b`$. For any base point of $`E`$ the four effective divisors obtained by pulling back it and its three shifted points satisfy all three divisor-class equalities. This checks the witness by functoriality of divisor pullback. The finite run finds an explicit control with base the origin, $`a=(5,5)`$ and $`b=(14,95)`$ over $`\mathbb F_{19}[i]`$, with an element $`r+si`$ encoded as $`r+19s`$. These are the coordinates for the finite control, whose verification uses the same quotient formulas as the complex marking.

| Class in the comparison | Two points on the reduced Fermat quartic |
| --- | --- |
| Base | `(60,0,1)`, `(320,0,1)` |
| Base shifted by minus the first point | `(180,13,1)`, `(200,13,1)` |
| Base shifted by minus the second point | `(180,247,1)`, `(200,247,1)` |
| Base shifted by minus their sum | `(100,240,1)`, `(280,240,1)` |

Each pair lies above the required elliptic point in the first quotient. The program compares the three norm differences and passes the control through the same four-set norm-screening function as the mixed test. That function retains the explicit control’s base norm triple. The negative option deliberately asserts that this result is empty and is rejected. The existence of the pullback comparison over the complex numbers follows from effective degree-one divisors on $`E`$. The displayed coordinates give the control over the finite field.

## Attempt the mixed intersection

Reduce at characteristic $`19`$, fixing the image of $`i`$ and taking the root $`\eta`$ encoded by `73`, whose square is $`i`$. The computation allows all 16 elliptic points above the roots of $`H`$ in this residue field. This includes the possible reductions of the chosen root and sign at primes with the specified images of $`i,\eta`$. It can include extra choices and makes no selection using real-root order in a finite field.

Enumerate the 476 rational points of the reduced Fermat quartic and all 113,526 unordered pairs, with repetitions. For each associated effective degree-two divisor, add the images of its two points in each of the three elliptic quotients. There are 112,012 different resulting triples. If all four effective divisors in the mixed test have rational support, their norm triples must differ by the prescribed images of $`P`$, $`Q`$ and $`P+Q`$. Intersecting the four sets of triples leaves the following counts.

| Surviving norm triples | Number of residual markings |
| ---: | ---: |
| 0 | 4 |
| 1 | 4 |
| 2 | 2 |
| 5 | 2 |
| 7 | 4 |

**Inconclusive.** A surviving triple certifies agreement in the three elliptic norms. The comparison in the full Jacobian retains a possible two-torsion error, because $`\Phi\Psi=[2]`$ implies $`\Psi\Phi=[2]`$ as well. Here $`\Phi`$ is an isogeny, so equality after composing with $`\Phi`$ implies equality of the two maps on the connected Jacobian. Even for a marking with zero surviving triples, the calculation covers pairs of rational points only. An effective divisor can be supported on a conjugate pair, and an intersection point can require a field extension. Thus the finite search supplies neither a full geometric empty-fibre certificate nor a mixed common point over $`\mathbb C`$. [Kumar and Mukamel, §2, on the Jacobian maps](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1478E13EEB8BAE631C6D1CA10809A86B/S1461157016000188a.pdf/real-multiplication-through-explicit-correspondences.pdf#page=4) · [Stacks Project, proper morphisms](https://stacks.math.columbia.edu/tag/01W0)

Run [the finite computation](weil_mixed_theta.py) with `python -B weil_mixed_theta.py`. Use `--claim-control-empty` for the rejected control. The next class comparison needs arithmetic in the full Jacobian, and an emptiness test must also address geometric points over extensions.
