# Cycle 42 · A finite triple intersection in one Fermat reduction

We asked whether the first three shifted surfaces in one finite-field model meet in finitely many points. The calculation found six separate points, all defined over the base field, and the length calculation leaves no room for points over larger fields in that marking. The fourth shift missed all six in this model, while the intersection over the complex numbers still requires a check of the reduction.

## Model and tangent test

Use the first two translates $`\Theta`$ and $`\Theta+P`$ and the third translate $`\Theta+Q`$ over $`K=\mathbb F_{361}`$, with $`a=(5,5)`$ in the encoding and marking of [Cycles 36 and 40](cycle-36.md). Each point of theta corresponds to an effective divisor of degree two on the reduced plane quartic $`F`$. Over the algebraic closure, $`F`$ is canonically embedded as a smooth plane quartic, so it is nonhyperelliptic. Each effective degree-two class has a unique divisor and the degree-two Abel map is a closed immersion. Its translated tangent plane has as normal the canonical form vanishing on that divisor, by the differential of the Abel map and duality. In plane coordinates this normal is the line through the divisor's two distinct support points or the tangent line at a doubled point. [Stacks Project, plane curves](https://stacks.math.columbia.edu/tag/0BYA) · [Milne, Jacobian varieties, §5](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=107)

For any geometric point of the first pair, write its two effective divisors as $`D_0,D_P`$, so $`[D_0-D_P]=P`$. The pair would fail transversality exactly when they have the same normal line. There are two possibilities.

1. **Shared support.** Subtract a common point. The resulting difference of two distinct geometric points is $`P`$. Such an ordered pair is unique if it exists, because equality of two differences gives linearly equivalent effective divisors of degree two. Nonhyperellipticity makes those divisors equal, and a nonzero difference then forces the ordered pairs to be equal. Since $`P`$ is defined over $`K`$, uniqueness would force both points to be defined over $`K`$. The computation finds three norm-compatible ordered pairs of rational points and rejects all three by the [full class test](cycle-38.md#use-an-exact-comparison).
2. **Disjoint support.** The common line would cut $`D_0+D_P`$, a canonical divisor. Thus $`2[D_0]=[K_F]+P`$, where $`K_F`$ denotes the canonical class. The line $`X=73Z`$ in the field encoding meets $`F`$ four times at $`H=(73,0,1)`$, and $`[2H]+[3]P`$ is a rational solution to the doubling equation. All other solutions differ by a point of the Jacobian killed by two. These points are all rational here. The elliptic curve in [Cycle 36](cycle-36.md) has 400 rational points, so its Frobenius has trace $`-38`$ and degree $`361`$. The degree formula gives degree zero for Frobenius plus multiplication by 19, hence Frobenius is multiplication by $`-19`$. The isogeny to the product of three such elliptic curves is defined over $`K`$, so the Jacobian has the same scalar Frobenius. It fixes the two-torsion. Therefore every tangency in this second case would be rational. [Sutherland, Hasse’s theorem and the degree formula](https://math.mit.edu/classes/18.783/2015/LectureNotes8.pdf#page=1)

The rational divisor enumeration from [Cycle 40](cycle-40.md) gives 5,481 ordered pairs with the required norm difference. Three have the same normal line. All three fail the full class test. With the two cases above, this gives the smoothness check for the first pair over the algebraic closure. As a failing comparison, the two distinct control divisors with coordinates `((60,0,1),(73,0,1))` and `((60,0,1),(307,0,1))` have the same line $`Y=0`$. The script rejects the assertion that they have distinct normals.

## Length and the fourth translate

The first two theta divisors are distinct because the theta line bundle gives a principal polarization and $`P\ne 0`$. They are ample. Over the algebraic closure the intersection is connected by the Koszul resolution and ample-line-bundle vanishing for an abelian variety. In detail, the negative line bundles of the two divisors and their sum have vanishing cohomology below degree three by Serre duality. The resolution gives only constant global functions on their intersection. Together with smoothness this gives an integral curve. [Milne, the canonical polarization](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=114) · [Mumford’s vanishing theorem, as stated by Ngô](https://www.math.uchicago.edu/~ngo/Shimura.pdf#page=13)

The class of the base divisor `((0,73,1),(322,22,1))` lies on this curve, with partner `((171,325,1),(285,15,1))` for $`P`$. Its required $`Q`$-partner norm is absent from the rational divisor index. Any geometric representative of that rational class would descend, by the Picard and cohomology argument of Cycle 40. Thus the third translate does not contain the curve, and cuts a finite scheme of length $`\Theta^3=3!=6`$. This uses the degree of a principal polarization and the degree of its restricted divisor on the curve. [Milne, Exercise 6.12](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=114) · [Stacks Project, degree of an effective divisor](https://stacks.math.columbia.edu/tag/0AYY)

Of 131 base norms surviving the three-set screen, the exact class comparisons return the following six distinct base divisors. All three tangent normals are independent at each listed triple point. The encoded nonzero determinants use the field convention of Cycle 40.

| Base divisor coordinates | Determinant of the three normals |
| --- | ---: |
| `((3,160,1),(93,333,1))` | 212 |
| `((32578,101578,1),(104778,35876,1))` | 39 |
| `((15,15,1),(15,15,1))` | 349 |
| `((160,57,1),(304,217,1))` | 308 |
| `((39713,26563,1),(97473,111037,1))` | 250 |
| `((21545,77875,1),(116127,59825,1))` | 112 |

These six rational points use the entire length. In general each remaining closed point of degree $`d`$ would consume at least $`d`$ units of length. The remaining length here is zero, so the fourth translate can be checked at those six points over $`K`$ for this marking. None of the six has the norm of a possible partner for $`P+Q`$.

**Scope.** This is a computation and a geometric interpretation for one residual marking. The finite output does not identify a place where the specified complex marking reduces to this one. To infer complex emptiness from an empty geometric special fibre, one needs a proper relative intersection over a suitable good-reduction valuation ring and the matching specialized shifts. Then a generic geometric point, after extension to a field over which it is defined, would specialize to a geometric point of the special fibre. A nonempty special fibre by itself would allow points arising only upon reduction. No conclusion about the complex mixed intersection or other markings is claimed here. [Stacks Project, valuative criterion](https://stacks.math.columbia.edu/tag/0BX5)

Run [the triple-intersection computation](weil_theta_triple.py) with `python -B weil_theta_triple.py`. Add `--claim-control-transverse` for the rejected control.
