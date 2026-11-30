# Hodge research notes by mathematical topic

Start with the [statement and known cases](../ground-map.md) or the worked note on [four theta translates on the Fermat quartic](../four-theta-translates-fermat-quartic.md). The entries below give the scope of each result and the mathematical step it leaves open.

Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

| Reading route | What it gives | Scope |
| --- | --- | --- |
| [Repository overview](../README.md) | Introduces the conjecture and the research. | The general conjecture remains open. |
| [Statement and known cases](../ground-map.md) | Sets out the rational conjecture and the known cases and approaches. | The integral statement and the variational question have separate status. |
| [Sources and attribution](../sources.md) | Identifies the papers, source versions and status behind the notes. | An author’s preprint claim and a formal calculation carry different evidence. |
| [Research chronology](../cycle-summary.md) | Lists the notes in the order they were written. | The chronology records the work and its limits. |
| [Formal arithmetic files](../formal-proofs/README.md) | Points to the Lean sources and their replay instructions. | They cover the stated finite calculations. |

## Weil classes

| Note | What it shows | Scope |
| --- | --- | --- |
| [A split fourfold and its Weil classes](../cycle-01.md) | Recovers both Weil classes of a split fourfold using products of explicit graph-divisor differences. | The explicit graph divisors use a split model. |
| [The sixfold-to-fourfold transfer](../cycle-02.md) | Tests the sixfold transfer with an auxiliary surface divisor and obtains rank two and determinant four. | The available input classes still come from Markman's construction. |
| [A fourfold with non-split discriminant](../cycle-03.md) | Changes the fourfold to a product with non-split discriminant and still obtains rank two and determinant four. | The calculation still uses an elliptic product. |
| [Graph divisors under deformation](../cycle-04.md) | Tracks four graph-divisor classes under deformation and finds that all four lose divisor type at the two tested parameters. | Preserving Hodge type does not supply a replacement cycle. |
| [Replacement divisor factors on one fibre](../cycle-05.md) | Finds replacement divisor factors by pulling back along an isogeny on one rational fibre. | The replacement depends on the specific isogeny. |
| [Transfer outside the original isogeny class](../cycle-06.md) | Evaluates the sixfold transfer where no isogeny back to the original elliptic product exists. | The calculation depends on Markman's algebraic inputs. |
| [Integer transfer in Lean](../cycle-07.md) | Checks the Cycle 2 integer transfer in Lean. | The formal statements are integer calculations. |
| [Divisor products on two surface factors](../cycle-08.md) | Recovers both Weil directions by multiplying divisors from two surface factors. | The two-factor argument requires a decomposition. |
| [Deformed transfer in Lean](../cycle-09.md) | Checks the deformed transfer from Cycle 6 in Lean. | The formal statements are only the encoded arithmetic. |
| [Endomorphisms of a simple fourfold model](../cycle-10.md) | Finds a mixed period with a two-dimensional rational endomorphism algebra. | The calculation addresses the displayed rational period. |
| [Endomorphism equations in Lean](../cycle-11.md) | Checks the finite endomorphism equations in Lean. | The geometric identification of endomorphisms uses arguments outside Lean. |
| [The divisor-product span on a simple fourfold](../cycle-12.md) | Finds that products of divisors span one direction on the simple fourfold and miss both Weil directions. | The calculation tests only products of divisors. |
| [Divisor products in Lean](../cycle-13.md) | Checks the divisor-product arithmetic in Lean. | The formal check is confined to the encoded model. |
| [The sixfold transfer on the simple fourfold](../cycle-14.md) | Recovers both missing Weil directions on the simple model by the sixfold transfer. | Markman's result supplies the geometric source cycle. |
| [Simple-fourfold transfer in Lean](../cycle-15.md) | Checks eight finite claims about that transfer in Lean. | Cycle existence lies outside the formal statements. |
| [Projection onto the two Weil directions](../cycle-16.md) | Isolates both Weil directions using a polynomial in a field endomorphism. | The projection alone supplies no algebraic input class. |
| [Projector arithmetic in Lean](../cycle-17.md) | Checks the projector arithmetic in Lean. | The formal check supplies no cycle. |
| [The projected characteristic class](../cycle-18.md) | Projects the normalized characteristic class in Markman's genus-three construction. | Actual transport of a cycle is a geometric question. |
| [Characteristic-class projection in Lean](../cycle-19.md) | Checks six arithmetic claims about that projection in Lean. | The characteristic-class formula is cited. |
| [The two rational Hermitian frames](../cycle-20.md) | Identifies the source and target rational Hermitian forms and computes the scale and phase on the Weil generators. | The frame change supplies no geometric correspondence. |
| [Hermitian frame change in Lean](../cycle-21.md) | Checks the frame change in Lean. | The geometric realization of the frame change is outside Lean. |
| [Following the Weil classes along a marked path](../cycle-22.md) | Tracks both Weil directions along a marked path from the elliptic product to the sixfold over the simple fourfold. | The path does not construct a family of cycles. |
| [Marked-path arithmetic in Lean](../cycle-23.md) | Checks the path and the failing comparison in Lean. | The model alone gives no deformation theorem. |
| [Characteristic classes along the path](../cycle-24.md) | Checks the Hodge types of all seven degree slots in the normalized characteristic-class model. | A family of sheaves is still needed. |
| [Characteristic-class types in Lean](../cycle-25.md) | Checks the counts, types and midpoint coefficients in Lean. | The formal check tests types in the encoded model. |
| [The Fermat Jacobian period](../cycle-26.md) | Puts the Fermat quartic's Jacobian period in the rational frame using three elliptic quotients. | The required Fermat sheaf data remain open. |
| [Marked Jacobian period in Lean](../cycle-27.md) | Checks the marked-period arithmetic in Lean. | The Jacobian identification is cited. |
| [A path from the Fermat period](../cycle-28.md) | Joins the Fermat and elliptic-product periods by a path with minimum Gram entry eight ninths. | The path does not itself transport a cycle. |
| [Period-path arithmetic in Lean](../cycle-29.md) | Checks the graph matrix, the positivity inputs and both midpoints in Lean. | The sheaf deformation is outside the arithmetic. |

