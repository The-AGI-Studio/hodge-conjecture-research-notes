# Cycle 43 · Checking the six tangent calculations in Lean

We asked Lean to check the coordinates and tangent calculations for the six points in the finite-field model. It reproduced all six nonzero determinants and rejected the assertion that the control divisors have different tangent normals. This checks the encoded arithmetic and leaves the geometry and the comparison with the complex marking to separate arguments.

## What Lean checked

[The Lean file](WeilThetaTriple.lean) encodes the base field and its quadratic extension as in [Cycle 40](cycle-40.md). It takes the worked divisors and normals from [Cycle 42](cycle-42.md). For two distinct points it checks their joining line by a cross product. For a doubled point it checks the line given by the cubic partial derivatives, with the common factor of four removed.

| Declaration | Exact check | Axiom list |
| --- | --- | --- |
| `rationalDivisorLines` | The 18 input divisors have support on the quartic, with split or conjugate support, and the line coordinates match. | `[]` |
| `tripleDeterminants` | The six determinants are 212, 39, 349, 308, 250 and 112 in the encoding. Each is nonzero. | `[]` |
| `controlLines` | Both control lines match the input divisors and have proportional normals. | `[]` |
| `residualLength` | The list has six entries and the length budget $`3!-6`$ is zero. | `[]` |
| `frobeniusArithmetic` | The trace count is $`-38`$, the relevant degree expression is zero, the scalar $`-19`$ is odd, and $`73^4=-1`$ in the field. | `[]` |

Run `lean WeilThetaTriple.lean` from the repository root with Lean 4.8.0. The file prints the exact axiom list for every declaration. For the rejected variant, replace `= (0, 0, 0)` by `≠ (0, 0, 0)` in the last clause of `controlLines`. Kernel reduction rejects that proposition.

Lean checks the input point pairs and line calculations. It leaves the divisor-class equalities, completeness of the finite search and absence of a fourth-translate candidate to the Python computation. The identification of a line with a theta tangent normal, connectedness, and the length formula are the cited geometric steps in [Cycle 42](cycle-42.md). The file makes no complex specialization check.
