# Cycle 33 · Checking the theta-intersection arithmetic in Lean

We asked Lean to check the finite calculations behind the test of four shifted theta divisors. Lean accepted five statements without axioms and rejected a version with a wrong degree factor. This checks the arithmetic used on the Fermat Jacobian, while the link from the numbers to the actual intersection uses the geometry cited in Cycle 32.

## What Lean checked

| Lean theorem | Statement checked | Axiom list |
| --- | --- | --- |
| `fixedLinesAndFermatValues` | The three candidate lines satisfy the eigenvector test, and the Fermat polynomial has values $`3,0,0`$ there. | `[]` |
| `quotientGenusInputs` | The ramification contribution is $`4`$, and the quotient genus equation selects $`1`$ among $`0,1,2,3`$. | `[]` |
| `fourTranslationInputs` | Five diagonal labels are distinct and fixed by the rotation, the first four are distinct, and $`2\cdot 3=1`$ modulo five. | `[]` |
| `candidateDegrees` | Positive factor pairs are $`(1,3),(3,1)`$ for total degree three and $`(1,2),(2,1)`$ for total degree two. | `[]` |
| `restrictionDegreeChecks` | The restriction degrees from total degree three are below four and exclude two. The comparison from total degree two includes two. | `[]` |

Every positive factor of a positive integer is bounded by that integer, which explains the range used by `degreePairs`. The distinct-label calculation compares concrete lists with decidable equality. The genus check evaluates a bounded list, using $`g(D)\leq 3`$ from Riemann–Hurwitz for a degree-three cover of a genus-three curve.

Run [the Lean file](WeilThetaIntersection.lean) with Lean 4.8.0.

```sh
lean WeilThetaIntersection.lean
```

The file prints the axiom dependencies for all five statements. For the failing control, replace the pair `(3, 1)` in `candidateDegrees` with `(2, 1)` and rerun the command. Lean rejected that changed statement with exit code 1 and identified the proposed equality as false.

[Cycle 32](cycle-32.md) gives the geometric argument. It uses the quotient maps to put the marked torsion point on an elliptic curve in the Jacobian, the Jacobian pairing to compute a pullback degree, and a classification of elliptic curves contained in a theta divisor. Those steps, the count of zeros of a section and the explicit common point for the failing geometric comparison are outside this Lean file. No numerical theta evaluation was used.
