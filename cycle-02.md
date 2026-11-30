# Cycle 2 · How the sixfold transfers its Weil classes

30 November 2026. Reading notes and an exact computation. Schoen’s 1998 paper supplies the intersection-and-pushforward method and proves its application in the field Q(√−3). Markman uses the method for arbitrary imaginary quadratic fields in Corollary 1.6.1 and ICM §11.5. The calculation below checks the transfer rank in an explicit basis.

## From a fourfold to a split sixfold

1. **Markman, Corollary 1.6.1 and ICM §11.5.** Start with a polarized abelian fourfold $`A`$ of Weil type for an imaginary quadratic field $`K`$. Its polarization specifies a Hermitian determinant class $`\delta_A`$ in $`\mathbb Q^\times/N_{K/\mathbb Q}(K^\times)`$. Markman invokes a degeneration to a product $`A\times B`$, where $`B`$ is an abelian surface of Weil type for the same field. The ICM account makes the construction explicit. Give the product the diagonal field action and the sum of the two pulled-back polarizations. [Markman, §1.6](https://arxiv.org/html/2502.03415v2#S1.SS6) · [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)
2. **Standard fact, van Geemen §5.** The determinant classes multiply on a product because the Hermitian form is a direct sum. The surface determinant can be chosen in the required negative coset. [Van Geemen, §5.2–5.4](https://sites.unimi.it/vangeemen/cime.pdf)
3. **Lane inference, choice of auxiliary determinant.** Choose $`\delta_B=[-1]\delta_A^{-1}`$. Then $`\delta_{A\times B}=[-1]`$, the split class in dimension six in Markman's signed convention. The fourfold determinant remains arbitrary. [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)
4. **Markman, Theorem 1.5.1.** The Weil classes on that polarized split sixfold are algebraic, including at the product. This is the input from Markman's deformation and secant-sheaf argument. His theorem supplies existence of cycle representatives. This reading does not construct the specializing sheaf or follow an individual cycle through an explicit family. [Markman, Theorem 1.5.1 and §1.6](https://arxiv.org/html/2502.03415v2#S1.SS6)

## From the product to both fourfold directions

5. **Standard fact, same-embedding exterior powers.** For an embedding $`\sigma`$ of $`K`$ and its conjugate $`\bar\sigma`$, write $`L_{A,\sigma}`$ for the top exterior line of the $`\sigma`$-part of $`H^1(A)`$, and likewise for $`B`$. Exterior powers of the direct sum split the two sixfold Weil lines as

```math
L_{A\times B,\sigma}=L_{A,\sigma}\otimes L_{B,\sigma},
\qquad
L_{A\times B,\bar\sigma}=L_{A,\bar\sigma}\otimes L_{B,\bar\sigma}.
```

   The direct-sum identity uses the top exterior powers of rank four and rank two. The rational Weil plane is the descent of the two conjugate lines. [Schoen, Proposition 10 and pp. 333–334](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf) · [Voisin, Lemmas 2.1–2.2 and Corollary 2.3](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/Exp1248-Voisin.pdf)

6. **Standard fact, Lefschetz $`(1,1)`$ on the surface.** The surface Weil plane lies in rational cohomology of type $`(1,1)`$. Its rational classes are divisor classes. The cup pairing on this plane is nondegenerate because the two embedding lines pair to top degree, with the wedge of their four independent one-forms nonzero. [Deligne, §2(iii)](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) · [Voisin, Lemma 2.9](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/Exp1248-Voisin.pdf)
7. **Schoen, Proposition 10, as used by Markman.** Given a rational Weil divisor class $`d`$ on $`B`$, pull back a divisor representing $`d`$ along $`p_B`$, intersect it with a cycle representing the sixfold Weil class $`\gamma`$, and take the proper pushforward along $`p_A`$. In cohomology,

```math
T_d(\gamma)=(p_A)_*(\gamma\smile p_B^*d).
```

   Intersection raises codimension from three to four on the sixfold. Proper pushforward lowers codimension by two and lands in codimension two on $`A`$. For $`d`$ of nonzero pairing, this operation recovers both Weil directions on $`A`$. [Schoen, Proposition 10](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf) · [Voisin, Lemma 2.9](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/Exp1248-Voisin.pdf)

8. **Lane inference, the rank of one fixed divisor.** In each embedding the map scales the fourfold line by the pairing of the surface line with $`d`$. For nonzero rational $`d`$ in the surface Weil plane, the pairings are conjugate, and nondegeneracy means at least one is nonzero. Both are therefore nonzero. To see the rank numerically, write the chosen complex lines as $`u+iv`$ and $`r+is`$, with $`u,v`$ and $`r,s`$ rational in these descended bases for the example over $`\mathbb Q(i)`$. If $`p=\int_B r\smile d`$ and $`q=\int_B s\smile d`$, expansion gives the matrix with rows $`(p,q)`$ and $`(-q,p)`$ on the real and imaginary parts of the product. Its determinant is $`p^2+q^2`$.

## Exact computation and failed control

Take $`B=E^2`$, with $`E`$ the period-square elliptic curve from cycle 1. Use the opposite quadratic actions on its two factors and the cross terms $`r`$ and $`s`$ from the two origin pullbacks in that cycle. Exact exterior products give the pairing matrix $`\mathrm{diag}(-2,-2)`$ in $`(r,s)`$. Choosing the graph-divisor difference $`d=r`$ gives determinant $`4`$ and rank $`2`$. Choosing instead the product polarization gives pairing $`(0,0)`$ and rank $`0`$. Thus the failed attempt is the apparently natural use of an ample class on the auxiliary surface. The operation needs a divisor with a nonzero Weil pairing.

Run `python -B weil_transfer.py` from the notes directory. The calculation checks both basis directions, the other graph-divisor difference, and the failed polarization control. The script checks finite arithmetic. The geometric existence in the transfer remains attributed to Markman and Schoen.

[Sources and version checks](sources.md)
