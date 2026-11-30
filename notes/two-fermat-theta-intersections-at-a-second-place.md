# Two Fermat theta intersections at a second place above 19

We retested the two fourth shifts that had a common point in the first finite-field model of the Fermat Jacobian. At a distinct place above 19, both shifts again meet the same one of six triple points. The two configurations are related by inversion on the reduced Jacobian, and the new checks leave the complex intersections open.

## 1. A second place of the prescribed marking

Use the [integral presentation of the marked field](../cycle-45.md#the-marked-place), with the selected complex coordinates $`x_a,y_a`$ satisfying $`H(x_a)=0`$ and $`y_a^2=x_a^3-x_a`$. Keep $`\eta=16+3i`$ in $`\mathbb F_{19}[i]`$ and send $`(x_a,y_a)`$ to $`(5,14)`$ instead of $`(5,5)`$. Both equations hold. The derivative $`H'(5)`$ is 15 and the Jacobian determinant $`H'(5)\cdot 2\cdot14`$ is 2 modulo 19. The invertible determinant again gives a discrete valuation ring at this point. The two residue maps agree on the cyclotomic base, whose image already generates the residue field, and differ on the height. They therefore have different kernels. [Stacks Project, Lemma 29.37.15(8)](https://stacks.math.columbia.edu/tag/02GU)

Write $`P_2,Q_2`$ for the shifts at this second place. The new elliptic point is the negative of the original residual point, so both shifts are the negatives of the earlier residual shifts. The CM companion has encoded coordinates $`(14,266)`$ in the convention $`r+19s`$ for $`r+si`$. The involution $`D\mapsto K_F-D`$ on degree-two classes preserves $`\Theta`$ by Riemann–Roch and takes every translate with shift $`T`$ to the one with shift $`-T`$. Thus the two special-fibre configurations are isomorphic.

## 2. The two exact witnesses

We also ran the [full class test](../cycle-38.md#use-an-exact-comparison) at the second place. It produced no point difference equal to $`P_2`$ and no exact tangency among the three equal-normal candidates. It found a point on the first pair outside the third translate and six distinct triple points with normal determinants $`308,349,250,39,212,112`$. These are the checks used in the [geometric length-six argument](../cycle-42.md#length-and-the-fourth-translate). In this case inversion also transports the already known length and transversality.

Both shifts have a common point at the second member of this enumeration. Using encoded affine projective coordinates, its base divisor is
```math
(34,357,1)+(357,34,1).
```
For $`2Q_2`$ there are two candidates at that point by the three quotient norms. Exactly one passes the full class test, the divisor $`(93,192,1)+(302,173,1)`$. For $`4P_2`$ the only candidate passes and is $`(69,131,1)+(264,316,1)`$. The other five triple points have no partner in either test. Repeating $`Q_2`$ as the fourth shift finds exactly one known partner at each of the six points by the same code.

## 3. A marking where the test did not finish

The quarter-turn choice $`(14,95)`$ is also a verified place, with nonzero encoded Jacobian determinant 38. There the rational search found one triple point and one exact tangency for the first pair. The $`4P`$ shift meets that point: its base pair is $`(50909,86287,1)+(86287,50909,1)`$ and the matching fourth pair is $`(19823,100165,1)+(118015,37351,1)`$ in the [quadratic-extension encoding](../cycle-40.md). Each pair is defined over the residue field as a divisor. The $`2Q`$ shift misses the one rational triple point found. The smooth-pair and six-point test cannot certify geometric exhaustion at this place, so the $`2Q`$ intersection there is inconclusive.

The nonempty special fibres at the first two places exhibit residue-field points. Properness would carry a point in the geometric generic fibre to any chosen special fibre after extending the valuation ring as needed. A special point can lie entirely over the closed point, and inversion relates the two successful witness calculations here. Neither calculation decides whether a point persists over the complex numbers. [Stacks Project, valuative criterion for properness](https://stacks.math.columbia.edu/tag/0BX5)

## Reproduce the comparison

The [second-place calculation](../computations/check_second_fermat_place.py) uses Python 3.10 or later. The second command rejects the false assertion that the repeated-shift control has no partners. The third rejects a height that fails the elliptic equation. The fourth records the quarter-turn witness for the second shift and rejects the claim of exhausting that triple.

~~~sh
python -B computations/check_second_fermat_place.py
python -B computations/check_second_fermat_place.py --claim-control-empty
python -B computations/check_second_fermat_place.py --wrong-height
python -B computations/check_second_fermat_place.py --quarter-turn
~~~
