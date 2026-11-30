# Cycle 31 · Lean checks the five-torsion arithmetic

We asked Lean to check the finite arithmetic behind the proposed points on the Fermat Jacobian. It accepted six checks and rejected the claim that a deliberately collapsed projection still had twenty-five different points. This verifies the finite calculations for a known case of the Hodge conjecture, while the intersections of the actual geometric surfaces remain to be checked.

## Machine-checked computation

The [Lean file](WeilFermatTorsion.lean) encodes the elliptic five-torsion coordinates from [Cycle 30](cycle-30.md) by pairs of residues. It enumerates the subgroup elements, their projections and the candidate translation pairs.

| Lean theorem | Explicit check | Axiom list |
| --- | --- | --- |
| `goodGrid` | Three inverts two modulo five, the two groups have five elements each, and their overlap has one element with 25 distinct sums. | `[]` |
| `fullProjections` | The three determinants are $`1,2,3`$ and all projection sizes are $`25`$. | `[]` |
| `failingPairs` | A dependent pair has overlap and sum size five, and the other variant retains 25 sums with projection sizes $`(25,25,5)`$. | `[]` |
| `quotientTranslations` | There are 25 distinct pairs of the form $`(x-y,x+y)`$. | `[]` |
| `orbitInputs` | All nonzero translation labels have order five, and sums of distinct cyclic labels attain all five residues. | `[]` |
| `intersectionCounts` | The binomial counts are 2300 and 12650, and division by the orbit size 25 gives 92 and 506. | `[]` |

Rerun with Lean 4.8.0 from the repository root.

~~~sh
lean WeilFermatTorsion.lean
~~~

For the failing variant, change `projectionSizes collapsed = [25,25,5]` to `projectionSizes collapsed = [25,25,25]` in `failingPairs`. Lean rejects the changed proposition and exits with code 1.

## Scope

The free action on sets of three or four labels follows from the order-five calculation and the orbit argument in Cycle 30. The Python script lists the actual representative label sets and Lean checks the ingredients for their counts. The realization of the residues by the elliptic quotient maps, Markman's general-position conditions and every theta-divisor or curve intersection remain outside this file.
