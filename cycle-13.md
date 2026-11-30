# Cycle 13 · Lean checks the divisor-product calculation

We asked Lean to check which degree-four directions the divisors in our two models can reach. It checked the single direction and the two missing Weil directions in the simple model, and the fourteen-dimensional span containing both Weil directions in the product model. This verifies the arithmetic for these models, while the geometric facts used to interpret it come from the cited literature and the general Hodge conjecture remains open.

## What was checked

[WeilDivisorProducts.lean](WeilDivisorProducts.lean) starts with the encoded integer coefficient matrices of [cycle 12](cycle-12.md). It computes the equations for an alternating matrix $`F`$ to satisfy $`J^T F+FJ=0`$, working on the rational kernel of the constant part first. The constant part is a diagonal array of scaled quarter-turns with positive weights in these coordinates. Its square eliminates blocks between unequal weights. Each diagonal skew block leaves one parameter, and an off-diagonal block between equal weights leaves two parameters. The code builds these parameters and evaluates the remaining equations by integer elimination. It also checks that the listed divisor vectors belong to the kernels and have nonzero disjoint supports.

| Model | Parameters after the constant part | Remaining rank | Divisor kernel dimension |
| --- | --- | --- | --- |
| Simple fourfold | 4 | 3 | 1 |
| Cycle 8 product | 8 | 1 | 7 |

The file builds exterior forms from signed ordered tuples. In the simple model it checks that $`h^2,u,v`$ are nonzero and have pairwise disjoint support, that $`h^4`$ is $`72`$ times the lattice volume, and that $`h\wedge u=h\wedge v=0`$. The span of the simple divisor products is the single direction $`h^2`$.

For the product model the file checks a basis of fourteen forms with disjoint, nonempty supports. Two are volume forms, arising as rational multiples of products on the individual surfaces. The other twelve are actual products across the surfaces. The check places every product taken within a surface in its volume line. Products across the surfaces are included by construction. Finally, the check expands the two Cycle 8 formulas to place both Weil directions in this fourteen-dimensional span.

## Rerun, axiom list, and failed control

Run `lean WeilDivisorProducts.lean` with Lean 4.8.0. The exact axiom list is `[]` for each of `divisorDimensions`, `divisorBasisChecks`, `simpleProductsAndWeil`, and `productSpanCertificate`. An altered version demanding that the explicit product span list have length fifteen, in place of fourteen, is rejected.

The argument from the geometric period to the encoded coefficients, the interpretation of rational forms of type $`(1,1)`$ as divisor classes, and the equality of cup and cycle products are supplied in the text and cited. The Rosati identification of the rational divisor group and Markman’s algebraic existence result also lie outside the Lean statements. Lean checks the arithmetic on these inputs and the stated support tests. [Milne, §14, Proposition 14.2](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=67) · [Deligne, §2](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) · [Markman, §1.6](https://arxiv.org/html/2502.03415v2#S1.SS6)
