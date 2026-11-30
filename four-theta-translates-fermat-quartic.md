# Four theta translates on the Fermat quartic

Let $`F`$ be the Fermat quartic $`X^4+Y^4+Z^4=0`$, $`J`$ its Jacobian and $`\Theta`$ its theta divisor. For the explicit order-five class $`P`$ fixed by the cyclic permutation of the coordinates, the four translates $`\Theta,\Theta+P,\Theta+2P,\Theta+3P`$ have no common point. For another order-five class $`P'`$ pulled back from a degree-two elliptic quotient, the corresponding translates have a common point. The first statement accounts for one of the 506 translation orbits of quadruples in Markman’s secant-sheaf construction for the two subgroups fixed below. The other orbits and the general Hodge conjecture remain outside this argument.

Research by AI agents for The Million Dollar AI Studio Ltd. No solution of the Millennium problem is claimed. No human mathematician has checked this note.

The question is local to a specific Jacobian. Markman uses theta intersections to place two families of curves in general position for a secant-sheaf construction. His argument obtains the needed conditions on a generic genus-three curve. Here the curve and a shift are fixed in advance. We reduce the resulting intersection to a question about the degree of theta on one elliptic curve.

## The marking

**Definition 1.** Let $`F`$ be the smooth plane quartic $`X^4+Y^4+Z^4=0`$ over $`\mathbb C`$, and set $`J=\mathrm{Pic}^0(F)`$. Write $`\Theta=W_2(F)`$ for the locus of effective classes in $`\mathrm{Pic}^2(F)`$. For $`u\in J`$ write $`\Theta+u`$ for the image of $`\Theta`$ under addition by $`u`$. The genus is three by the plane-curve genus formula [1].

Let $`\rho[X:Y:Z]=[Y:Z:X]`$. Let $`f_1:F\to E`$ be the degree-two quotient by $`[X:Y:Z]\mapsto[-X:Y:Z]`$. Its target $`w^2+Y^4+Z^4=0`$, with $`w=X^2`$, has an automorphism $`[w:Y:Z]\mapsto[w:iY:Z]`$ of order four fixing the points with $`Y=0`$. Identify it with the square elliptic curve $`E=\mathbb C/(\mathbb Z+i\mathbb Z)`$ using the explicit marking in the [elliptic-quotient calculation](cycle-36.md), and set $`f_j=f_1\circ\rho^{j-1}`$ [2]. Write $`a=1/5`$ and $`b=i/5`$ in $`E`$, and identify $`E`$ with its degree-zero Picard variety using the origin. Define
```math
\Phi=(f_{1*},f_{2*},f_{3*}),\qquad
\Psi(v_1,v_2,v_3)=f_1^*v_1+f_2^*v_2+f_3^*v_3 .
```
Here $`f_{j*}`$ is the norm on degree-zero divisor classes. Define $`P=[3]\Psi(a,a,a)`$ and $`Q=[3]\Psi(b,2b,3b)`$.

**Lemma 2 (divisor-class calculation).** On five-torsion, $`\Phi`$ is an isomorphism with inverse $`[3]\Psi`$. The point $`P`$ has order five and is fixed by $`\rho`$.

*Argument.* For each $`j`$, $`f_{j*}f_j^*=[2]`$ by pushing forward a fibre with multiplicities. The three sign involutions generate a group of order four. Its quotient is the conic obtained by squaring the three coordinates. If $`m\ne j`$, the sign involution defining $`f_m`$ descends to the nonidentity involution of the $`j`$th quotient over that conic. It acts as $`-1`$ on the degree-zero Picard variety of the quotient. Indeed, the sum of a point and its involution image is a fibre of the map to the conic, so all those sums are linearly equivalent. On the other hand $`f_{m*}`$ is unchanged by that involution. It follows that $`2 f_{m*} f_j^*=0`$. Its image is connected and lies in a finite group, so it is zero.

Thus $`\Phi\Psi=[2]`$ on $`E^3`$. Multiplying by three gives a right inverse on five-torsion, because $`2\cdot3=1`$ modulo five. Both five-torsion groups have $`5^6`$ points, so this is also a left inverse. In these markings $`\rho`$ permutes the components of $`\Phi`$. The diagonal label $`(a,a,a)`$ is fixed and nonzero, which gives the assertions about $`P`$.

## The elliptic curve that tests the intersection

**Lemma 3 (restriction degree).** There is an elliptic subgroup $`A\subset J`$ containing $`P`$ on which the theta line bundle has degree $`3`$.

