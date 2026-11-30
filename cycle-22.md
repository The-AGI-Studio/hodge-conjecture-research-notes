# Cycle 22 · Following both Weil classes through a deformation

We tested whether two special cohomology classes keep their defining type as we deform a six-dimensional model from an elliptic product. They kept their type throughout the chosen path, while a different deformation that kept the polarization made both lose that type. This tracks the classes in a known case of the Hodge conjecture and leaves the transport of an actual algebraic cycle to a separate geometric argument.

## Fix the marking and the path

**Standard fact.** Fix the lattice, the action of $`K=\mathbb Q(i)`$ and the alternating polarization. A compatible positive complex structure on the marked real vector space gives a polarized abelian variety. The Weil plane in degree six complexifies to the two top exterior lines of the eigenspaces of $`K`$ in degree one. [Van Geemen, §§3 and 5](https://sites.unimi.it/vangeemen/cime.pdf)

**Lane calculation.** Use the coordinates of the [cycle 14 sixfold](cycle-14.md) and keep its auxiliary surface fixed. The Hermitian form in the marked coordinates is $`H=\mathrm{diag}(1,1,-1,-3,1,-3)`$. At the product endpoint the complex structure is $`J_0=i\,\mathrm{diag}(1,1,-1,-1,1,-1)`$. For the real parameter $`0\le t\le1`$, let each boost act on its designated positive and negative pair. Write the negative weight as $`w`$, choose $`p>0`$, and put $`q=wp^2`$. The block is

```math
U(t)=\frac{1}{1-qt^2}
\begin{pmatrix}
1+qt^2 & 2wpt\\
2pt & 1+qt^2
\end{pmatrix}.
```

Use the pairs $`(1,3),(2,3),(2,4)`$ in order, multiplying each new block on the left. Their weights are $`1,1,3`$ and their values of $`q`$ are $`1/3,1/2,3/5`$. The common determinant identity for each block is

```math
(1+qt^2)^2-4qt^2=(1-qt^2)^2.
```

Each block has determinant one and preserves its Hermitian block. The three normalized denominators stay at or above $`2/5`$. At $`t=1/2`$ they are $`11/12,7/8,17/20`$. At $`t=1`$ the diagonal entries are $`2,3,4`$ and the squares of the lower off-diagonal entries are $`3,8,5`$. Their positive signs identify the endpoint with the boosts in [cycle 10](cycle-10.md), together with the fixed auxiliary surface. If $`G(t)`$ is their product, take $`J_t=G(t)J_0G(t)^{-1}`$. It preserves the original Riemann form and its positivity because $`G(t)`$ preserves that form. The first fibre is the marked elliptic product, and the last is the sixfold over the simple fourfold from cycle 14. The first fibre is chosen for this test. We have no identification with Markman's Jacobian and dual.

## Check the whole path and a polarized control

**Lane calculation.** The product $`G(t)`$ is linear over the real extension of $`K`$ and has complex determinant one. On each embedding it therefore fixes the top wedge under pullback, with determinant one on the conjugate embedding as well. At $`t=0`$ both wedges have three holomorphic factors and three antiholomorphic factors. Pullback by $`G(t)`$ identifies the types for $`J_t`$ with those for $`J_0`$ and fixes the wedges. Thus the two rational Weil directions stay flat in the fixed marking and stay of type $`(3,3)`$ throughout the interval.

**Failed variant.** At the product endpoint squeeze the first real pair by $`S=\mathrm{diag}(2,1/2)`$ and leave the other coordinates fixed. This preserves the alternating form and so gives a polarized complex structure $`SJ_0S^{-1}`$. On the first two degree-one forms $`a,b`$, pullback sends $`a+ib`$ to

```math
\frac{5}{4}(a+ib)+\frac{3}{4}(a-ib).
```

It mixes the two field embeddings. Pulling back the plus wedge gives an off-type $`(2,4)`$ component with coefficient $`3/4`$, and pulling back the minus wedge gives its $`(4,2)`$ conjugate. Each component is a nonzero wedge, and the two types are distinct. No nonzero vector of the original rational plane keeps pure type $`(3,3)`$ in this variant.

## The geometric step

**Markman's result.** Lemma 9.3.11 verifies semiregularity of the sheaf used in his construction. Section 7.4.2 gives local deformation of the sheaf in the abelian setting under the hypotheses of 7.3.9, which concern the horizontal Hodge type of every Chern-character component of the chosen sheaf. The proof of Theorem 1.5.1 uses this near the Jacobian construction and extends algebraicity of the Weil classes through the component. [Markman, §7.4.2](https://arxiv.org/html/2502.03415v2#S7.SS4.SSS2) · [Markman, §9.3](https://arxiv.org/html/2502.03415v2#S9.SS3)

**Lane scope.** To carry a specified cycle along this marking one would need a relative cycle on a family realizing the path, with a restriction at the first fibre representing the chosen cycle class and compatible restrictions along the path. To use Markman's sheaf for this, one would first have to connect his actual marked period and sheaf to this family and establish and track the appropriate deformation of the sheaf or its cycle. The two degree-six Hodge types alone give neither a family of cycles nor the full sheaf-deformation hypotheses.

Run [the exact calculation](weil_marked_path.py) with `python -B weil_marked_path.py`. The variant `python -B weil_marked_path.py --use-squeeze` exits with the off-type coefficient $`3/4`$.
