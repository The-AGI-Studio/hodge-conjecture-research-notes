# Cycle 19 · Lean checks the characteristic-class calculation

We asked Lean to check the numbers in the model of Markman's characteristic-class calculation. It accepted six arithmetic checks, including the test for two independent directions, and rejected a nonzero determinant for the polarization cube. This verifies the arithmetic, and the geometric interpretation of the input remains tied to Markman's results.

## What Lean checks

[The Lean file](WeilCharacteristicProjection.lean) encodes Gaussian integers as pairs of integers. It starts with the spinor coefficients with common denominator 4, multiplies their numerators, and checks an input coefficient of $`5/16`$ for each pure square. It also evaluates the projector numerator on the two pure eigenvalues and the polarization eigenvalue.

The signs from the dual sheaf are accounted for by negating the pure coefficients. With common denominator 16 the output columns of the projected class and its translate are $`(-10,0)`$ and $`(-1170,440)`$. The determinant numerator is $`-4400`$, with denominator $`16^2`$, giving $`-275/16`$. The zero input in the pure sectors models the polarization cube, which is killed by the projector. Both columns and their determinant then vanish.

The arithmetic file takes its input from [cycle 18](cycle-18.md). The filtration of the two pure terms, the invariance of the mixed terms during Chern normalization, and the sheaf identification that supplies the sign are cited there. The separate Python run evaluates the same rational columns as fractions. The programs do not construct a sheaf, specialize a cycle, or identify this basis with the fourfold model's lattice coordinates. [Markman, Theorem 1.4.1 and §6.4](https://arxiv.org/html/2502.03415v2#S6.SS4)

## Rerun and failed control

Run `lean WeilCharacteristicProjection.lean` with Lean 4.8.0. Each of the six theorems uses `decide`, and `#print axioms` returns the exact axiom list `[]` for each. In a disposable copy, changing the polarization-cube determinant numerator from 0 to -4400 makes Lean exit with code 1 and report that the proposition is false.
