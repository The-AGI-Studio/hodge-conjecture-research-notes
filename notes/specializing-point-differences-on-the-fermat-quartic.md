# A specialization test for disjoint Abel–Jacobi translates

We checked which specialization argument could transfer the four finite point-difference tests to the five curves in the second complex Fermat family. The arithmetic replay matches all four shifts at the original place above 19 and finds every diagonal pair in the zero-shift control. The complex conclusion awaits independent review of the comparison below.

## 1. Match the family and the place

Let $`C`$ denote the Fermat plane quartic and let $`R`$ be the discrete valuation ring of the marked field $`L`$ at the original place. The chosen complex embedding of $`L`$ comes from the root and sign in the [marked field presentation](../cycle-45.md#the-marked-place). At this place, $`\eta`$ reduces to $`16+3i`$ and the elliptic point $`a`$ reduces to $`(5,5)`$. The Jacobian criterion gives determinant 17 modulo 19. The relative Fermat quartic over $`R`$ is smooth and proper and has a section. Its relative degree-zero Picard scheme $`J`$ is an abelian scheme. [The relative family and its quotient maps](../cycle-45.md#the-relative-divisor-comparison) · [Conrad, Theorem 4.4](https://math.stanford.edu/~conrad/248BPage/handouts/pic.pdf#page=4)

The section $`Q`$ of $`J`$ is $`[3]\Psi(b,2b,3b)`$, where $`b=ia`$ and $`\Psi`$ is the sum of the three pullbacks. The quotient formulas extend over $`R`$. Pullback of degree-zero classes, the sum and multiplication by three therefore commute with reduction. In the residual group the four multiples of $`b`$ are, in order, $`(14,95)`$, $`(13,342)`$, $`(13,19)`$ and $`(14,266)`$. The reproducible check derives the norm coordinates of each labelled $`kQ`$ and matches them with the inputs to the full class comparisons. Switching to the opposite-height place gives a valid elliptic point but fails the check of the ordered specialization. The four shifts as an unordered set are invariant under this sign switch.

## 2. The proper incidence to be reviewed

For $`k=1,2,3,4`$, put

```math
Z_k=\{(q,r)\in C\times_R C : [q-r]=kQ\}.
```

The displayed set denotes the inverse image of the section $`kQ`$ under the relative difference morphism to $`J`$. The morphism is defined by the difference of the two point divisors, or by subtracting the classes of the points relative to the same section of $`C`$. The equations commute with base change. Since $`J`$ is separated, its section is closed, so $`Z_k`$ is closed in a proper product and is proper over $`R`$. If a geometric generic fibre has a point, its image lies over the generic point. The proper image is closed and therefore also contains the closed point of the valuation ring. This is the implication that would transfer geometric emptiness from the special fibre to the complex fibre, using the chosen embedding of $`L`$. [Stacks Project, proper morphisms](https://stacks.math.columbia.edu/tag/01W0)

To check geometric emptiness on the special fibre, a nonzero difference has at most one ordered representation on the smooth plane quartic. If $`[q-r]=[q'-r']`$, the degree-two effective divisors $`q+r'`$ and $`q'+r`$ are linearly equivalent. If they differ, they give a degree-two pencil, impossible on this nonhyperelliptic curve. If they are equal, nonzero difference forces $`q=q'`$ and $`r=r'`$. Because the specified $`kQ`$ is rational over the residue field, Frobenius fixes any unique representing pair. It is therefore enough to test pairs of rational points. The [finite search](point-difference-test-for-the-second-fermat-family.md) enumerates all 476 points in that field, applies three necessary norm comparisons and checks each survivor in the reduced Jacobian. Its candidate counts are 1, 0, 0 and 1, with zero exact matches. At zero shift the same comparison recovers all 476 diagonal pairs. This control checks that the calculation can recognize a nonempty fibre.

## 3. Where disjointness enters

For a base point $`p`$, the second family consists of translates of $`\Sigma_p=\{K_C-[p+r]:r\in C\}`$ by the five elements of $`\langle Q\rangle`$. A meeting of two different translates at shifts $`s,t`$ would give $`[q-r]=s-t`$ after cancellation. As $`s-t`$ runs over the four nonzero multiples, pairwise disjointness is equivalent to emptiness of those four incidences in the complex fibre. The reviewer is asked to check the specialization of the same sections, the descent from geometric pairs to rational pairs, the full residual class test, and the cancellation in this equivalence. The complex conclusion is held, and the separate requirements on triple and fourfold theta intersections and vanishing remain as listed in the [hypotheses note](markmans-hypotheses-on-the-fermat-jacobian.md). [Markman, the two curve families in §§9.1–9.2](https://arxiv.org/html/2502.03415v2#S9.SS2)

## Reproduce the arithmetic comparison

Run the [Python calculation](../computations/check_second_family_specialization.py) from the repository root. The second command selects the other height and rejects the claim that it is the original labelled specialization.

~~~sh
python -B computations/check_second_family_specialization.py
python -B computations/check_second_family_specialization.py --swap-place
~~~
