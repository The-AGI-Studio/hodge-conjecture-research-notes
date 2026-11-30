# Cycle 14 · The sixfold transfer on the simple fourfold

We tested whether a larger space could supply the two classes that products of divisors missed in our simple fourfold model. The transfer recovered both directions with a difference of graph divisors and lost both when we used the auxiliary surface's polarization. The calculation checks how the classes are transferred in this model, and the existence of the starting algebraic cycles comes from Markman's work on a known case of the Hodge conjecture.

## Separate the geometry from the computation

1. **Lane computation.** Take the [cycle 10](cycle-10.md) simple model and the [cycle 12](cycle-12.md) divisor-product line. Write the polarization class as $`h`$ and the rational Weil basis as $`u,v`$. The three Hermitian boosts from cycle 10 have determinants $`2^2-3`$, $`3^2-8`$ and $`4^2-15`$, all equal to one. Their top exterior actions therefore fix the two conjugate Weil lines with their chosen generators, and the rational coordinates used here still give $`u,v`$. The two vectors and $`h^2`$ are linearly independent.
2. **Standard fact and lane substitution.** The determinant classes multiply when the two Hermitian forms form a direct sum. Here the fourfold has signed determinant $`3`$ and the auxiliary elliptic-pair surface $`B`$ from cycle 3 has signed determinant $`-3`$. The sixfold $`Z=A\times B`$ has determinant $`-9`$, in the class of $`-1`$ since $`9=N_{\mathbb Q(i)/\mathbb Q}(3)`$. Thus $`Z`$ is a split sixfold for the same quadratic field. [Van Geemen, §5](https://sites.unimi.it/vangeemen/cime.pdf) · [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)
3. **Markman's result, the source of the input cycles.** The proof of Theorem 1.5.1 in §9.3 starts with a secant construction on a product of a genus-three Jacobian and its dual. It descends a normalized reflexive sheaf to a twisted sheaf on an isogenous quotient. Semiregularity gives algebraicity of its degree-six characteristic class on a nonempty open subset of the family. Theorem 1.4.1(4) and the quadratic-field action by correspondences then supply all Weil directions, and the algebraicity-locus argument extends the result through the component. Markman's ICM §11.5 explains how this gives algebraicity on the split sixfold used here. Applied to $`Z`$, Theorem 1.5.1 supplies rational codimension-three cycle representatives of the two input vectors below. The calculation starts with their cohomology classes. [Markman, Theorems 1.4.1, 1.5.1 and §9.3](https://arxiv.org/html/2502.03415v2#S9.SS3) · [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)
4. **Standard fact and Markman's application of Schoen.** On $`B`$ the two rational Weil classes $`r,s`$ have type $`(1,1)`$ and are represented by differences of graph divisors. For a divisor $`D`$ on $`B`$ and an input cycle $`G`$ on $`Z`$, take the intersection of $`G`$ with the pullback of $`D`$ and then push forward to $`A`$. Intersection raises the codimension from three to four and the projection lowers it to two. The induced cohomological map is integration over $`B`$ after taking the cup product. [Deligne, §2(iii)](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) · [Stacks, §42.25](https://stacks.math.columbia.edu/tag/02SN) · [Markman, Corollary 1.6.1](https://arxiv.org/html/2502.03415v2#S1.SS6)

## Exact computation

By the exterior product of the two embedding volumes the rational input vectors are

```math
\gamma_1=u\wedge r-v\wedge s,\qquad \gamma_2=u\wedge s+v\wedge r.
```

The script independently builds them in the full sixfold exterior basis, then integrates the product with the chosen divisor. All rows below are lane computations. The columns are the two outputs expressed in the target basis. The last column concerns the span of those outputs together with the polarization square.

| Divisor on the auxiliary surface | First output | Second output | Transfer rank | Determinant | Dimension with the polarization square |
| --- | --- | --- | --- | --- | --- |
| First graph difference | $`-2u`$ | $`-2v`$ | 2 | 4 | 3 |
| Second graph difference | $`2v`$ | $`-2u`$ | 2 | 4 | 3 |
| Sum of graph differences | $`-2u+2v`$ | $`-2u-2v`$ | 2 | 8 | 3 |
| Weighted surface polarization | $`0`$ | $`0`$ | 0 | 0 | 1 |

The first graph difference thus reaches both directions outside the divisor-product line. Wedging either output with $`h`$ gives zero, another check of where the transfer lands.

## Rerun and failed control

Run [the exact Python calculation](weil_simple_transfer.py) with `python -B weil_simple_transfer.py`. The variant `python -B weil_simple_transfer.py --use-ample-divisor` uses the weighted surface polarization in the rank-two assertion. It exits with rank 0 and determinant 0 for that input. The positive calculation uses Markman's existence result and leaves the actual cycle representatives on this particular product unspecified.
