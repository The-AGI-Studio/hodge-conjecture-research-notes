# The point-difference test for the second Fermat family

We asked whether the short symmetry argument for the first family also separates the five curves in the second family. The symmetry test fails for that family, and an exact finite-field search found no point difference for any of the four nonzero shifts. The comparison that could carry this check to the complex Jacobian awaits independent review.

## 1. Where the first argument stops

For the second family in [Markman’s §9.1](https://arxiv.org/html/2502.03415v2#S9.SS1), the five curves are the translates by $`\langle Q\rangle`$ of $`\Sigma_p=\{K_F-[p+r]:r\in F\}`$. Two such curves meet precisely when some nonzero multiple $`kQ`$ is a difference $`[q-r]`$ of points of $`F`$. Changing the order of the two points changes the sign and leaves the test unchanged.

On a nonhyperelliptic curve a nonzero point difference has at most one ordered representation. Indeed, $`[q-r]=[q'-r']`$ implies $`q+r'\sim q'+r`$. A moving effective divisor of degree two would make the curve hyperelliptic, so the two divisors are equal. Since the difference is nonzero, this equality forces $`q=q'`$ and $`r=r'`$.

The [first-family argument](../four-theta-translates-fermat-quartic.md#where-this-calculation-enters-markmans-construction) uses this uniqueness with the cyclic permutation of the plane coordinates. It fixes $`P`$, so any pair representing a nonzero multiple of $`P`$ would consist of two fixed points. In the ordered elliptic quotient frame, $`Q`$ has coordinates $`(b,2b,3b)`$. Rotation permutes these to $`(2b,3b,b)`$ or $`(3b,b,2b)`$, depending on the direction. Neither triple is proportional to the original modulo five.

We also tested every curve automorphism in the [monomial list for the Fermat quartic](symmetries-of-the-marked-fermat-theta-translates.md#2-the-stabilizer-in-the-specified-marking). In the quotient frame their phase product equals the sign of their permutation. Of the 96 actions, three fix $`P`$. Only the identity fixes $`Q`$, and the only other action preserving its line exchanges the last two factors, has phases $`(-1,1,1)`$, and sends $`Q`$ to $`-Q`$. If $`[q-r]=kQ`$, that automorphism would swap the two points by uniqueness. This gives no reduction to the two fixed points used for $`P`$. The extra inversion of the polarized Jacobian sends $`[q-r]`$ to $`[r-q]`$, so composing with it does not impose pointwise fixation either.

## 2. An exact comparison at the original place

At the [original place](../cycle-45.md#the-marked-place), with elliptic point $`(5,5)`$, every nonzero $`kQ`$ is rational. By uniqueness, any ordered pair representing it over the algebraic closure would be fixed by Frobenius and hence rational. The enumeration uses the 476 rational points of the smooth plane quartic. After comparing the three elliptic norms, it tests each survivor by the [full divisor-class comparison](../cycle-38.md#use-an-exact-comparison).

| Shift | Ordered pairs with the required norms | Exact class matches |
| --- | ---: | ---: |
| $`Q`$ | 1 | 0 |
| $`2Q`$ | 0 | 0 |
| $`3Q`$ | 0 | 0 |
| $`4Q`$ | 1 | 0 |

The same search and class test recover one exact match among four norm candidates for the known difference of the rational points $`(0,60,1)`$ and $`(0,73,1)`$, in the earlier field encoding. The deliberately false assertion that this control has no match is rejected. The control uses the same norm filter and divisor-class comparison on degree-two divisors. The four shifts use degree-seven divisors formed from the six pullback points.

## 3. The comparison awaiting review

The candidate comparison uses the smooth proper quartic over the marked valuation ring and its relative Jacobian. For each $`k`$, impose $`[q-r]=kQ`$ on the product of two copies of the quartic. This is a closed condition, since the difference map goes to the separated relative Jacobian and $`kQ`$ is a section. The resulting incidence is proper over the ring. To use the computation over the complex numbers, the reviewer must check the matching specialization of these four sections and the exhaustion of the geometric special fibre. The second family’s complex disjointness remains open in these notes. [Stacks Project, valuative criterion](https://stacks.math.columbia.edu/tag/0BX5)

## Reproduce the calculation

Run the [point-difference calculation](../computations/check_second_family_point_differences.py) from the repository root. The second command rejects the false assertion about the known difference through the same class comparison.

~~~sh
python -B computations/check_second_family_point_differences.py
python -B computations/check_second_family_point_differences.py --claim-control-empty
~~~
