# Cycle 6 · Transfer on a fibre outside the original isogeny class

We tested the sixfold transfer on a model fourfold that cannot be mapped back to the original elliptic product by an isogeny. The calculation still recovered both classes we tracked when it used the graph divisor on the auxiliary surface, and it recovered neither when it used the surface polarization. This identifies what the transfer returns in one known case, while the existence of the input cycles comes from Markman’s work and the general Hodge conjecture remains open.

## Change the complex structure

Use the lattice, imaginary quadratic action and Hermitian form of [cycle 4](cycle-04.md). Take $`t=\sqrt 2/6`$, which gives $`c=7/5`$ and $`s=2\sqrt 2/5`$. The boost still preserves the Hermitian form, since $`c^2-3s^2=1`$, and carries the original positive complex structure and its Hodge decomposition to the new ones. The alternating form remains integral and satisfies the Riemann relations at the new structure. It therefore gives a projective polarized torus. [Van Geemen, §§3.1–3.2 and 5.3–5.7](https://sites.unimi.it/vangeemen/cime.pdf)

In the two affected coordinates $`(z_1,\bar z_4)`$ the original complex structure is $`J_0=\mathrm{diag}(i,-i)`$. Direct conjugation gives

```math
J_t=GJ_0G^{-1}
=\frac{i}{25}\begin{pmatrix}73&-84\sqrt 2\\28\sqrt 2&-73\end{pmatrix}.
```

Thus an entry in the real period basis has absolute value $`84\sqrt 2/25`$ and is irrational. The use of $`\bar z_4`$ simply changes the sign of one real coordinate of that basis. An isogeny to the original product would lift to an invertible real map $`M`$ taking the period lattice into the original lattice, so its matrix in these integral bases would have integer entries. Holomorphicity would give $`J_t=M^{-1}J_0M`$. The right-hand side has only rational entries since $`J_0`$ does in the real period basis. Hence there is no isogeny to the original product. This argument concerns that particular product. The unchanged factors two and three still split off in the displayed lattice and complex structure. [Milne, Abelian Varieties, §2](https://www.jmilne.org/math/CourseNotes/AV.pdf)

## Apply the sixfold transfer

Keep the auxiliary surface from [cycle 3](cycle-03.md). The target determinant is $`3`$, the surface determinant is $`-3`$, and their product is $`-9`$. The last represents $`[-1]`$ since $`9`$ is a norm from $`\mathbb Q(i)`$. Markman’s split sixfold result provides algebraic representatives for both input Weil classes, and he uses Schoen’s intersection-and-pushforward step to pass to the target. This cycle calculates the cohomological operation in the fixed lattice basis. It does not exhibit a defining equation or cycle representative for the sixfold inputs. [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)

The boost has determinant one on each field embedding summand. It preserves each top embedding line and fixes its volume form. The rational fourfold basis $`(u,v)`$ is therefore the same pair of lattice forms as before and still has type $`(2,2)`$. The sixfold likewise retains its rational Weil basis $`\gamma_1=u\wedge r-v\wedge s`$ and $`\gamma_2=u\wedge s+v\wedge r`$, of type $`(3,3)`$, where $`(r,s)`$ are the two graph-divisor differences on the auxiliary surface. Here $`s`$ as a surface class is independent of the scalar boost parameter above.

| Auxiliary divisor | Images of the two sixfold basis vectors | Rank |
| --- | --- | --- |
| First graph-divisor difference $`r`$ | $`-2u`$, $`-2v`$ | 2 |
| Second graph-divisor difference $`s`$ | $`2v`$, $`-2u`$ | 2 |
| Weighted ample polarization | $`0`$, $`0`$ | 0 |

The first row gives determinant $`4`$ in the displayed bases. Both Weil directions can therefore be recovered by rescaling the two outputs by $`-1/2`$. The ample control fails because its pairing with both surface Weil directions is zero. Run the exact calculation with `python -B weil_transfer_irrational.py`. The deliberately broken run `python -B weil_transfer_irrational.py --use-ample-divisor` exits unsuccessfully at the rank-two check. No graph divisor from the original fourfold enters either transfer computation.
