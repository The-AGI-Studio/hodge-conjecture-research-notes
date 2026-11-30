# Cycle 39 · Checking Jacobian comparison matrices in Lean

We used Lean to check the exact matrix arithmetic for the known common point and one mixed candidate in the finite-field model. The three checks for the known point passed, and with a check that trusts Lean's native evaluator, the mixed candidate failed two of its three comparisons. This verifies selected arithmetic in the model and leaves the complex intersection and the Hodge conjecture open.

## The exact calculation

[Cycle 38](cycle-38.md) used matrices of local vanishing conditions to compare degree-two classes on the reduced Fermat quartic. [The Lean file](WeilJacobianDivisors.lean) counts pivots using fraction-free elimination. When the pivot coefficient is nonzero, it scales the other row by that coefficient and subtracts a multiple of the pivot row. These operations preserve rank. The pivot column and row then account for one rank, and the calculation continues on the remaining columns.

| Lean declaration | Exact output | Axioms reported |
| --- | --- | --- |
| `controlRanks` | Ranks 5, 5, 5 on three eight-by-six matrices | `[]` |
| `switchedRank` | Rank 6 on the eight-by-six matrix with a switched shift | `[]` |
| `extensionParameterNonsquare` | No element of $`\mathbb F_{361}`$ squares to the encoded value 20 | `[]` |
| `mixedSampleRanks` | Ranks 22, 22, 21 on three 24-by-22 matrices | `[Lean.ofReduceBool]` |

The control matrices are built from affine points and the first-order rows for two repeated zeros of the denominator. The three mixed matrices are the recorded vanishing-condition matrices for the first base divisor in the [Cycle 38 example](cycle-38.md#recover-all-split-candidates), in the order of shifts $`P,Q,P+Q`$. Their nullities are 0, 0 and 1. As the false variant, change the stated mixed ranks from `[22, 22, 21]` to `[22, 21, 21]`. Lean rejects the change because the proposition is false.

From the repository root run `lean WeilJacobianDivisors.lean` with Lean 4.8.0. The file prints the axiom list for each declaration. Kernel reduction on the three larger matrices exceeded the memory budget, so their calculation uses `native_decide` and trusts Lean's native evaluator through `Lean.ofReduceBool`. The other three declarations use kernel reduction.

The machine check takes the point data and mixed matrix entries as inputs. The quotient formulas, the identification of a degree-zero section with divisor-class equality, and the derivation of all the vanishing conditions remain in [Cycle 38](cycle-38.md#use-an-exact-comparison). The other 135 mixed comparisons remain an exact Python computation. Effective divisors with conjugate support and intersection points defined over a larger field remain outside both cycles.
