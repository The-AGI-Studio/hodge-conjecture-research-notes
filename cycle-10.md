# Cycle 10 · Testing whether the fourfold splits

We tested whether a model that mixes all four coordinates still has a smaller abelian piece. The exact calculation found only two independent endomorphisms in the new model, while the earlier product had twelve and an explicit projection onto a smaller piece. The new model is simple by the usual polarization criterion, and this calculation leaves the general Hodge conjecture open.

## Choose an explicit period

Keep the integral lattice and Weil action from [cycle 4](cycle-04.md) and the Hermitian form $`H=\mathrm{diag}(1,1,-1,-3)`$. Use coordinates $`(z_1,z_2,\bar z_3,\bar z_4)`$, so the quadratic field acts by ordinary scalar multiplication and the original complex structure is $`iD`$ for $`D=\mathrm{diag}(1,1,-1,-1)`$. For a positive coordinate and a negative one of weight $`w`$, use the real boost

```math
\begin{pmatrix}c&ws\\s&c\end{pmatrix},
\qquad c^2-ws^2=1.
```

Apply the three rows of the table in order, multiplying each new boost on the left. Each preserves the corresponding Hermitian block and has determinant one.

| Pair | Negative weight | $`c`$ | $`s`$ |
| --- | --- | --- | --- |
| 1 and 3 | 1 | 2 | $`\sqrt 3`$ |
| 2 and 3 | 1 | 3 | $`2\sqrt 2`$ |
| 2 and 4 | 3 | 4 | $`\sqrt 5`$ |

If $`G`$ is the resulting product, the new complex structure is $`J=iS`$ with $`S=GDG^{-1}`$. The integral alternating form is unchanged. Its compatibility and positivity follow by transporting along $`G`$, which preserves it. The resulting complex torus is polarized and hence algebraic. The action of the imaginary quadratic field and the signed determinant $`3`$ are unchanged. [Van Geemen, §§3 and 5](https://sites.unimi.it/vangeemen/cime.pdf) · [Milne, §2](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=20)

## Compute the rational endomorphisms

A rational endomorphism is a rational real-period matrix commuting with $`J`$. Clearing its denominators gives a holomorphic lattice endomorphism, which is algebraic by the equivalence for polarizable tori. Expand $`S`$ in the eight monomials in $`\sqrt 3,\sqrt 2,\sqrt 5`$ of exponents zero or one. Those monomials are linearly independent over $`\mathbb Q`$. Indeed $`\mathbb Q(\sqrt 2,\sqrt 3)`$ has quadratic subfields obtained from $`2`$, $`3`$, and $`6`$, so adjoining $`\sqrt 5`$ doubles its degree. Commutation over the reals is then equivalent to rational commutation with each of the eight coefficient matrices separately. Each scalar entry of a coefficient matrix of $`S`$ becomes its multiple of the planar quarter-turn $`R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}`$ in real coordinates. [Milne, Theorem 2.9](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=20)

The constant coefficient is diagonal in complex coordinates, with entries $`7,1055,-71,-991`$. The corresponding real matrix squared has four distinct scalar blocks. Thus any commuting rational matrix has zero off-diagonal two by two blocks and each diagonal block is a rational combination of the identity and $`R`$. The entries in positions $`(1,3)`$, $`(2,3)`$, and $`(2,4)`$ in the respective $`\sqrt 3`$, $`\sqrt 2`$, and $`\sqrt 5`$ coefficient matrices are $`-12,-192,-792`$. They force the diagonal blocks to be equal along a connected set of pairs. Conversely the identity and the common quarter-turn commute with every coefficient matrix.

The script assembles the commutator equations on all **64** real-period matrix entries and runs exact rational elimination. The mixed model has rank **62** and nullity **2**, with basis the identity and the common quarter-turn. Its rational endomorphism algebra is $`\mathbb Q(i)`$. For the [cycle 8](cycle-08.md) product, the same calculation gives rank **52** and nullity **12**, and the projector to the mixed surface commutes with both coefficient matrices.

## Interpret the result and rerun

A proper nonzero abelian subvariety would give a proper rational complex subspace. The polarization restricts nondegenerately there and its orthogonal complement is again rational and stable under the complex structure. Projection along that complement gives a nontrivial rational idempotent. The computed field $`\mathbb Q(i)`$ has no such idempotent, so this model is simple. The computation concerns this specific example and does not construct a representative of either Weil class. The general fourfold Weil-class case is covered by Markman’s result. [Milne, §2](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=21) · [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)

Run `python -B weil_endomorphisms.py`. The deliberately wrong comparison `python -B weil_endomorphisms.py --use-product` requires rank **62** of the decomposable control and exits unsuccessfully with its actual rank **52**.
