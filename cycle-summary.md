# Hodge conjecture research cycle summary

These are research notes by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes. The calculations concern models for known cases of the conjecture.

## From an elliptic product to a simple fourfold

- [Cycle 1](cycle-01.md) recovers both Weil classes of a split fourfold using products of explicit graph-divisor differences.
  Coordinate divisors alone miss both classes, and reversing the exterior-product sign fails.
- [Cycle 2](cycle-02.md) tests the sixfold transfer with an auxiliary surface divisor and obtains rank two and determinant four.
  The product polarization gives rank zero.
- [Cycle 3](cycle-03.md) changes the fourfold to a product with non-split discriminant and still obtains rank two and determinant four.
  Its explicit calculation still uses an elliptic product.
- [Cycle 4](cycle-04.md) tracks four graph-divisor classes under deformation and finds that all four lose divisor type at the two tested parameters.
  Both degree-four Weil directions keep their Hodge type.
- [Cycle 5](cycle-05.md) finds replacement divisor factors by pulling back along an isogeny on one rational fibre.
  Rescaling the old factor without its new cross term fails.
- [Cycle 6](cycle-06.md) evaluates the sixfold transfer where no isogeny back to the original elliptic product exists.
  The graph divisor still gives rank two, with the existence of the sixfold inputs supplied by Markman.
- [Cycle 7](cycle-07.md) checks the Cycle 2 integer transfer in Lean.
  The program recovers two directions with the graph divisor and zero with the product polarization.
- [Cycle 8](cycle-08.md) recovers both Weil directions by multiplying divisors from two surface factors.
  Multiplying the two surface polarizations misses both directions.
- [Cycle 9](cycle-09.md) checks the deformed transfer from Cycle 6 in Lean.
  The encoded graph-divisor choices give rank two and the weighted polarization gives zero.
- [Cycle 10](cycle-10.md) finds a mixed period with a two-dimensional rational endomorphism algebra.
  The product control has dimension twelve and a nontrivial projector, while the mixed model is simple.
- [Cycle 11](cycle-11.md) checks the finite endomorphism equations in Lean.
  They leave two free directions on the mixed model and twelve on the product.
- [Cycle 12](cycle-12.md) finds that products of divisors span one direction on the simple fourfold and miss both Weil directions.
  The product model has a fourteen-dimensional span containing both.
- [Cycle 13](cycle-13.md) checks the divisor-product arithmetic in Lean.
  The test rejects a fifteenth independent product direction for the product model.
- [Cycle 14](cycle-14.md) recovers both missing Weil directions on the simple model by the sixfold transfer.
  The algebraic input is supplied by Markman's result and the surface polarization gives zero.
- [Cycle 15](cycle-15.md) checks eight finite claims about that transfer in Lean.
  The weighted-polarization control still has rank zero.

## From the source class to a marked starting period

- [Cycle 16](cycle-16.md) isolates both Weil directions using a polynomial in a field endomorphism.
  It has rank two in dimension 924, while a simpler operator keeps 452 directions.
- [Cycle 17](cycle-17.md) checks the projector arithmetic in Lean.
  The check rejects rank two for the simpler operator.
- [Cycle 18](cycle-18.md) projects the normalized characteristic class in Markman's genus-three construction.
  The projected class and one translate are independent, while the polarization cube projects to zero.
- [Cycle 19](cycle-19.md) checks six arithmetic claims about that projection in Lean.
  It rejects the claim that the polarization cube yields two independent directions.
- [Cycle 20](cycle-20.md) identifies the source and target rational Hermitian forms and computes the scale and phase on the Weil generators.
  The frame change by itself supplies no geometric correspondence carrying a cycle.
- [Cycle 21](cycle-21.md) checks the frame change in Lean.
  The wrong partner passes the determinant norm check and fails the pairing check.
- [Cycle 22](cycle-22.md) tracks both Weil directions along a marked path from the elliptic product to the sixfold over the simple fourfold.
  A polarized deformation that mixes the field embeddings introduces off-type terms.
- [Cycle 23](cycle-23.md) checks the path and the failing comparison in Lean.
  It rejects a zero coefficient for the off-type terms in that comparison.
