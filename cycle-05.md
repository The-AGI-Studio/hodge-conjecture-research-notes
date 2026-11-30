# Cycle 5 · Replacing the first failed graph divisor

30 November 2026. Conjecture for a construction and an exact computation on one rational example.

**Working conjecture for the explicit replacement.** On a rational fibre of the variation in [cycle 4](cycle-04.md), a field-linear isogeny back to the elliptic product should supply replacement divisor factors by pullback. After normalization, their intersections should recover both fixed degree-four Weil classes. In particular the replacement of $`T_{13}`$ should include a mixed class involving the third and fourth factors. The cycle sought on this fibre is a rational combination of intersections of two pullbacks of divisor classes.

## Test at the parameter one quarter

Use the integral map $`f=13G^{-1}`$ from the deformed torus to the original product. It maps the period lattice to itself and satisfies $`fJ_t=J_0f`$. Its determinant is nonzero. The two complex tori are polarizable, and the integral lattice map induces a holomorphic homomorphism with finite kernel. [Milne’s equivalence](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=20) between polarizable complex tori and complex abelian varieties makes this an algebraic isogeny. Pull back each original graph-divisor difference along $`f`$ and divide its cohomology class by $`169`$.

For the first failed class the exact formula is

```math
\frac{f^*T_{13}}{169}
=\frac{19}{13}T_{13}
+\frac{24}{13}(a_3\wedge a_4-b_3\wedge b_4).
```

Here $`a_j,b_j`$ are the real period one-forms of cycle 1. The extra term changes the cohomology class of the divisor factor. All **four** transported factors have type $`(1,1)`$. Substituting the integral pullbacks in the two product expressions recovers $`28561`$ times each original degree-four Weil direction. Dividing by $`13^4=28561`$ recovers both original classes.

**Failed control.** Keeping only the term proportional to $`T_{13}`$ leaves a nonzero type residual. Rescaling the old graph divisor cannot replace the missing mixed term. The two normalized codimension-two outputs agree exactly with the fixed Weil directions when the full factors are used.

Run `python -B weil_transport.py`. This is a calculation on an isogenous copy of the elliptic product. Its geometric input is an explicit isogeny. The next question is what construction survives on a fibre where no such isogeny to the original product exists.
