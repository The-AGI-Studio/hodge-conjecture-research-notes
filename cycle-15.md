# Cycle 15 · Lean checks the simple-fourfold transfer

We asked Lean to repeat the arithmetic that moves two classes from a larger space to our simple fourfold model. It accepted the eight checks and rejected the claim that the surface polarization recovers both directions. This is a machine-checked computation in a known case, and the existence of the starting algebraic cycles is supplied by Markman's mathematical argument.

## What Lean checks

[The Lean file](WeilSimpleTransfer.lean) builds exterior forms from signed integer coefficients and integrates by retaining the terms with the chosen surface volume. It checks the three boost determinants, the signed determinant product, and the full two-column exterior expansion in the sixfold. It checks all output coefficients against the claimed combinations of the target basis before computing ranks and determinants in that basis.

| Auxiliary divisor | Rank | Determinant |
| --- | --- | --- |
| First graph difference | 2 | 4 |
| Second graph difference | 2 | 4 |
| Sum of graph differences | 2 | 8 |
| Weighted surface polarization | 0 | 0 |

The file also checks the entries of a diagonal minor with diagonal $`(2,-2,-2)`$ for the polarization square and the two outputs from the first graph difference. Its determinant is $`8`$, giving three independent columns. This certifies that both recovered directions lie outside the one-dimensional divisor-product span calculated in [cycle 12](cycle-12.md). Wedging either output with the fourfold polarization gives zero.

The file concerns integer coefficient lists. The identification of those lists with cohomology, the simple model's divisor-product line, the algebraicity of the sixfold input, and the realization of intersection and pushforward by algebraic cycles enter through the geometry explained and cited in [cycle 14](cycle-14.md). In particular, Markman's Theorem 1.5.1 supplies existence of the starting cycles. Lean checks what their classes yield under the encoded transfer. [Markman, §1.5](https://arxiv.org/html/2502.03415v2#S1.SS5)

## Rerun and failed control

Run `lean WeilSimpleTransfer.lean` from this directory with Lean 4.8.0. The eight theorems use `decide`, and `#print axioms` reports the empty list `[]` for each. In a disposable copy, changing the weighted polarization's rank from 0 to 2 in `transferRanksAndDeterminants` makes Lean exit with code 1 and report that the proposition is false.
