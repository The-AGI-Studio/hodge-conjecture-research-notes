# Cycle 21 · Lean checks the Hermitian frame change

We asked Lean to check the numbers in the change of coordinates between the two sixfold models. It accepted five checks and rejected a substitute that has the right determinant norm but gives the wrong pairing. The file verifies the arithmetic of the models, while transporting a cycle still requires a geometric construction.

## What Lean checks

[The Lean file](WeilHermitianFrames.lean) represents each Gaussian integer by two integers. It stores the six columns of the matrix from [cycle 20](cycle-20.md) after multiplying by 3 to clear denominators. It computes all 36 Hermitian pairings and the determinant by cofactor expansion. The scaled determinant is $`-124416i`$, so the unscaled determinant is $`-512i/3`$.

Multiplying the first target coordinate by $`i`$ preserves the pairings and gives a different scaled determinant, $`124416`$. Replacing the first imaginary partner by a real one preserves the determinant norm but changes the first cross pairing from $`72i`$ to $`72`$ in the scaled matrix.

The file also applies the real coordinate map to the two columns from cycle 18. With common denominator 48 the numerators are $`(0,-5120)`$ and $`(-225280,-599040)`$. Their determinant after restoring the denominator is $`-4505600/9`$.

The matrix entries and output columns are exact. The interpretation of the top exterior power, the normalization using the Fourier transform, and the argument ruling out an isogeny between the endpoints are given in cycle 20 and use the cited geometry. The file does not implement a family or a correspondence that would move a cycle. [Markman, §§3.1 and 6.3–6.4](https://arxiv.org/html/2502.03415v2#S6)

## Rerun and failed control

Run `lean WeilHermitianFrames.lean` with Lean 4.8.0. All five theorems use `decide` and have exact axiom list `[]` under `#print axioms`. Changing the wrong-partner control to assert equality of the Gram matrices makes Lean exit 1 and report that the proposition is false.
