# A second mixed quadruple of Fermat theta translates

We tested a different choice for the fourth shifted surface in a finite-field model of the Fermat Jacobian. It missed all six points where the first three surfaces meet, and the same test found a known common point when we repeated one of the original shifts. The calculation checks one more case in the model and identifies how it relates to the complex curve, where the new conclusion awaits independent review.

## 1. The fourth shift

Keep the first three theta translates at $`0,P,Q`$ from the [six-point computation](../cycle-42.md). Use $`S=2P+Q`$ for the fourth shift. In the marking $`xP+yQ\leftrightarrow(x,y)`$ modulo five, the set of labels is
```math
\{(0,0),(1,0),(0,1),(2,1)\}.
```
It is noncollinear. It also has no pairing of its four labels into two pairs with equal sums. That property is invariant under translation, so it is in a different orbit from the [previous mixed quadruple](mixed-theta-translates-of-the-fermat-quartic.md), whose opposite corners have equal sums. The cyclic example has collinear labels. These are three distinct translation orbits, leaving 503 of the 506 without a separate direct check.

## 2. The finite-field calculation

Use the same residue field $`\mathbb F_{19}[i]`$ and marking as before. The [six-point replay](specialized-fermat-divisor-equations.md) gives six distinct rational points, accounting for the full length of the first three translates. For each base divisor $`D_0`$, a fourth divisor would have to satisfy $`[D_0-D_S]=S`$. Its three quotient norms must therefore equal those of $`D_0`$ minus the quotient coordinates of $`S`$. The required class is rational. If it has a geometric effective representative of degree two, that divisor is unique on the nonhyperelliptic quartic and is defined over the residue field. The enumeration covers both pairs of rational points, allowing repeated points, and conjugate pairs over the quadratic extension. These are all effective divisors of degree two over the residue field.

| Fourth shift | Counts of divisors with the required norm at the six points |
| --- | --- |
| Repeated $`Q`$, with all six partner divisors already known | 1, 1, 2, 1, 1, 1 |
| $`2P+Q`$ | 0, 0, 0, 0, 0, 0 |

In the existing field encoding $`r+19s`$ for $`r+si`$, the three quotient coordinates of $`2P+Q`$ are $`(286,125),(95,240),(266,145)`$. The absence of each required norm rules out the corresponding class equality. The repeated-$`Q`$ control puts all six known partners through the same enumeration. The deliberately false assertion that its output is empty is rejected.

## 3. Comparison with the prescribed complex marking

The [place above 19](../cycle-45.md#the-marked-place) specializes both $`P`$ and $`Q`$ as prescribed, so it specializes their sum $`2P+Q`$ as well. Its three quotient coordinates in the preceding calculation are computed directly from the reductions of $`P`$ and $`Q`$. The program also recovers the six points, with multiplicity, in the pullbacks defining the new shift and evaluates them using the same three charts of the relative quotient maps.

Use the same smooth proper quartic over the valuation ring. In the product of eight copies of the curve, the equations $`[D_0-D_P]=P`$, $`[D_0-D_Q]=Q`$ and $`[D_0-D_S]=S`$ again pull back diagonals of the separated relative Picard scheme. They define a closed proper incidence over the ring with the new fourth translate in both fibres. This is the same specialization test with a different last equation. The finite output and the matching equations are recorded here. The complex deduction for this second mixed orbit is held for independent review, leaving 504 of the 506 orbits without a recorded complex conclusion from a direct check.

## Reproduce the calculation

The [fourth-shift calculation](../computations/check_second_mixed_quadruple.py) uses Python 3.10 or later and its standard library. The final command deliberately rejects the assertion that the repeated-$`Q`$ control has no partner.

~~~sh
python -B weil_theta_triple.py > theta-replay.txt
python -B computations/check_second_mixed_quadruple.py theta-replay.txt
python -B computations/check_second_mixed_quadruple.py theta-replay.txt --claim-control-empty
~~~