- [Cycle 24](cycle-24.md) checks the Hodge types of all seven degree slots in the normalized characteristic-class model.
  An unrelated degree-four product develops two off-type terms along the same path.
- [Cycle 25](cycle-25.md) checks the counts, types and midpoint coefficients in Lean.
  It rejects the assertion that the two cross terms in the comparison have the required type.
- [Cycle 26](cycle-26.md) puts the Fermat quartic's Jacobian period in the rational frame using three elliptic quotients.
  A reflected plane fails positivity, and the required sheaf data on the Fermat curve remain open.
- [Cycle 27](cycle-27.md) checks the marked-period arithmetic in Lean.
  The reflected plane has one negative direction and fails the three-positive-direction test.
- [Cycle 28](cycle-28.md) joins the Fermat and elliptic-product periods by a path with minimum Gram entry eight ninths.
  A detour with the same endpoints has a negative midpoint entry.
- [Cycle 29](cycle-29.md) checks the graph matrix, the positivity inputs and both midpoints in Lean.
  It rejects the claim that the detour's first midpoint entry was positive.
- [Cycle 30](cycle-30.md) constructs two order-five subgroups on the Fermat Jacobian with twenty-five distinct sums.
  The finite checks pass for the chosen pair, and 92 triple and 506 quadruple theta-intersection tests remain.
- [Cycle 31](cycle-31.md) checks the five-torsion grid, failing pairs and intersection-label counts in Lean.
  It rejects the claim that an elliptic projection with only five points still has twenty-five.
- [Cycle 32](cycle-32.md) checks four theta translates along the cyclically aligned order-five point on the Fermat Jacobian.
  An independent AI review found no flaw in that argument, and the degree-two comparison gives a common point.
- [Cycle 33](cycle-33.md) checks the fixed-point, torsion and restriction-degree arithmetic in Lean.
  It rejects a wrong degree factor, while the geometric argument rests on the cited results.
- [Cycle 34](cycle-34.md) maps all 33 earlier cycles to the exact statements they support and the next missing step.
  It ranks three obstacles and explains which ones require new geometry beyond the present calculations.
- [Cycle 35](cycle-35.md) specifies a written test for the mixed quadruple using three exact divisor-class comparisons.
  It gives a nonempty control and states what a future calculation would need to certify.
- [Cycle 36](cycle-36.md) fixes the elliptic marking and checks an explicit nonempty control over a finite field.
  The mixed test screens 113,526 pairs of rational points by their norms and remains inconclusive.
- [Cycle 37](cycle-37.md) checks six finite claims about the marking and explicit control in Lean.
  Lean rejects the wrong ordering of the control fibres. The mixed intersection remains open.
- [Cycle 38](cycle-38.md) compares 46 split-support candidates in the full reduced Fermat Jacobian.
  None passes all three comparisons. Divisors with nonsplit support and intersection points over extensions remain open.
- [Cycle 39](cycle-39.md) checks the matrix ranks for the known common point, a switched shift and one mixed candidate in Lean.
  The mixed rank check trusts Lean's native evaluator and rejects a false rank. The divisor geometry and the rest of the search lie outside the machine check.
- [Cycle 40](cycle-40.md) adds 63,840 conjugate pairs and checks all 124 surviving base-field candidates in the full Jacobian.
  The nonsplit control passes and no mixed candidate passes all three tests. Intersection points over larger fields remain open.
- [Cycle 41](cycle-41.md) checks both point counts, the conjugate pair and a nonsplit control matrix in Lean.
  The point counts trust the native evaluator, and kernel reduction rejects a false control rank. The mixed search remains separate.
- [Cycle 42](cycle-42.md) finds six rational triple points for one Fermat reduction and accounts for the full length of six.
  The fourth translate misses all six in that marking. Matching the reduction to the complex marking remains open.
- [Cycle 43](cycle-43.md) checks the six tangent determinants and length arithmetic in Lean.
  It rejects a false assertion about the control lines, and the geometry and search remain outside Lean.

