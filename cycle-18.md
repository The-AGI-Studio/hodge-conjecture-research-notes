# Cycle 18 · Projecting Markman's characteristic class

We tested whether the characteristic class from Markman's genus-three construction supplies two directions in a model of the sixfold calculation. Its projection and one translate gave two independent directions, while the polarization cube gave zero. The calculation checks coefficients in Markman's known case and leaves the deformation and transfer of an actual cycle to his geometric argument.

## The input in Markman's basis

Set $`d=4`$, so $`\sqrt{-d}=2i`$ and the field is $`\mathbb Q(i)`$. Markman's Theorem 1.4.1 constructs the reflexive sheaf $`\mathcal E`$ on the product of the genus-three Jacobian and its dual. Write $`\lambda_{+},\lambda_{-}`$ for the two pure spinors and $`\phi'`$ for the cohomological isomorphism in §6.4. Lemma 8.3.1 expands the tensor before applying $`\phi'`$. Its two pure squares each have coefficient $`(d+1)/(4d)=5/16`$. Computing the coefficients from the spinors gives

```math
a=\frac12-\frac{i}{4},\qquad b=\frac12+\frac{i}{4},\qquad
ab=\frac{5}{16},\quad a^2=\frac{3}{16}-\frac{i}{4},\quad b^2=\frac{3}{16}+\frac{i}{4}.
```

The two sheaf inputs have the same even Chern character by Lemma 8.2.1 and because inversion and translation preserve those even cohomology classes. This makes the tensor expansion from Lemma 8.3.1 applicable to Theorem 1.4.1. The latter identifies the dual of the transformed object with $`\mathcal E[-2]`$. The even shift contributes sign $`+1`$, and dualizing a normalized characteristic class changes the sign of its degree-six term. [Markman, Theorem 1.4.1](https://arxiv.org/html/2502.03415v2#S1.SS4) · [Markman, Lemma 8.2.1](https://arxiv.org/html/2502.03415v2#S8.SS2) · [Markman, Lemma 8.3.1](https://arxiv.org/html/2502.03415v2#S8.SS3)

## Track the projection through normalization

Let $`w_{+},w_{-}`$ be the degree-six images of the two pure squares under $`\phi'`$, ordered so that $`1+2i`$ acts on the first line by $`117+44i`$ in degree six. Proposition 6.4.1 puts these images on the two conjugate Weil lines and places their full images in filtration degree at least six. The normalizing exponential therefore leaves their degree-six coefficients unchanged.

The mixed tensors have trivial character for the stabilizer of the two spinor lines. Proposition 6.1.2 identifies the two actions by conjugation with multiplication by a Chern exponential. Lemma 6.2.6 gives invariance of the remaining degree-two normalization class, which is a multiple of the polarization by Lemma 2.2.7. Thus the mixed terms retain the trivial character under the graded action, with their degree-six part on the polarization-cube line. The [cycle 16](cycle-16.md) polynomial fixes the pure lines and kills that cube, giving

```math
P\kappa_3(\mathcal E)=-\frac{5}{16}(w_{+}+w_{-}).
```

The coefficient of the polarization cube is immaterial to this calculation. The basis is defined on Markman's Jacobian product. Its normalization supplies no coordinate identification with the lattice basis of the simple fourfold in cycle 14. [Markman, Proposition 6.1.2 and Lemma 6.2.6](https://arxiv.org/html/2502.03415v2#S6) · [Markman, Proposition 6.4.1](https://arxiv.org/html/2502.03415v2#S6.SS4)

## One translate gives the second direction

Use the rational basis $`u=(w_{+}+w_{-})/2`$ and $`v=(w_{+}-w_{-})/(2i)`$. On this plane the pullback $`T`$ by $`1+2i`$ sends $`u`$ to $`117u-44v`$. For $`p=P\kappa_3(\mathcal E)`$, the columns for $`p,Tp`$ in this basis are

```math
\begin{pmatrix}
-5/8 & -585/8 \\
0 & 55/2
\end{pmatrix},
\qquad
\det=-275/16.
```

Both directions are therefore present before any transfer. Using the polarization cube alone gives the zero pair and determinant zero. The computation takes Markman's description of the characteristic class and its filtration as inputs and stops at the Jacobian product.

Run [the exact calculation](weil_characteristic_projection.py) with `python -B weil_characteristic_projection.py`. The failing run is `python -B weil_characteristic_projection.py --use-polarization-cube`.
