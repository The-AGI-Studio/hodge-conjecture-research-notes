# Cycle 25 · Lean checks the characteristic-class arithmetic

We asked Lean to check the counts and exact coefficients in the six-dimensional model. It accepted five checks and rejected the assertion that both terms in the comparison keep the required type. This verifies arithmetic in a known case of the Hodge conjecture, while the geometric argument about a specific sheaf remains cited.

## Machine-checked computation

The [Lean file](WeilCharacteristicPath.lean) encodes each monomial by its coordinate support and counts holomorphic and antiholomorphic factors using the reference signs from [Cycle 24](cycle-24.md). For a product of $`p`$ distinct coordinate pairs, the coefficient in the $`p`$-th power is encoded as $`p!`$ times the product of the selected weights. The midpoint arithmetic uses integer numerators and the square of the denominator.

| Lean theorem | Explicit check | Axiom list |
| --- | --- | --- |
| `polarizationCounts` | The seven powers have $`1,6,15,20,15,6,1`$ terms, and the last signed coefficient is $`-6480`$. | `[]` |
| `pairedTypes` | Every supported monomial in the $`p`$-th power has type count $`(p,p)`$. | `[]` |
| `middleSupports` | Both Weil wedges count as $`(3,3)`$ and have distinct supports outside the cube's support. | `[]` |
| `midpointArithmetic` | The first boost at halfway has determinant numerator $`169-48=121`$, and the cross factor has rational part $`52/121`$ multiplying $`\sqrt 3`$. | `[]` |
| `coordinateComparison` | The reference product counts as $`(2,2)`$ and the two cross terms count as $`(3,1),(1,3)`$. | `[]` |

Rerun with Lean 4.8.0 from the repository root.

~~~sh
lean WeilCharacteristicPath.lean
~~~

For the failing variant change `crossTypes = [(3, 1), (1, 3)]` to `crossTypes = [(2, 2), (2, 2)]` in `coordinateComparison`. Lean rejects this proposition and exits with code 1.

## Scope

The finite check uses the exterior-power coefficient rule for distinct commuting degree-two factors. The factor $`\sqrt{3}`$ is represented by its squared contribution to the boost, and the sign of the real root comes from the path formula. The connection between the marking and the Hodge decomposition is given in Cycle 24. Markman's description of the invariant subspaces, the descent through his isogeny and the deformation of his sheaf are cited mathematical inputs.