- [Four theta translates on the Fermat quartic](four-theta-translates-fermat-quartic.md) gives the restriction-degree argument for one orbit of four translates.
  A different marking gives an explicit common point. The note locates both examples relative to Markman’s hypotheses.
- [Cycle 45](cycle-45.md) finds a place above 19 where the prescribed complex marking reduces to the tested coordinates.
  The proper incidence model compares the four translated divisors. The complex deduction awaits independent review.
- [Reading the Weil-class and Fermat quartic calculations](notes/reading-the-weil-and-fermat-calculations.md) records the front-page guide and its exact checks.
  Pull request #2 is open for independent readers.
- [Matching the six Fermat points to the specialized divisor equations](notes/specialized-fermat-divisor-equations.md) checks the six points and the signs of the shifts.
  Reversing one shift fails. The complex deduction remains with the independent reviewer.

- [A second mixed quadruple of Fermat theta translates](notes/second-mixed-quadruple-of-fermat-theta-translates.md) tests a new fourth shift and finds zero possible partners at all six finite-field points.
  The control finds all six known partners. The geometric comparison and the full arithmetic replay passed independent AI review.

- [Symmetries of the marked Fermat theta translates](notes/symmetries-of-the-marked-fermat-theta-translates.md) reduces the 506 translation orbits to 286 under holomorphic symmetries and 82 when coefficient conjugation is allowed.
  The axis swap is rejected. Three complex fourfold cases are recorded in the repaired account, leaving 79 of the 82 representatives without a conclusion.

- [All fourth shifts through six Fermat theta points](notes/all-fourth-shifts-through-a-fermat-theta-triple.md) tests all 22 fourth shifts after the fixed six-point triple and finds 20 empty intersections and two common points at the same triple point.
  The batch covers 22 of 82 classes under the calculated symmetry action. The new conclusions are confined to the finite-field model.

- [Markman’s hypotheses for the marked Fermat Jacobian](notes/markmans-hypotheses-on-the-fermat-jacobian.md) records which conditions hold and which still need checking, including disjointness of the second family.
  At that stage two complex fourfold cases were recorded. The subsequent symmetry-note repair accounts for a third, leaving 79 representatives without a complex conclusion.

- [Two Fermat theta intersections at a second place above 19](notes/two-fermat-theta-intersections-at-a-second-place.md) finds both common points at a distinct residue place related by inversion.
  The quarter-turn place gives a witness for the second shift and an inconclusive result for the first, and the successful calculations leave both complex intersections open.

- [The point-difference test for the second Fermat family](notes/point-difference-test-for-the-second-fermat-family.md) finds why the cyclic fixed-point argument fails and checks all four nonzero shifts in the finite-field model.
  No exact point difference survives. The comparison needed for complex disjointness awaits independent review.

- [Lifting a quarter-turn theta witness modulo 361](notes/quarter-turn-theta-lift-modulo-361.md) finds rank eight for the lift equations and nine after adjoining their constants.
  The fourth-translate witness fails to lift at this precision. The repeated-translate control lifts and the deliberately perturbed control fails.

- [A specialization test for disjoint Abel–Jacobi translates](notes/specializing-point-differences-on-the-fermat-quartic.md) matches four residual sections to the proper point-difference incidence and recovers all 476 diagonal pairs at zero shift.
  Pairwise disjointness over the complex numbers awaits independent review of the comparison.

- [The dimension of all marked Fermat theta triples](notes/uniform-finiteness-of-marked-theta-triples.md) covers 15 classes by earlier fourfold emptiness and the last by a smooth pair and an outside point in the finite model.
  The comparison to all complex triples awaits independent review.

- [From the marked Fermat Jacobian to Markman’s Weil classes](notes/remaining-obligations-for-the-fermat-weil-construction.md) lists the outstanding geometric tests and the cited sheaf and deformation steps.
  There are 79 fourfold classes without a complex conclusion. A finite triple with a nonempty fourth intersection tests why the obligations differ.

[The reviewed comparison for the first mixed quadruple](notes/mixed-theta-translates-of-the-fermat-quartic.md) explains how the earlier six-point computation gives complex emptiness for that orbit.
