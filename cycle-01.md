# Cycle 1 · 30 November 2026

The general problem is open. This cycle tests a way to check explicit algebraic correspondences on a known split example. The result below is an exact computation with a worked derivation.

## Ranked research directions

| Rank | Idea and reason to try it | Barrier | First step | When to drop this version of the approach |
| --- | --- | --- | --- | --- |
| 1 | Track both rational Weil directions through explicit cycle correspondences. Markman's secant-sheaf construction and the CM work give specific maps against which an exact calculation can be tested. [Markman](https://arxiv.org/html/2502.03415v2) · [CM manuscript](https://raw.githubusercontent.com/openai/math/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/README.md) | A correspondence needs an algebraic source and full rank on the target Weil part. Split examples have extra endomorphisms. Those cycles need a new construction on a general target. | Recover both directions on a split Weil fourfold, with a failed test of the coordinate-divisor span. Completed below. | If the candidate transfer has zero or insufficient rank on the target, or uses a cycle available only on the split fibre, drop that transfer for the general family. |
| 2 | Use the variational problem to ask which cycle families can follow an explicitly computed Hodge class. Algebraic Hodge loci and relative cycle spaces give a way to compare the two loci. [Cattani, Deligne and Kaplan](https://arxiv.org/abs/alg-geom/9402009) · [Charles and Schnell](https://arxiv.org/abs/1101.3647) | A flat class can stay Hodge while the specific cycle chosen on the special fibre loses its geometric construction. A tangent-space calculation gives only a local necessary test. | Write the maps for a single graph divisor on an elliptic product under a deformation of one factor. Compute where the graph class stays Hodge and where the graph itself deforms. | Stop using that cycle family if its deformation locus has smaller dimension than the class's Hodge locus. |
| 3 | Audit the 10 September conditional Kuga–Satake reduction. For a polarized K3 surface whose primitive cohomology has full orthogonal Hodge group, the preprint assumes a nonzero map induced by an algebraic correspondence to the second cohomology of an abelian variety. It then claims recovery of the prescribed Kuga–Satake correspondence. OpenAI’s 7 October withdrawal names a different Kuga–Satake manuscript. Check the assumed map before using the conditional reduction as a source for an algebraic cycle. [10 September conditional preprint](https://github.com/openai/math/blob/main/preprints/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/paper.pdf) · [7 October withdrawal record](https://github.com/openai/math/blob/main/history.md#october-7-2026) | An absolute Hodge tensor still needs an algebraic cycle. A reduction that assumes algebraicity of its own correspondence is circular. | Write the source, target and degree of one correspondence in the conditional reduction and identify the first arrow whose algebraicity is assumed. | Drop the proposed reduction if that arrow requires the original conjecture at comparable generality and gives no smaller case. |

The first direction ranks highest because both the input cycle and the target class can be written in a rational basis. A test can show precisely which part fails to transfer.

## Computation on a split Weil fourfold

Take $`E=\mathbb C/(\mathbb Z+i\mathbb Z)`$ and $`A=E^4`$. Let $`i`$ act as multiplication by $`i`$ on factors one and two and by $`-i`$ on factors three and four. This gives a quadratic action with signature $`(2,2)`$ on holomorphic one-forms. Write $`a_j=dx_j`$, $`b_j=dy_j`$, and $`\eta_j=a_j+i b_j`$ for $`z_j=x_j+i y_j`$. The two fourth exterior powers of the embedding eigenspaces are spanned by $`\omega`$ and its conjugate, with

```math
\omega=\eta_1\wedge\eta_2\wedge\overline{\eta_3}\wedge\overline{\eta_4}.
```

Both have type $`(2,2)`$. The two rational directions are $`\mathrm{Re}(\omega)`$ and $`\mathrm{Im}(\omega)`$, with real and imaginary parts taken coefficient by coefficient in the rational exterior basis. This is the Weil subspace in the embedding description of [Markman, §1.1](https://arxiv.org/html/2502.03415v2#S1.SS1).

For the pairs $`(j,k)=(1,3),(2,4)`$, set $`P_j=[z_j=0]`$, $`D^+_{jk}=[z_j+z_k=0]`$, and $`D^i_{jk}=[z_j+i z_k=0]`$, using brackets for cohomology classes. All are pullbacks of the origin divisor under homomorphisms to $`E`$. The class of the origin on $`E`$ is $`dx\wedge dy`$ with integral one on the period square. The two pullbacks have coordinate factors $`(a_j+a_k,b_j+b_k)`$ and $`(a_j-b_k,b_j+a_k)`$, respectively. Subtracting the two coordinate divisor classes gives

```math
T_{jk}=D^i_{jk}-P_j-P_k,\qquad
S_{jk}=P_j+P_k-D^+_{jk},\qquad
T_{jk}+iS_{jk}=\eta_j\wedge\overline{\eta_k}.
```

Moving $`\overline{\eta_3}`$ past $`\eta_2`$ contributes one minus sign. Multiplication gives the two expressions checked by the script.

```math
\begin{aligned}
\mathrm{Re}(\omega)&=-T_{13}\wedge T_{24}+S_{13}\wedge S_{24},\\
\mathrm{Im}(\omega)&=-T_{13}\wedge S_{24}-S_{13}\wedge T_{24}.
\end{aligned}
```

Each coefficient comparison uses integers. The direct expansion starts from the four one-forms in factor order and computes powers of $`i`$. The cycle-side expansion starts from pullbacks of the degree-two origin class and uses signed wedge multiplication. Both routes agree, with eight nonzero unit coefficients in each direction and disjoint supports. The support difference also witnesses independence.

## Failed attempts and controls

- **Coordinate divisors alone.** Every degree-four product of the $`P_j`$ is supported on two factors. Both Weil vectors are supported on monomials using all four factors. The two coordinate-span membership tests failed. The graph divisor terms supply the missing coordinates.
- **Omitting the reordering sign.** Replacing the required minus sign by a plus gives the negatives of the targets. The exact comparison rejects both candidates.
- **Dropping signature balance.** Changing the action to three factors with $`i`$ and one with $`-i`$ changes the two eigenspace wedges to types $`(3,1)`$ and $`(1,3)`$. The script detects the change by counting holomorphic and antiholomorphic factors.

Run `python weil_fourfold.py` with Python 3.10 or later. No external packages are needed. The script checks finite coefficient identities and controls. This example uses the extra endomorphisms of a product of CM elliptic curves. The open step is to transport a full-rank algebraic cycle construction past that split fibre.

## Next cycle

Extract one named specialization or correspondence map from Markman's argument. Record its source and target Weil subspaces, the hypotheses used to construct the cycle, and the matrix or rank statement on those subspaces. Use the split computation as a control and look for the first point where its graph-divisor construction ceases to apply.