## Theta divisors

| Note | What it shows | Scope |
| --- | --- | --- |
| [Two order-five subgroups on the Fermat Jacobian](../cycle-30.md) | Constructs two order-five subgroups on the Fermat Jacobian with twenty-five distinct sums. | The finite labels do not settle their theta intersections. |
| [Five-torsion arithmetic in Lean](../cycle-31.md) | Checks the five-torsion grid, failing pairs and intersection-label counts in Lean. | The formal check covers the labels only. |
| [An elliptic restriction of four theta translates](../cycle-32.md) | Checks four theta translates along the cyclically aligned order-five point on the Fermat Jacobian. | The argument treats shifts along one cyclic subgroup. |
| [Theta restriction arithmetic in Lean](../cycle-33.md) | Checks the fixed-point, torsion and restriction-degree arithmetic in Lean. | The Jacobian geometry is outside Lean. |
| [The mixed theta intersection criterion](../cycle-35.md) | Specifies a written test for the mixed quadruple using three exact divisor-class comparisons. | The criterion leaves the mixed existence question open. |
| [Four theta translates on the Fermat quartic](../four-theta-translates-fermat-quartic.md) | Gives the restriction-degree argument for one orbit of four translates. | It checks one four-subset orbit and the first family in §9.1. The other geometric requirements remain. |
| [Symmetries of the marked Fermat theta translates](symmetries-of-the-marked-fermat-theta-translates.md) | Counts 286 classes of quadruples under holomorphic equivalence and 82 when field conjugation is allowed. | The count organizes the quadruple checks for this marking. The remaining intersections require separate tests. |

## Finite-field searches

