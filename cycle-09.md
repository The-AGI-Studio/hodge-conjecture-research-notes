# Cycle 9 · Lean checks the transfer on the deformed model

We asked Lean to replay the integer calculation that transfers two classes from a larger space to the deformed fourfold in our model. It recovered both classes with either graph-divisor choice and neither with the weighted polarization. This verifies the arithmetic for one model, while Markman’s result supplies the algebraic representatives and the general Hodge conjecture remains open.

## What was checked

[WeilDeformedTransfer.lean](WeilDeformedTransfer.lean) starts with the ordered lattice one-forms of [cycle 6](cycle-06.md). For each field-embedding factor it multiplies by a real one-form plus or minus $`i`$ times a second one-form. It computes the real and imaginary exterior coefficients by reordering indices, counting sign changes, and discarding repeated indices. On the last two factors it obtains the two graph-divisor classes this way and builds the weighted polarization separately.

For each choice $`d`$, the code forms $`\gamma_j\wedge d`$ for both sixfold basis forms $`\gamma_j`$. Integration in this coefficient model keeps precisely the terms with the ordered auxiliary volume and removes those last four indices. Lean compares the resulting coefficients with the complete target forms $`u,v`$. It also checks that the two selected target monomials separate the basis directions. The ranks and determinants then come from the resulting two by two matrices.

| Auxiliary class | Two output columns in the target basis | Rank | Determinant |
| --- | --- | --- | --- |
| First graph-divisor difference | $`-2u`$, $`-2v`$ | 2 | 4 |
| Second graph-divisor difference | $`2v`$, $`-2u`$ | 2 | 4 |
| Weighted polarization | $`0`$, $`0`$ | 0 | 0 |

## Rerun and failed control

Run `lean WeilDeformedTransfer.lean` from this directory with Lean 4.8.0. The file uses Lean’s core library and `decide` and reports no axiom dependencies for its four named theorems. The file includes the negative control that the weighted polarization cannot have rank two. In a disposable copy, change the first rank-two assertion in `transferRanksAndDeterminants` to `(matrixOf (transfer weightedPolarization)).rank = 2`. Lean rejects that version.

The program checks the finite exterior arithmetic. Markman’s result supplies the existence of algebraic representatives for the input classes on the split sixfold. The Lean file does not check that geometric result, the Hodge type, or the obstruction to an isogeny on the deformed fibre. [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)
