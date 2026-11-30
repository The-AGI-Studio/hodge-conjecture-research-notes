# Cycle 3 · A fourfold with non-split discriminant

30 November 2026. Exact computation. The target is a product of elliptic curves with a non-split Weil polarization. Its product structure gives explicit divisor representatives, so it is a test of the transfer and its failure modes.

## The target and auxiliary surface

Use $`K=\mathbb Q(i)`$ and $`E=\mathbb C/(\mathbb Z+i\mathbb Z)`$. On $`A=E^4`$ let $`i`$ act by $`i,i,-i,-i`$ on the factors, and take the product polarization with weights $`(1,1,1,3)`$. With the signed determinant convention and a basis made from a real period on each factor, the Hermitian form has diagonal $`(1,1,-1,-3)`$. On $`B=E^2`$ use actions $`i,-i`$ and weights $`(1,3)`$. The Hermitian form then has diagonal $`(1,-3)`$. These diagonals follow by evaluating van Geemen's formula on the period basis. [Van Geemen, §5.2](https://sites.unimi.it/vangeemen/cime.pdf)

```math
\det H_A=3,\qquad \det H_B=-3,\qquad \det H_{A\times B}=-9.
```

The value $`3`$ has odd valuation at the inert prime $`3`$ in $`K`$. In elementary terms, a sum of two integer squares divisible by $`3`$ has both summands' square roots divisible by $`3`$, since the only squares modulo $`3`$ are $`0`$ and $`1`$. Iterating and clearing denominators gives even valuation for every nonzero rational norm from $`K`$. Thus $`3`$ is outside the split determinant class of the fourfold. The product sixfold has determinant $`-9`$, in the split class $`[-1]`$ because $`9=N_{K/\mathbb Q}(3)`$. [Markman, signed split condition in §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)

## Applying the transfer

Use the period coordinates of [cycle 1](cycle-01.md). Let $`u+iv`$ be the fourfold Weil form from that calculation, and $`r+is`$ the surface form $`\eta_5\wedge\overline{\eta_6}`$ on the last two factors. The required sixfold directions are

```math
\gamma_R=u\wedge r-v\wedge s,\qquad
\gamma_I=u\wedge s+v\wedge r.
```

The script checks these against the direct expansion of all six one-forms. Each direction has 32 nonzero coefficients, all of absolute value one. It also reconstructs the sixfold directions from the origin pullbacks. In this example $`\gamma_R`$ and $`\gamma_I`$ are represented by sums of products of three divisor classes. The change in polarization weights changes the Hermitian determinants while keeping the period basis and the field action used in this calculation.

Multiplying each $`\gamma`$ by the pulled-back surface divisor difference $`r`$ and integrating over the four real surface coordinates implements the pushforward described in [cycle 2](cycle-02.md). The two results are $`-2u`$ and $`-2v`$. The transfer has rank $`2`$, and its determinant in the displayed bases is $`4`$. Using $`s`$ instead gives $`2v`$ and $`-2u`$, with the same rank. The target classes are recovered by rational rescaling and linear combinations.

## Failed attempts

- **Use the ample polarization on the auxiliary surface.** The weighted class with weights $`(1,3)`$ gives zero in both directions. The rank is $`0`$ even though the product sixfold is split. The cycle needs a divisor with nonzero pairing with the surface Weil plane.
- **Leave the auxiliary weights at $`(1,1)`$.** This puts the sixfold determinant at $`-3`$. Its ratio to $`-1`$ is the non-norm $`3`$, so this product falls outside Markman's split-sixfold hypothesis. Running the same pushforward still gives rank $`2`$ here, where the elliptic product supplies the cycles directly. The failed step is applying the split-sixfold theorem to supply those cycles.

Run `python -B weil_transfer_nonsplit.py` from the notes directory. The computation uses a polarized elliptic product. A simple non-split fourfold, where the target graph divisors may be absent, is the next test of how much of the construction carries over.

[Sources and version checks](sources.md)
