# A mixed theta intersection on the Fermat quartic

We asked whether four specified theta translates on the complex Fermat Jacobian have a common point. At a place above 19, the first three meet in exactly six geometric points and the fourth misses all six, so properness excludes a common point over the complex numbers. The conclusion concerns one fixed marking of one curve.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. An independent AI reviewer checked the argument. No human mathematician has reviewed these notes.

## 1. The four translates

Let $`F`$ be the Fermat quartic and $`\Theta=W_2(F)`$ as in the [cyclic theta-intersection note](../four-theta-translates-fermat-quartic.md#the-marking). Use the explicit cyclically ordered sign quotients $`f_j:F\to E`$, where $`E:y^2=x^3-x`$, and the specified five-torsion basis $`a,b=ia`$. The three norm coordinates of $`P,Q`$ are $`(a,a,a)`$ and $`(b,2b,3b)`$. The comparison concerns
```math
\Theta\cap(\Theta+P)\cap(\Theta+Q)\cap(\Theta+P+Q).
```

## 2. The place and the relative comparison

Write $`K=\mathbb Q(\eta)`$ with $`\eta=\exp(\pi i/4)`$ and $`L=K(x_a,y_a)`$. The monic equations for $`a`$ are $`H(x_a)=0`$, with $`H(x)=x^8-12x^6-26x^4+52x^2+1`$, and $`y_a^2=x_a^3-x_a`$. The resultant after eliminating $`x_a`$ is irreducible of degree 16 over $`K`$ by exact factorization. The monic presentation over $`\mathbb Z[\eta]`$ is free of rank 16. Its generic fibre maps onto $`L`$, which also has degree 16. Thus the presentation is an order in the field of the specified complex point.

In $`\mathbb F_{19}[i]`$, send $`\eta`$ to $`16+3i`$ and $`a`$ to $`(5,5)`$, so that $`b`$ goes to $`(14,5i)`$. The determinant $`H'(5)\cdot10`$ is 17 modulo 19. The presentation is étale at this solution by the invertible Jacobian criterion. Localizing there gives a discrete valuation ring $`R`$ of $`L`$ with residue field $`\mathbb F_{361}`$. The Fermat quartic over $`R`$ is smooth and proper and has the section $`[\eta:0:1]`$. The quotient maps extend on its affine, zero and infinity charts. Their reductions, and hence the reductions of $`P,Q`$, are the ones used below. [Marked place and quotient charts](../cycle-45.md#the-marked-place) · [Stacks Project, Lemma 29.37.15(8)](https://stacks.math.columbia.edu/tag/02GU) · [Stacks Project, étale regularity](https://stacks.math.columbia.edu/tag/0AH7)

The relative $`\mathrm{Pic}^2`$ is separated, using the section to identify it with the relative Jacobian. Group eight ordered points on the relative curve into pairs with effective divisors $`D_0,D_P,D_Q,D_{P+Q}`$. The equations $`[D_0-D_S]=S`$ for $`S=P,Q,P+Q`$ define a closed subscheme of the product of the eight curves by pullback of diagonals. It is proper over $`R`$. In any algebraically closed fibre its image in $`\mathrm{Pic}^2`$ is exactly the fourfold intersection, because every effective divisor of degree two is a pair of points with repetition allowed. [Conrad, Picard functors for curves, Theorem 4.4](https://math.stanford.edu/~conrad/248BPage/handouts/pic.pdf#page=4) · [Comparison of the divisor equations](specialized-fermat-divisor-equations.md)

## 3. The six points in characteristic 19

The reduced smooth plane quartic is nonhyperelliptic. Its effective divisors of degree two are unique in their classes, and theta is embedded by the degree-two Abel map. The normal to theta at a divisor is its secant line in the canonical plane, interpreted as a tangent for a repeated point. [Milne, Jacobian varieties, §5](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=107)

If the first two translates are tangent at a geometric point, their effective divisors $`D_0,D_P`$ have the same normal line. If they share support, subtract a shared point to write $`P=[q-r]`$. For nonzero $`P`$ this ordered pair would be unique, by uniqueness of linearly equivalent effective divisors of degree two. It would then be rational. The three rational norm candidates give no such pair in the full Jacobian.

If the two divisors have disjoint support, the common line cuts $`D_0+D_P`$, so $`2[D_0]=[K_F]+P`$, with $`K_F`$ the canonical class. The hyperflex $`H_0=[16+3i:0:1]`$ satisfies $`4[H_0]=[K_F]`$. One rational solution is $`[2H_0]+3P`$. The elliptic quotient has 400 rational points, so its Frobenius $`\pi`$ has degree 361 and trace $`-38`$. The degree formula gives $`\deg(\pi+[19])=0`$, so $`\pi=[-19]`$. The isogeny from the reduced Jacobian to the three elliptic quotients is defined over the residue field and hence gives the same scalar Frobenius on the Jacobian. Its two-torsion is rational. All solutions of the doubling equation are therefore rational. Of the 5,481 rational divisor pairs with the correct norm difference, three share a line, and the exact class test rejects all three. Together the two cases exclude geometric tangency. [Tangent cases and exact counts](../cycle-42.md#model-and-tangent-test) · [Sutherland, Frobenius and the degree formula](https://math.mit.edu/classes/18.783/2015/LectureNotes8.pdf#page=1)

The first pair consists of distinct ample divisors on the Jacobian. Its smooth intersection is geometrically connected by the Koszul resolution: the negative line bundles of the two divisors and their sum have vanishing cohomology below degree three by ample-line-bundle vanishing and duality. The only global functions on the intersection are constants. The smooth connected curve is thus geometrically integral. One computed point of the curve has no $`Q`$-partner, since its rational target class has no norm in the complete rational divisor index. A rational effective degree-two class has a rational divisor here, by uniqueness. The third translate consequently cuts a finite scheme of length $`\Theta^3=3!=6`$. [The point outside the third translate and the length](../cycle-42.md#length-and-the-fourth-translate) · [Milne, Exercise 6.12](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=114)

The six distinct rational triple points exhaust that length. Their normal determinants are $`212,39,349,308,250,112`$ in the residue-field encoding. This leaves no geometric triple point over a larger field. For each of these six points the exact enumeration of rational effective degree-two divisors contains no norm for its required $`P+Q`$-partner. A geometric partner would be rational by uniqueness, as before. Thus the fourfold intersection in the geometric special fibre is empty. [The six points and the fourth check](specialized-fermat-divisor-equations.md#what-the-finite-calculation-returned)

## 4. The complex conclusion and its scope

The proper incidence scheme of Section 2 has closed image in the spectrum of $`R`$. A complex point would imply that its generic fibre over $`L`$ was nonempty, so the closed image would contain the closed point of the spectrum of $`R`$. Section 3 excludes this. Thus the four specified theta translates over $`\mathbb C`$ have empty intersection. [Stacks Project, proper morphisms and the valuative criterion](https://stacks.math.columbia.edu/tag/0BX5)

For the prescribed Fermat marking, this verifies the simultaneous-translation orbit of $`\{0,P,Q,P+Q\}`$, one of 506 four-subset orbits relevant to Markman’s Assumption 9.2.1(1). Using these particular subgroups in his construction still requires accounting for the other fourfold and triple intersections, disjointness within the two families of curve translates, and the required vanishing. The contribution is an explicit check for one fixed smooth Jacobian, while Markman establishes generic existence by degeneration, so this check establishes no new case of the Hodge conjecture. The [cyclic note](../four-theta-translates-fermat-quartic.md#where-this-calculation-enters-markmans-construction) checks the first family’s disjointness and its vanishing condition. The second family’s disjointness remains open. [Markman, §§9.1–9.3](https://arxiv.org/html/2502.03415v2#S9)

## Appendix. Replaying the finite checks

The [six-point computation](../weil_theta_triple.py) reproduces the listed points and includes a failing comparison for two divisors sharing a normal. The [equation check](../computations/verify_theta_specialization.py) compares the finite calculation to the relative equations and rejects reversing $`Q`$. The [specialization calculation](../weil_theta_specialization.py) checks the polynomial presentation and rejects height 6 at $`x=5`$. The properness and geometric length arguments are mathematical deductions alongside these calculations.

~~~sh
python -B weil_theta_triple.py > theta-replay.txt
python -B computations/verify_theta_specialization.py theta-replay.txt
python -B computations/verify_theta_specialization.py theta-replay.txt --reverse-q
python -B weil_theta_specialization.py --wrong-height
~~~