| Note | What it shows | Scope |
| --- | --- | --- |
| [A finite norm screen for theta translates](../cycle-36.md) | Fixes the elliptic marking and checks an explicit nonempty control over a finite field. | The screen is a necessary test over the finite model. |
| [A finite witness in Lean](../cycle-37.md) | Checks six finite claims about the marking and explicit control in Lean. | The formal check tests the encoded marking and witness. |
| [Full-Jacobian comparisons for split support](../cycle-38.md) | Compares 46 split-support candidates in the full reduced Fermat Jacobian. | Nonsplit support and extension fields remain outside this search. |
| [Divisor-class comparison matrices in Lean](../cycle-39.md) | Checks the matrix ranks for the known common point, a switched shift and one mixed candidate in Lean. | The ranks apply only to the specified matrices. |
| [Conjugate pairs in the Fermat divisor search](../cycle-40.md) | Adds 63,840 conjugate pairs and checks all 124 surviving base-field candidates in the full Jacobian. | The completeness here concerns base-field classes on the reduced plane quartic. |
| [Conjugate-divisor arithmetic in Lean](../cycle-41.md) | Checks both point counts, the conjugate pair and a nonsplit control matrix in Lean. | The formal statements cover arithmetic, with point counts using the native evaluator. |
| [A triple intersection in characteristic 19](../cycle-42.md) | Finds six rational triple points for one Fermat reduction and accounts for the full length of six. | The computation treats one marking of the reduced curve. |
| [Tangent determinants in Lean](../cycle-43.md) | Checks the six tangent determinants and length arithmetic in Lean. | The finite search and geometry lie outside these declarations. |
| [Matching the six Fermat points to the specialized divisor equations](specialized-fermat-divisor-equations.md) | Replays the six points and matches the finite equations with the relative family. | The equations supply inputs to the separate complex comparison. |
| [A second mixed quadruple of Fermat theta translates](second-mixed-quadruple-of-fermat-theta-translates.md) | Tests a different fourth shift at the same six points and matches its specialization. | The geometric deduction and clean arithmetic replay passed independent AI review. |
| [All fourth shifts through six Fermat theta points](all-fourth-shifts-through-a-fermat-theta-triple.md) | Tests all 22 fourth shifts after one triple, finding 20 empty intersections and two exact witnesses. | The new conclusions concern the finite-field model at the chosen place. |
| [Two Fermat theta intersections at a second place above 19](two-fermat-theta-intersections-at-a-second-place.md) | Finds a common point for each of the two shifts at a distinct residue place and records one witness and one inconclusive test at the quarter-turn place. | The two successful configurations are related by inversion, and their complex status remains open. |

## What remains over the complex numbers

| Note | What it shows | Scope |
| --- | --- | --- |
| [The geometric obstacles that remain](../cycle-34.md) | Maps all 33 earlier cycles to the exact statements they support and the next missing step. | It is a map of missing arguments, with no new general claim. |
| [Specialization of the Fermat marking at 19](../cycle-45.md) | Finds a place above 19 where the prescribed complex marking reduces to the tested coordinates. | This note builds the relative comparison and identifies the place. |
| [A mixed theta intersection on the Fermat quartic](mixed-theta-translates-of-the-fermat-quartic.md) | For one specified choice of shifts on the Fermat quartic’s Jacobian, four translated copies of its theta divisor have no common point, as required for one configuration in Markman’s construction. | A limited literature search did not find this exact marked intersection. Its priority in the literature remains unresolved. |
| [Reading the Weil-class and Fermat quartic calculations](reading-the-weil-and-fermat-calculations.md) | Presents the claim, evidence and reading order proposed for the front page. | The candidate is awaiting independent review. |
| [Markman’s hypotheses for the marked Fermat Jacobian](markmans-hypotheses-on-the-fermat-jacobian.md) | Lists the verified and open requirements and accounts for all 82 fourfold symmetry classes. | The second family’s disjointness, the uniform intersection conditions and the passage to a sheaf remain open for this marking. |
| [The point-difference test for the second Fermat family](point-difference-test-for-the-second-fermat-family.md) | Locates the failure of the cyclic argument and finds no exact point differences for the four nonzero shifts in the chosen finite-field model. | The proper comparison for complex disjointness awaits independent review. |
| [A specialization test for disjoint Abel–Jacobi translates](specializing-point-differences-on-the-fermat-quartic.md) | Matches four residual sections to the relative point-difference incidence and checks a nonempty diagonal control. | The implication for the complex curve family awaits independent review. |
| [The dimension of all marked Fermat theta triples](uniform-finiteness-of-marked-theta-triples.md) | Covers all 16 triple classes in finite models, using the existing empty fourfold checks and the new collinear comparison. | The uniform complex conclusion awaits review of the matched specialization. |
| [From the marked Fermat Jacobian to Markman’s Weil classes](remaining-obligations-for-the-fermat-weil-construction.md) | States the fixed-marking obligations and the cited sheaf and deformation steps. | The general conjecture and the remaining fourfold comparisons are open. |
| [Lifting a quarter-turn theta witness modulo 361](quarter-turn-theta-lift-modulo-361.md) | Finds a rank jump from eight to nine in the lift equations for the known fourth-translate witness. | The calculation tests this residue point and this precision. |