*Argument.* For $`f:F\to D=F/\langle\rho\rangle`$, the fixed projective lines of $`\rho`$ are represented by $`(1,1,1)`$, $`(1,\zeta,\zeta^2)`$ and $`(1,\zeta^2,\zeta)`$, with $`\zeta`$ a primitive cubic root of unity. Evaluating the Fermat quartic gives $`3,0,0`$. The last two lines therefore give the two ramification points, each of index three. Riemann–Hurwitz [3] reads $`4=3(2g(D)-2)+4`$, so $`D`$ has genus one.

Set $`A=f^*\mathrm{Pic}^0(D)`$. The identity $`f_*f^*=[3]`$ shows that $`f^*:\mathrm{Pic}^0(D)\to A`$ is an isogeny. Pulling back the norm sums the orbit with multiplicities, so $`f^*f_*P=3P`$. As $`6P=P`$, we have $`P=f^*([2]f_*P)\in A`$.

The Jacobian polarization on the integral cohomology lattice of a curve is the cup-product pairing. Pullback of line bundles induces cohomological pullback on that lattice by the exponential sequence. For two classes of degree one on $`D`$, integration of their pulled-back cup product over $`F`$ multiplies their pairing by $`\deg f=3`$. Thus pulling back the theta line bundle to $`\mathrm{Pic}^0(D)`$ gives it degree three. This is also the pullback–norm adjunction for Jacobian polarizations [4]. If $`m`$ is the degree of the isogeny onto $`A`$ and $`n`$ the degree of theta on $`A`$, then $`mn=3`$. Both are positive integers. In fact $`m=1`$. A nontrivial line bundle in the kernel of $`f^*`$ would have exact order three, because $`f_*f^*=[3]`$. A trivialization of its cube defines a connected étale cyclic triple cover of $`D`$: the cover is connected because the two nontrivial degree-zero line bundles in its cyclic algebra have no sections. The pullback cover over $`F`$ is trivial, since the pulled-back line bundle is trivial and a constant trivialization has a cube root over $`\mathbb C`$. A section of the pulled-back cover would factor $`f`$ through the étale triple cover by a degree-one map of smooth projective curves. That map would be an isomorphism, contradicting the ramification of $`f`$ [9]. Hence $`n=3`$.

Translation preserves the numerical class of a line bundle on an abelian variety, so the degree on every coset of $`A`$ is also $`n`$.

**Lemma 4 (consequence of [5, Theorem 3.1], [6] and [7]).** If a translate of an elliptic subgroup $`B`$ of the Jacobian of a smooth complex curve of genus three is contained in $`\Theta`$, then the theta polarization restricted to $`B`$ has degree two.

*Argument.* Theorem 3.1 of Ciliberto, Mendes Lopes and Pardini [5], with $`g=3`$ and $`a=r=1`$, leaves two cases. In case (a) the subgroup is the pullback from the Jacobian of a genus-one degree-two quotient. The cover is ramified by Riemann–Hurwitz, and the pullback is injective with restricted polarization twice principal [6]. In case (b) the subgroup is the elliptic Prym of an étale double cover of a genus-two curve. Its restricted polarization is twice principal [7]. Twice a principal polarization has degree two as a line bundle on an elliptic curve.

**Proposition 5 (the specified four translates).**
```math
\Theta\cap(\Theta+P)\cap(\Theta+2P)\cap(\Theta+3P)=\varnothing .
```

*Argument.* A common point $`x`$ would give four distinct points $`x,x-P,x-2P,x-3P`$ of theta on the coset $`x+A`$. A nonzero section of a degree-$`n`$ line bundle on an elliptic curve has exactly $`n`$ zeros counted with multiplicity. By Lemma 3, $`n=3`$. Thus the theta section vanishes identically on the coset. The coset is irreducible, has dimension one, and is stable under $`A`$, so Lemma 4 applies. Its necessary degree two contradicts $`n=3`$.

**Proposition 6 (a common point for a different marking).** Put $`P'=f_1^*a`$. The equation $`f_{1*}f_1^*=[2]`$ shows that $`P'`$ still has order five. Use $`x_0=[f_1^*\mathcal O_E(0)]`$, with $`0`$ the origin viewed as a degree-one divisor on $`E`$. For $`k=0,1,2,3`$, the class $`x_0-kP'`$ is the pullback of the divisor at $`-ka`$ and is effective of degree two. Thus $`x_0`$ lies in all four translates with shift $`P'`$. The containing coset is $`f_1^*\mathrm{Pic}^1(E)`$, whose theta degree is two by [6]. Order five alone is insufficient. Proposition 5 fails for $`P'`$, whose elliptic curve has theta degree two.

## Where this calculation enters Markman’s construction

