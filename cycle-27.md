# Cycle 27 · Lean checks the marked Jacobian period arithmetic

We asked Lean to check the numbers that placed the curve's period in the six-dimensional model. It accepted five exact checks and rejected the assertion that the reflected period still had three positive directions. This verifies the arithmetic for a known case of the Hodge conjecture, while the identification of the geometric inputs comes from the cited arguments.

## Machine-checked computation

The [Lean file](WeilJacobianPeriod.lean) uses Gaussian integers for the columns of $`3C`$ and checks the source period block after multiplying by two. It uses the algebraic inputs detailed in [Cycle 26](cycle-26.md).

| Lean theorem | Explicit check | Axiom list |
| --- | --- | --- |
| `quotientData` | The genus and ramification integers satisfy the degree-two Riemann–Hurwitz equation, and the listed sign characters have one positive slot each. | `[]` |
| `sourcePeriodBlock` | The two input vectors have eigenvalues $`2i`$ and $`-2i`$ for the doubled matrix. The imaginary entries of the Hermitian matrix times the doubled matrix are $`8,32`$ on the diagonal. | `[]` |
| `transportedGram` | All 36 pairings of the six image columns give the diagonal $`288,288,288,-288,-288,-288`$. | `[]` |
| `referenceProjection` | The projection determinant is $`5400`$ and the first column has a $`-6`$ in the third row. | `[]` |
| `reflectedFailure` | The reflected plane has diagonal $`-288,288,288`$ and zero cross terms. | `[]` |

Rerun in Lean 4.8.0 from the repository root.

~~~sh
lean WeilJacobianPeriod.lean
~~~

For the failing variant change `gramDiagonal [-288,288,288]` in `reflectedFailure` to `gramDiagonal [288,288,288]`. Lean rejects the changed proposition and exits with code 1.

## Scope

The integer check uses the quotient degrees, the chosen dual basis and the matrix from Cycle 20. The connection between the curve, its quotient maps, its Jacobian polarization and the chosen marked period is given in Cycle 26. The hyperelliptic comparison is excluded by the geometric hypothesis cited there. Selecting translates and checking Markman's general-position conditions for the Fermat quartic remain separate steps.
