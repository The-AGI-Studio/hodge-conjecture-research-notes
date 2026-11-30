# Cycle 23 · Lean checks the marked path arithmetic

We asked Lean to check the arithmetic that describes the deformation and its failing comparison in the six-dimensional model. Lean accepted five exact checks and rejected the replacement claiming the failing comparison leaves both classes in their original type. The machine check covers the arithmetic in the model, and the geometry that would carry an actual algebraic cycle remains a separate step.

## Machine-checked computation

The [Lean file](WeilMarkedPath.lean) uses integer polynomial coefficients and sign lists for the finite data in [Cycle 22](cycle-22.md). For each block it writes $`q=n/d`$ and $`z=t^2`$. It checks equality of the coefficient lists for $`(d+nz)^2-4dnz`$ and $`(d-nz)^2`$.

| Lean theorem | Computation | Axiom list |
| --- | --- | --- |
| `encodedDeterminants` | Coefficient lists agree and are $`(9,-6,1),(4,-4,1),(25,-30,9)`$. | `[]` |
| `encodedMargins` | The lower bound $`2/5`$ holds by cross multiplication and is reached at the endpoint for the third block. The midpoint denominators are $`11/12,7/8,17/20`$. | `[]` |
| `encodedEndpoints` | The squared lower entries $`3,8,5`$ and diagonal entries $`2,3,4`$ match the three input blocks by cross multiplication. | `[]` |
| `encodedBalancedTypes` | The two sign lists each count as $`(3,3)`$. | `[]` |
| `encodedSqueeze` | The first real pair has determinant one, the transformed factors have numerators $`5,3`$ over $`4`$, and the flipped signs give $`(2,4),(4,2)`$. | `[]` |

Rerun with Lean 4.8.0 from the repository root.

~~~sh
lean WeilMarkedPath.lean
~~~

The failing variant replaces `oppositeNumerator = 3` with `oppositeNumerator = 0` in `encodedSqueeze`. Lean exits with code 1 because the changed proposition is false.

## What the encoded checks cover

The coefficient equalities can be evaluated at any real parameter using the block formula in Cycle 22. The interval bound uses $`0\le t^2\le1`$, and the endpoint match uses the positive square root. These are the arguments linking the finite checks to the real matrices. The formal file computes the encoded data. The construction of the polarized family, the identification of the exterior lines with Weil classes, and Markman's semiregularity and algebraicity argument are mathematical inputs cited in Cycle 22 and outside this Lean file.
