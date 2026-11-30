# All fourth shifts through six Fermat theta points

We tested every possible fourth shifted surface after fixing three surfaces in a finite-field model of the Fermat Jacobian. Twenty of the 22 choices missed all six common points, and two met the same point. This gives exact answers in the model and leaves the new intersections over the complex numbers open.

## 1. The fixed triple

Use the Fermat quartic over $`\mathbb F_{361}`$ with the prescribed reduction of the marking. The first three translates are $`\Theta`$, $`\Theta+P`$ and $`\Theta+Q`$. The [six-point calculation](../cycle-42.md) accounts for all six geometric points of their intersection, each of length one. Its [equation replay](specialized-fermat-divisor-equations.md) verifies the two class equalities at each of the six. Every fourth intersection must therefore occur at one of these points, even over an extension of the residue field.

Write $`H=\langle P,Q\rangle`$ and label $`xP+yQ`$ by $`(x,y)`$ modulo five. Removing the three shifts already in the triple leaves 22 possible fourth shifts. For a base divisor $`D_0`$ in the triple, the fourth condition at $`S`$ asks for an effective divisor $`D_S`$ of degree two with $`[D_0-D_S]=S`$.

## 2. Searching for the fourth partner

Every required class is defined over the residue field. A smooth plane quartic is nonhyperelliptic, so an effective degree-two class has a unique effective representative, and a geometric representative of a rational class is rational. The [divisor index](../cycle-40.md) enumerates all 177,366 such divisors, including pairs of rational points with repetition and 63,840 conjugate pairs. The three elliptic norms reduce the number of candidates. For every survivor the [full class comparison](../cycle-38.md#use-an-exact-comparison) checks linear equivalence of the two degree-eight divisors obtained by adding the marked pullback fibres.

The table gives every shift that has a norm candidate. The other 15 shifts have no norm candidate at any of the six triple points.

| Fourth shift | Number of norm candidates across the six points | Exact partners |
| --- | ---: | ---: |
| $`2Q`$ | 2 | 1 |
| $`3Q`$ | 1 | 0 |
| $`2P`$ | 2 | 0 |
| $`2P+2Q`$ | 1 | 0 |
| $`2P+4Q`$ | 1 | 0 |
| $`4P`$ | 1 | 1 |
| $`4P+2Q`$ | 1 | 0 |

Each of the two nonempty intersections occurs at the third triple point, represented by the doubled point with encoded coordinates $`(15,15,1)`$. The matching fourth divisors are twice $`(18,14,1)`$ for $`2Q`$ and twice $`(346,23,1)`$ for $`4P`$. The encoding sends $`r+si`$ to $`r+19s`$. Both witnesses pass the class equality in the full Jacobian.

The control repeats $`Q`$ as the fourth shift. The same code finds norm counts $`1,1,2,1,1,1`$ and exactly one partner at each point. Each partner agrees with the known $`Q`$-divisor from the triple. The false assertion that the control has no partners is rejected.

## 3. Coverage and scope

The 22 choices belong to 22 different translation classes and to 22 different classes under the [larger symmetry action](symmetries-of-the-marked-fermat-theta-translates.md) used in the count of 82. This batch tests 22 classes at the chosen place, leaving 60 outside the batch. The earlier reviewed $`P+Q`$ mixed case is included in the 22. The cyclic case lies outside the batch.

These are results for the fixed finite-field marking. The two nonempty special intersections may include points that occur only on reduction, and each new complex conclusion from the finite computations remains held.

## Reproduce the comparison

Run the [six-point enumeration](../weil_theta_triple.py) and the [all-shifts comparison](../computations/check_all_fourth_theta_shifts.py) from the repository root using Python 3.10 or later. The final command must exit with the false emptiness diagnostic after finding the six control partners.

~~~sh
python -B weil_theta_triple.py > theta-replay.txt
python -B computations/check_all_fourth_theta_shifts.py theta-replay.txt --json-output fourth-shifts.json
python -B computations/check_all_fourth_theta_shifts.py theta-replay.txt --claim-control-empty
~~~
