# Cycle 26 · Placing the Fermat Jacobian in the marked frame

We tested whether the Jacobian of a specific curve could provide a starting period in our six-dimensional model. The Fermat quartic gave a period in the chosen coordinates, and reversing the first pair put the result outside the allowed period domain. The calculation identifies a rational period for a known case of the Hodge conjecture and leaves the choice and deformation of a specific sheaf to geometry.

## Obtain a rational period from a curve

Take the smooth plane quartic $`F:x^4+y^4+z^4=0`$ over $`\mathbb C`$. Its three nonidentity coordinate sign changes each have four fixed points, so their degree-two quotients have genus one. The quotient by the whole sign group is the conic obtained by squaring the three coordinates, so there is no common invariant degree-one cohomology. Each elliptic quotient therefore supplies a different two-dimensional rational summand of $`H^1(F,\mathbb Q)`$. Distinct sign characters are orthogonal for the alternating pairing, and the degree-two pullbacks multiply each elliptic cup pairing by two. Beauville identifies each quotient with the square elliptic curve $`\mathbb C/(\mathbb Z+i\mathbb Z)`$, after choosing its origin. [Beauville, Example 3](https://www.numdam.org/article/JEP_2014__1__101_0.pdf)

Write $`X=\mathrm{Jac}(F)`$. The canonical principal polarization of a Jacobian is given by the curve intersection form. Consequently, in the basis dual to the three pulled-back square elliptic cohomology pairs, the absolute value of the theta pairing in each block is $`1/2`$. Indeed the cohomological cup matrix has three alternating blocks of scale two, and the dual blocks have reciprocal scale. Multiplying the second basis vector in each dual pair by two normalizes the absolute pairing to one. Choose signs so each ordered dual pair has theta pairing $`+1`$ in Markman's convention. This is a rational symplectic basis. It comes from the elliptic quotient maps and uses no numerical period integration. [Jacobian polarization and intersection pairing, §§13–14](https://people.math.harvard.edu/~ctm/sem/home/notes/99/course.pdf#page=6) · [Markman, §§2.4 and 3.1](https://arxiv.org/html/2502.03415v2#S2.SS4)

## Put the period into the Cycle 20 frame

Use the source convention of [Cycle 20](cycle-20.md). The six dual basis vectors give six $`K=\mathbb Q(i)`$ basis vectors of the Weil-type structure on $`H^1(X\times\hat X,\mathbb Q)`$. For $`d=4`$ each Hermitian block is $`H_s=\begin{pmatrix}0&8i\\-8i&0\end{pmatrix}`$. The square elliptic action in the unscaled dual pair has off-diagonal entries of absolute value one. After changing the second vector by a factor of two, the absolute values in the upper and lower positions are $`2`$ and $`1/2`$. The signs are determined by Markman's requirement that the imaginary part of $`H_s(y,Iy)`$ be positive on a nonzero real vector $`y`$ in the pair. Thus the period block and its two eigenvectors in the indicated field embedding are

```math
I=\begin{pmatrix}0&-2\\1/2&0\end{pmatrix},\qquad
v_+=(2,-i),\qquad v_-=(2,i).
```

Here $`v_+`$ has eigenvalue $`i`$ and $`v_-`$ has eigenvalue $`-i`$. The real diagonal entries in $`-iH_s I`$ are $`4,16`$. The polarization and the identification of the dual Hodge structure in Markman's convention are the inputs to this sign choice. [Markman, Lemma 3.1.3 and §§3.2–4](https://arxiv.org/html/2502.03415v2#S3)

Let $`c_1,\ldots,c_6`$ be the columns of the matrix $`3C`$ from Cycle 20. The positive period plane in the target rational frame is spanned by the three columns $`2c_{2j-1}-ic_{2j}`$, for $`1\le j\le3`$. The complementary plane uses $`2c_{2j-1}+ic_{2j}`$. Their Gram matrices are $`288`$ times the identity and $`-288`$ times the identity, respectively, with all cross terms zero. In the ordered positive coordinate rows $`(1,2,5)`$, the projection of the positive plane in this basis has determinant $`5400`$. The first spanning column has third coordinate $`-6`$, so the Fermat period plane is different from the coordinate plane at the start of [Cycle 22](cycle-22.md).

## Failed candidates and the remaining geometry

**Failed period.** Reverse the period block on its first pair and leave the other two pairs alone. The proposed positive plane then has Gram diagonal $`(-288,288,288)`$. It has the same dimension and fails positivity, so it lies outside the polarized period domain.

**Failed curve for this construction.** Beauville's next example, the smooth genus-three hyperelliptic curve $`y^2=x(x^6+1)`$, also has Jacobian isogenous to the cube of the square elliptic curve. This makes it a useful comparison for the rational isogeny type. Its degree-two map to the line makes it hyperelliptic, which excludes it from the nonhyperelliptic hypothesis of the secant-sheaf argument used here. The Fermat quartic passes that curve-type requirement. The calculation has yet to exhibit order-five subgroups and translate data giving Markman's required intersections on this specific quartic. It also leaves the integral marking and any relative sheaf or cycle unspecified. [Beauville, Example 4](https://www.numdam.org/article/JEP_2014__1__101_0.pdf) · [Markman, §§9.1–9.3](https://arxiv.org/html/2502.03415v2#S9)

Run [the exact calculation](weil_jacobian_period.py) with `python -B weil_jacobian_period.py`. The option `--reflect-first` returns the failing period signature.
