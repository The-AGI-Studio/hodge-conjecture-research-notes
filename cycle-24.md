# Cycle 24 · Checking the other characteristic classes along the path

We tested the classes in every degree that Markman's deformation argument asks us to track in the six-dimensional model. In the model, every component allowed by his formula keeps its required type, while a comparison class in degree four loses that type halfway along the same path. This checks the cohomology condition for the modeled classes in a known case of the Hodge conjecture and leaves the identification and deformation of a specific sheaf to geometry.

## Which classes does the local argument require?

**Markman's result.** The hypothesis written in 7.3.9 is that every Chern-character component of the chosen semiregular sheaf extends as a flat class of its original Hodge type. The abelian-family case is treated in §7.4.2. For the sheaf $`\mathcal B`$ in §9.3 the determinant is trivial, so $`ch(\mathcal B)=\kappa(\mathcal B)`$ by the normalization of §7.3. Pullback through the isogeny $`q`$ gives $`q^*\kappa(\mathcal B)=\kappa(\mathcal E)`$ by the calculation following (9.3.3). This is why one can work with the entire normalized characteristic class on the rational cohomology of the Jacobian product. [Markman, §§7.3–7.4](https://arxiv.org/html/2502.03415v2#S7.SS3) · [Markman, §9.3](https://arxiv.org/html/2502.03415v2#S9.SS3)

**Markman's result.** Corollary 1.3.2 and Remark 6.2.4 give invariance of the normalized class under the graded spin action. Dualization multiplies each graded component by its usual alternating sign and preserves the invariant subspaces. Lemma 2.2.7 and (2.4.2) describe those subspaces. In a sixfold there is the polarization-power line in each even degree, together with the two Weil directions in degree six. The invariant space in degree two is the polarization line, but the degree-two component of the normalized class itself is zero by definition. The source has rank $`8d=32`$ for $`d=4`$. [Markman, Corollary 1.3.2 and Theorem 1.4.1](https://arxiv.org/html/2502.03415v2#S1) · [Markman, §§2.2–2.4](https://arxiv.org/html/2502.03415v2#S2) · [Markman, §6.2](https://arxiv.org/html/2502.03415v2#S6.SS2)

## Apply that inventory to the marked model

**Lane calculation.** In the [Cycle 22](cycle-22.md) marking, write $`h`$ for the model polarization and $`W`$ for its rational Weil plane. Transport the indicated invariant *subspaces* to the corresponding $`h`$ and $`W`$ of the model. The following table records the possible components in this model without assigning coefficients to the nonzero powers.

| Degree | Component permitted by the source description | Type along the model path |
| --- | --- | --- |
| 0 | Rank $`32`$ | $`(0,0)`$ |
| 2 | Zero after normalization | $`(1,1)`$ |
| 4 | Multiple of $`h^2`$ | $`(2,2)`$ |
| 6 | Element of $`\mathbb Q h^3\oplus W`$ | $`(3,3)`$ |
| 8 | Multiple of $`h^4`$ | $`(4,4)`$ |
| 10 | Multiple of $`h^5`$ | $`(5,5)`$ |
| 12 | Multiple of $`h^6`$ | $`(6,6)`$ |

The marking fixes $`h`$, of type $`(1,1)`$ at every point, so its powers stay flat and keep their type. Both flat Weil generators stay of type $`(3,3)`$ by Cycle 22. In the reference embedding basis write $`u_j=dx_j+i\,dy_j`$ in the field coordinates and $`v_j=\overline{u_j}`$. The coordinate area is $`\omega_j=(i/2)u_j\wedge v_j`$. Using the weights $`1,1,-1,-3,1,-3`$ on $`\omega_j`$, the exact exterior calculation finds $`1,6,15,20,15,6,1`$ monomials in the seven powers, all of the indicated types. The middle power uses paired factors, while the two Weil wedges use exclusively the plus or minus embedding, so the three directions are independent. In the convention with $`u_j\wedge v_j`$ in place of $`\omega_j`$, the top coefficient is $`6!\cdot(-9)=-6480`$.

## A class that fails on the same path

**Failed variant.** Replace the degree-four component by the coordinate product $`\delta=\omega_1\wedge\omega_5`$, which starts with type $`(2,2)`$. In the ordered product of the three boosts, the last two leave coordinates one and five unchanged. Pulling back $`\delta`$ to the reference fibre for the type test therefore uses only the first boost. At $`t=1/2`$ its parameters are $`c=13/11`$ and $`s=4\sqrt{3}/11`$. In that pullback, the off-type part is

```math
\frac{52\sqrt{3}}{121}\left(\frac{i}{2}\right)^2
(u_1\wedge v_3+u_3\wedge v_1)\wedge u_5\wedge v_5.
```

The two terms have types $`(3,1)`$ and $`(1,3)`$. The Weil classes still have type $`(3,3)`$ at this same point. This comparison tests why a middle-degree check by itself cannot certify an arbitrary total class.

**Geometric dependency.** The elliptic-product starting period in Cycle 22 has no established identification with Markman's Jacobian product and its quotient. The calculation transports the indicated cohomological subspaces and checks their types. Applying the local sheaf result to a chosen object would require a marked abelian family through the corresponding source period, the appropriate semiregular sheaf there, and the necessary identifications along the family. The computation supplies no cycle specializing along the interval.

Run [the exact calculation](weil_characteristic_path.py) with `python -B weil_characteristic_path.py`. The variant `python -B weil_characteristic_path.py --use-coordinate-product` exits with types $`(1,3),(2,2),(3,1)`$ in degree four.
