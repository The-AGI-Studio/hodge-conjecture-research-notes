# Cycle 4 · Which graph-divisor classes survive deformation?

30 November 2026. Exact computation on the determinant-3 polarized fourfold from [cycle 3](cycle-03.md).

## Vary the Hodge structure with the polarization fixed

Keep the lattice, the $`K=\mathbb Q(i)`$ action and the signed Hermitian form $`H=\mathrm{diag}(1,1,-1,-3)`$. Write the $`K`$-linear real coordinates as $`(z_1,z_2,\bar z_3,\bar z_4)`$, where the bars account for the opposite actions on factors three and four. Let $`G`$ act on coordinates one and four by the displayed block and fix coordinates two and three.

```math
G_{14}=
\begin{pmatrix}c&3s\\s&c\end{pmatrix},
\qquad
c=\frac{1+3t^2}{1-3t^2},\qquad s=\frac{2t}{1-3t^2}.
```

For real $`t`$ near zero, $`c^2-3s^2=1`$, so $`G`$ preserves $`H`$ and commutes with $`K`$. Conjugate the original complex structure $`J_0`$ by $`G`$ to obtain $`J_t=GJ_0G^{-1}`$. The polarization still satisfies the Riemann relations, since $`G`$ preserves its alternating form and transports the original positive complex structure. This is a variation with fixed Weil data as in [van Geemen, §§5.3–5.7](https://sites.unimi.it/vangeemen/cime.pdf).

## Test the four fixed classes

The classes $`T_{13},S_{13},T_{24},S_{24}`$ refer to the graph-divisor differences on the original elliptic product. Hold them fixed as rational cohomology classes in the lattice basis. To test their type at $`t`$, pull each class back along $`G`$ and test its type at $`J_0`$. A real two-form has type $`(1,1)`$ when simultaneous application of $`J_0`$ in both slots fixes it.

For the first pair, the complex combination has the following pullback.

```math
G^*(T_{13}+iS_{13})
=c\,\eta_1\wedge\overline{\eta_3}
  +3s\,\overline{\eta_4}\wedge\overline{\eta_3}.
```

The second term has type $`(0,2)`$. The pullback of $`T_{24}+iS_{24}`$ has an extra term $`s\,\eta_2\wedge\eta_1`$ of type $`(2,0)`$. Both real and imaginary parts of each extra term are nonzero at the nonzero sample parameters. For the numerical control, the script uses integer substitutions for $`nG`$ and computes the residual $`J_0^*(nG)^*\alpha-(nG)^*\alpha`$ for each class $`\alpha`$.

| Parameter | Block parameters | Fixed classes of type (1,1) | Nonzero residual magnitudes, in the order tested |
| --- | --- | --- | --- |
| $`0`$ | Identity | 4 of 4 | 0, 0, 0, 0 |
| $`1/4`$ | $`(c,s)=(19,8)/13`$ | 0 of 4 | 624, 624, 208, 208 |
| $`1/5`$ | $`(c,s)=(14,5)/11`$ | 0 of 4 | 330, 330, 110, 110 |

Each nonzero residual has two terms and the four supports are disjoint. The test therefore rejects every nonzero rational combination of the four fixed classes from the divisor subspace at either nonzero sample. Both rational Weil directions in degree four survive. On the chosen embedding line the top wedge is multiplied by the determinant of $`G`$, which is one.

**Where the original construction first fails.** The first fixed factor $`T_{13}`$ in $`-T_{13}\wedge T_{24}+S_{13}\wedge S_{24}`$ has lost type $`(1,1)`$. That class cannot be used as a divisor class on the deformed fibre. The combination in degree four still has type $`(2,2)`$. The replacement problem is to find an algebraic codimension-two representative of that surviving combination.

Run `python -B weil_deformation.py`. The original fibre is the clean control. Both nonzero samples are rational points of this variation, so the new tori are isogenous to the original product. The calculation gives no test yet of a fibre outside that isogeny class.
