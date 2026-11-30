# Cycle 40 · Adding conjugate pairs to the Fermat search

We extended the finite-field model so a divisor could be made from two points that are exchanged by the field's symmetry. The known common point using such pairs passed, and the mixed search found no common point defined over the base field in any of the sixteen markings. This covers every effective degree-two divisor on the model quartic defined over the base field and leaves the complex intersection open.

## Which divisors enter the search

Use the same Fermat quartic, elliptic quotients and torsion markings as [Cycle 36](cycle-36.md). Write $`K=\mathbb F_{361}`$ and $`L=\mathbb F_{361^2}`$. The program constructs $`L`$ by adjoining a square root $`w`$ of the element encoded by 20 in $`K`$. With the encoding of Cycle 36 this element is $`1+i`$, which has no square root in $`K`$. An extension element $`a+bw`$ is encoded by the code of $`a`$ plus 361 times the code of $`b`$. The nontrivial automorphism over $`K`$ sends $`a+bw`$ to $`a-bw`$.

An effective degree-two divisor over $`K`$ is an unordered pair of rational points, with repetition allowed, or the divisor of a closed point of degree two. In the second case it splits over $`L`$ into a point and its distinct conjugate. The curve has a $`K`$-point, so a $`K`$-point of its degree-two Picard scheme is represented by a line bundle over $`K`$. Existence of a nonzero section descends to $`K`$ by base change for cohomology. These are all the possible effective representatives of a $`K`$-point of a translate of theta after shifting back to degree two. [Stacks Project, degrees on curves](https://stacks.math.columbia.edu/tag/0AYQ) · [Stacks Project, Picard scheme of a curve](https://stacks.math.columbia.edu/tag/0B9R)

The program counts the points in the affine chart $`Z=1`$ using fourth-power tables and adds the points in the chart $`Z=0`$, $`Y=1`$. It finds 128,156 points over $`L`$, of which 476 are fixed by conjugation. The remaining points give 63,840 unordered conjugate pairs. With the 113,526 split pairs from Cycle 36 this gives 177,366 effective degree-two divisors over $`K`$ and 174,100 distinct triples of elliptic norms.

## Controls and full comparisons

First replay the split control of [Cycle 38](cycle-38.md#run-the-known-nonempty-control). Then take the four pullback fibres in the first elliptic quotient above the base point encoded by `(25,179)` and its shifts by $`-a,-b,-a-b`$, using $`a=(5,5)`$ and $`b=(14,95)`$. Two fibres are conjugate pairs. For example, the two points of the fibre at the base minus $`b`$ are `(60287,224,1)` and `(76893,224,1)` in the extended encoding. The shared norm screen keeps the base, and all three full class comparisons have nullity one. The deliberately false claim of an empty control exits with status one.

For each conjugate pair, compute each elliptic norm by adding the image of a point to its conjugate on the elliptic curve. Then apply the repaired four-set screen of Cycle 36 to all 16 residual markings. For each surviving base divisor, use the full-Jacobian matrix test of Cycle 38. The vanishing matrices can now use horizontal lines defined over $`L`$, since some of the divisor points are defined there. The same local construction applies, and extending the field for the matrix leaves its rank unchanged.

| Mixed test | Comparisons | Equalities |
| --- | ---: | ---: |
| Shift $`P`$ | 124 | 16 |
| Shift $`Q`$ | 124 | 14 |
| Shift $`P+Q`$ | 124 | 12 |
| All three for the same base and marking | 124 | 0 |

The 124 surviving base norms each gave one actual base divisor and one partner at each shift. The 372 full class comparisons gave zero complete tuples. This is an exact search over the base field for the stated markings.

**What remains open.** A point whose smallest field of definition is $`\mathbb F_{361^d}`$ for any $`d>1`$ is outside this search. Its four effective representatives can have support over that field or its quadratic extension. In particular, using $`L`$ for the conjugate support of divisors defined over $`K`$ does not perform the search for all intersection points defined over $`L`$. The computation supplies no empty geometric special fibre, and the complex mixed intersection stays open.

Run [the conjugate-divisor search](weil_conjugate_divisors.py) with `python -B weil_conjugate_divisors.py`. Add `--claim-nonsplit-control-empty` to replay the rejected claim.
