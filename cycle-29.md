# Cycle 29 · Lean checks the period path arithmetic

We asked Lean to check the numbers behind the two paths in the six-dimensional model. It accepted five exact checks and rejected a replacement claiming the detour's first midpoint entry was positive. The machine check covers the arithmetic for a known case of the Hodge conjecture, while the path's interpretation and the transport of a cycle still require mathematical arguments.

## Machine-checked computation

The [Lean file](WeilPeriodBridge.lean) checks the finite matrix arithmetic of [Cycle 28](cycle-28.md) with Gaussian integers. To evaluate the Gram diagonal at rational parameters it uses integer numerators with a common positive denominator.

| Lean theorem | Explicit check | Axiom list |
| --- | --- | --- |
| `graphCertificate` | The projection block has determinant $`5400`$, and the graph numerator satisfies $`LB=15N`$. | `[]` |
| `weightedLoss` | The nine entries of $`L^*D_-L`$ give the diagonal $`25,9,9`$. | `[]` |
| `encodedMargin` | The largest loss numerator is $`25`$, giving the endpoint ratio $`(225-25)/225=8/9`$. | `[]` |
| `commonEndpoints` | The scaling factors at the two endpoints are one and zero for both paths. | `[]` |
| `midpointChecks` | With common denominator $`3600`$, the straight midpoint numerators are $`3500,3564,3564`$ and the detour numerators are $`-2800,1296,1296`$. | `[]` |

Rerun with Lean 4.8.0 from the repository root.

~~~sh
lean WeilPeriodBridge.lean
~~~

The failing variant changes the first detour numerator in `midpointChecks` from `-2800` to `2800`. Lean rejects the changed proposition with exit code 1.

## Scope

The full-interval bound in Cycle 28 uses the real inequality $`0\le(1-t)^2\le1`$ and the formula for the restricted Hermitian form. Lean checks the integer coefficients and comparisons used in that argument. The interpretation of positive planes as periods, the rational frame for the Fermat Jacobian and the lack of an identified relative algebraic cycle belong to the cited mathematical discussion.
