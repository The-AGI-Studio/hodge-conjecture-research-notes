# Cycle 41 · Checking the conjugate-divisor arithmetic in Lean

We asked Lean to count points in the two fields of the Fermat model and to check one comparison from the known common point. Lean reproduced both counts, checked the conjugate pair, and rejected a wrong rank for the comparison matrix. This checks field and matrix arithmetic in the finite model, while the complex intersection and the Hodge conjecture remain open.

## What Lean computed

[The Lean file](WeilConjugateDivisors.lean) tabulates the number of fourth roots of each field element in an array. For the Fermat quartic it uses this table to count solutions in the chart $`Z=1`$ and then adds the solutions at $`Z=0`$ with $`Y=1`$. It also verifies the coordinates of the nonsplit pair exhibited in [Cycle 40](cycle-40.md#controls-and-full-comparisons).

| Declaration | Exact check | Axiom list |
| --- | --- | --- |
| `extensionParameter` | None of the 361 base-field elements has square 20 in the encoding | `[]` |
| `fermatPointCounts` | 476 points over $`\mathbb F_{361}`$ and 128,156 over its quadratic extension | `[Lean.ofReduceBool]` |
| `divisorCounts` | 63,840 two-element orbits from the two point counts, and 177,366 divisors after adding rational pairs with repetition | `[]` |
| `orbitWitness` | The two displayed points are distinct, exchanged by conjugation, and on the affine quartic | `[]` |
| `conjugateControlRank` | Rank 5 for the eight-by-six matrix for the control shift $`b`$ | `[]` |

The last matrix evaluates the six degree-two monomials at the eight input points, all with multiplicity one. The matrix has six columns, so the count of five pivots gives nullity one. The false variant changes `pivots 6 comparisonMatrix = 5` to `pivots 6 comparisonMatrix = 6`. Lean rejects it because the proposition is false.

From the repository root run `lean WeilConjugateDivisors.lean` with Lean 4.8.0. The file prints every axiom list. The two full point counts use `native_decide` and trust the native evaluator through `Lean.ofReduceBool`. The other four declarations use kernel reduction.

The geometry that identifies the two-element orbits with closed points of degree two and turns the evaluation matrix into a class comparison is set out with sources in [Cycle 40](cycle-40.md) and [Cycle 38](cycle-38.md#use-an-exact-comparison). The elliptic norm search and all 372 mixed class comparisons are separate Python computations. Lean does not check emptiness over any field.
