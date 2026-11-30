# Cycle 8 · Recovering the classes from two surface factors

We tested whether two surface factors of the deformed fourfold could recover the classes without going through a larger space. The calculation recovered both directions from products of divisors, while the two surface polarizations missed both. This is a computation in one decomposable model, and it leaves the general Hodge conjecture open.

## Why these factors are available

1. **Lane inference from the explicit lattice.** The [cycle 6](cycle-06.md) complex structure mixes only factors one and four. The lattice and complex structure therefore split as the product of the mixed two-dimensional torus $`S_{14}`$ and the original elliptic pair $`S_{23}`$. The restriction of the polarization to each factor is integral and positive. Both are abelian surfaces, and the torus product is an algebraic product by the correspondence for polarizable tori. [Milne, Theorems 2.8–2.9](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=20)
2. **Standard fact.** On a surface of Weil type the two field embeddings each occur once in the holomorphic one-forms. The top exterior line of each embedding has type $`(1,1)`$. The rational classes they span are divisor classes by the Lefschetz $`(1,1)`$ theorem. [Van Geemen, §5](https://sites.unimi.it/vangeemen/cime.pdf) · [Deligne, §2(iii)](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf)
3. **Lane calculation.** The embedding generators on the two surfaces are $`(a_1+ib_1)\wedge(a_4-ib_4)=A+iB`$ and $`(a_2+ib_2)\wedge(a_3-ib_3)=C+iD`$. The real and imaginary parts are rational lattice forms. The boost acts on the first generator by determinant one and fixes the second. The script pulls back all four real forms at the irrational fibre by expanding the rational and square-root terms separately. The square-root coefficients cancel, and each original form is recovered after division by $`25`$.

## Compute the products and compare

4. **Standard fact.** Pullback along the two projections and intersection of divisors represent the cup product of their classes. This applies also to differences or rational combinations of divisors. [Van Geemen, §2.4](https://sites.unimi.it/vangeemen/cime.pdf)
5. **Lane calculation.** Reordering the blocks $`(1,4),(2,3)`$ into $`(1,2,3,4)`$ takes two transpositions. Multiplying the embedding generators therefore recovers both fourfold Weil directions with the following signs, with each two-form implicitly pulled back from its own surface.

```math
u=A\wedge C-B\wedge D,
\qquad v=A\wedge D+B\wedge C.
```

6. **Lane calculation and failed control.** Both products match the direct expansion coefficient by coefficient. Each has eight signed unit coefficients and the two supports are disjoint. The single product of the two surface polarizations has disjoint support from both. Substituting the first surface polarization for $`A`$ also breaks the two-direction calculation.
7. **Markman’s result.** Markman supplies algebraic representatives on the split sixfold used in cycle 6. [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)
8. **Lane comparison.** The sixfold calculation with the auxiliary graph divisor sends the basis to $`(-2u,-2v)`$. After division by $`-2`$ these are exactly the direct surface-product outputs. The direct construction uses Lefschetz on the two factors and does not require the sixfold input. It relies on the visible product decomposition of this example.

Run `python -B weil_surface_products.py`. The planted substitution `python -B weil_surface_products.py --use-polarization` exits with failure at the direct-product comparison.