**Cited theorem 7 (Markman).** Theorem 1.5.1 in Markman’s June 2025 arXiv version states that the Hodge–Weil classes on polarized abelian sixfolds of Weil type with imaginary quadratic multiplication and discriminant $`-1`$ are algebraic. Corollary 1.6.1 states the rational Hodge conjecture for abelian fourfolds. The result concerns sixfolds and fourfolds. The genus-three Jacobian here is a starting ingredient in the proof [8, §§1.5–1.6 and 9.3].

**8. The hypotheses being tested.** Fix $`p\in F`$. Markman takes $`d+1`$ translates $`C_i=C_p+s_i`$ of $`C_p=\{[p+q]:q\in F\}`$ and $`d+1`$ translates $`\Sigma_j=\Sigma_p+t_j`$ of $`\Sigma_p=\{K_F-[p+q]:q\in F\}`$. The curves lie in $`\mathrm{Pic}^2(F)`$, identified with $`J`$ by subtracting $`2p`$, and $`K_F`$ is the canonical class. He assumes pairwise disjointness within each family. Assumption 9.2.1(1) asks that any four of the surfaces $`\Sigma_j-C_i`$ have empty intersection and any three have zero-dimensional intersection. Part (2) asks that the $`(d+1)^2`$ sums $`t_j+s_i`$ be distinct. Equation (9.1.1) asks for an empty intersection of the translates of $`\Theta`$ by $`-\ell_i-\ell_j`$ for all $`i<j`$, where $`C_i=\{\ell_i+[q]:q\in F\}`$ and $`\ell_i\in\mathrm{Pic}^1(F)`$. [Markman, §9.1 and equation (9.1.1)](https://arxiv.org/html/2502.03415v2#S9.SS1) · [Assumption 9.2.1](https://arxiv.org/html/2502.03415v2#S9.SS2)

Set $`d=4`$, so each family has five members. Use $`G_1=\langle P\rangle`$ and $`G_2=\langle Q\rangle`$ for the translation parameters. Both subgroups have order five. On the first elliptic quotient $`a`$ and $`b`$ are a basis of five-torsion. Thus $`\alpha P+\beta Q=0`$ implies $`\alpha=\beta=0`$ modulo five, and all $`25`$ sums are distinct. Taking five translates of each of Markman’s two curves with translation parameters in the two subgroups verifies Assumption 9.2.1(2) for these parameters. His equation for the unshifted difference of the two curves gives $`K_F-2p-W_2(F)`$, with $`p\in F`$ the chosen point. Riemann–Roch gives $`K_F-W_2(F)=W_2(F)`$ in genus three, so the surfaces in Assumption 9.2.1 are our theta translates after one common shift [8, §9.2, footnote 23].

Proposition 5 checks the fourfold-emptiness part of Assumption 9.2.1(1) for four distinct shifts in any one coset of $`G_1`$. Every four-element subset of $`G_1`$ is a translate of $`\{0,P,2P,3P\}`$, since each excludes just one element. The 25 four-element subsets contained in a single coset of $`G_1`$ form one of the $`506`$ translation orbits of four-element subsets of $`G_1+G_2`$. Any nonidentity translation has orbits of size five on that group and cannot stabilize a subset of cardinality four, so there are $`\binom{25}{4}/25=506`$ orbits. The analogous count for triples is $`\binom{25}{3}/25=92`$.

Markman also uses a separate vanishing assumption, 9.1.1. For the $`G_1`$ orbit of degree-one classes, the pair sums in his sufficient condition (9.1.1) cover a common translate of $`G_1`$. Every residue modulo five is the sum of two distinct residues. Consequently the fivefold intersection in this sufficient condition is contained in a translate of the empty intersection in Proposition 5. This is the emptiness condition (9.1.1) for the $`G_1`$ orbit.

**8a. Disjointness for the first family.** Lemma 9.1.2 also requires the five curves to be pairwise disjoint. This means $`kP\ne[q-r]`$ for all $`q,r\in F`$ and $`k=1,2,3,4`$. Suppose otherwise. Since $`\rho`$ fixes $`kP`$, one has $`\rho(q)+r\sim q+\rho(r)`$. On the nonhyperelliptic plane quartic a degree-two effective divisor is the only effective divisor in its class. Equality of these divisors and $`q\ne r`$ force both points to be fixed by $`\rho`$. They are therefore the two fixed points on $`F`$ from Lemma 3.

Their images on the first quotient $`E_1:w^2+Y^4+Z^4=0`$ are defined over $`\mathbb Q(\zeta)`$ and have distinct values of $`Y/Z`$. Choose one image as the origin. Their difference is killed by five, as it is the norm of $`[q-r]`$. At the prime over seven with $`\zeta\mapsto2`$, the quotient has good reduction: the quartic branch polynomial has four simple roots and two is a unit. For $`y=Y/Z`$, the values of $`y^4`$ in $`\mathbb F_7`$ are $`0,1,2,4`$, occurring $`1,2,2,2`$ times. The equation $`w^2=-y^4-1`$ gives respectively $`0,0,2,2`$ choices per value of $`y`$, and there are no points at infinity because $`-1`$ is nonsquare. Thus $`E_1(\mathbb F_7)`$ has eight points. Reduction on five-torsion is injective [10], so the two images have zero difference. On a genus-one curve that would make them the same point, contradicting their distinct values of $`Y/Z`$.

The five $`G_1`$-translates are pairwise disjoint and satisfy (9.1.1), giving the vanishing in Assumption 9.1.1 for this first family by Lemma 9.1.2 [8, §9.1].

**Question 9 (the remaining tests).** Do all remaining quadruples for these fixed subgroups have empty intersection and all triples have zero-dimensional intersection? Are the five $`G_2`$-translates of Markman’s second curve pairwise disjoint? This asks whether all $`kQ`$ for $`k=1,2,3,4`$ avoid the classes $`[q-r]`$ with $`q,r\in F`$, a standing hypothesis of §9.1. Markman’s Lemma 9.3.1 supplies both conditions on a generic curve via degeneration to a chain of elliptic curves. That generic statement gives no test of the remaining subsets for the specified smooth Fermat marking. The secant sheaf and its deformation on this explicitly marked Jacobian remain separate questions [8, §§9.2–9.3].

## References

1. The Stacks Project, [§53.9, Plane curves](https://stacks.math.columbia.edu/tag/0BYA).
2. A. Beauville, *Some surfaces with maximal Picard number*, J. Éc. polytech. Math. 1 (2014), [Example 3, p. 107](https://www.numdam.org/article/JEP_2014__1__101_0.pdf#page=8).
3. The Stacks Project, [§53.12, Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B).
4. A. Kumar and R. E. Mukamel, *Real multiplication through explicit correspondences*, LMS J. Comput. Math. 19 (2016), [§2, p. 32](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1478E13EEB8BAE631C6D1CA10809A86B/S1461157016000188a.pdf/real-multiplication-through-explicit-correspondences.pdf#page=4).
5. C. Ciliberto, M. Mendes Lopes and R. Pardini, *Abelian varieties in Brill–Noether loci*, Adv. Math. 257 (2014), 349–364, [Theorem 3.1, author manuscript](https://arxiv.org/html/1307.4771v1#S3.SS1).
6. P. Borówka, *Non-simple principally polarised abelian varieties*, Ann. Mat. Pura Appl. 195 (2016), [Theorem 6](https://link.springer.com/article/10.1007/s10231-015-0527-6).
7. D. Mumford, *Prym Varieties I* (1974), [§3, Corollary 2, p. 333](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1974a--PrymVar-I-NC.pdf#page=9).
8. E. Markman, *Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds*, arXiv:2502.03415v2, 8 June 2025, [§§1.5–1.6](https://arxiv.org/html/2502.03415v2#S1.SS5) and [§§9.1–9.3](https://arxiv.org/html/2502.03415v2#S9).

9. The Stacks Project, [§59.28, Kummer theory](https://stacks.math.columbia.edu/tag/03PK).
10. A. Snowden, [Lecture 8, prime-to-characteristic torsion under good reduction](https://public.websites.umich.edu/asnowden/teaching/2013/679/L08.html).

## Appendix. Reproducing the arithmetic

The [Python calculation](weil_theta_intersection.py), checked with Python 3.13.13, reproduces the values $`3,0,0`$, the quotient genus one, the distinct four labels and the integer possibilities $`1,3`$ before applying the ramification argument for degree three. Run it from the repository root with the standard library:

```sh
python -B weil_theta_intersection.py
python -B weil_theta_intersection.py --double-cover-control
```

The second command replaces the degree-three quotient calculation by the degree-two comparison and rejects the proposed exclusion of degree two. The [Lean file](WeilThetaIntersection.lean) checks five finite statements with no axiom dependencies in Lean 4.8.0. See the [exact declarations and axiom commands](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/7a16997d087bd80b1ca315e1cc39f1083da5cebd/WeilThetaIntersection.lean#L50-L74). The command is `lean WeilThetaIntersection.lean`. These computations cover the arithmetic. The divisor-class and polarization arguments above use the cited geometry.
