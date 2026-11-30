# Cycle 20 · Matching the two Hermitian frames

We tested how to translate coordinates between Markman's Jacobian product and our sixfold product model. An explicit matrix matched the pairings and carried the two Weil generators over with a factor of known size and phase. This matches the two models as rational spaces with pairings, and moving a cycle between the underlying varieties still takes geometry.

## Fix the source and target

Work over $`K=\mathbb Q(i)`$ with the Hermitian form conjugate-linear in the first argument. In Markman's construction choose an ordered symplectic basis $`y_1,\ldots,y_6`$ of the dual first cohomology for the principal form $`\Theta`$, with pairing $`+1`$ on each consecutive odd-even pair. Markman's Lemma 3.1.3 makes $`(0,y_j)`$ a $`K`$-basis and gives its Gram matrix as $`d\sqrt{-d}`$ times that alternating matrix. With $`d=4`$, the source Gram matrix consists of three identical blocks
```math
J_8=\begin{pmatrix}0&8i\\-8i&0\end{pmatrix}.
```
For the [cycle 14](cycle-14.md) product, let $`e_1,\ldots,e_6`$ be the $`K`$-basis formed from the first real one-form of each coordinate pair. The target Gram matrix is $`D=\mathrm{diag}(1,1,-1,-3,1,-3)`$. [Markman, §3.1](https://arxiv.org/html/2502.03415v2#S3.SS1)

The columns of $`3C`$, in order, are
```math
\begin{aligned}
&3(e_1+e_3),\qquad 12i(e_1-e_3),\\
&3((1+i)e_2+e_5+e_4),\qquad 4i((1+i)e_2+e_5-e_4),\\
&3(-e_2+(1-i)e_5+e_6),\qquad 4i(-e_2+(1-i)e_5-e_6).
\end{aligned}
```
These satisfy $`C^*DC=\mathrm{diag}(J_8,J_8,J_8)`$, where $`C^*`$ is the conjugate transpose. The determinant of $`3C`$ is $`-124416i`$, so $`\det C=-512i/3`$. Its norm is $`262144/9`$, the ratio of the two Gram determinants. Replacing the first imaginary partner by the real partner of the same length preserves the determinant norm and fails the Gram check. Composing $`C`$ with a target isometry that multiplies $`e_1`$ by $`i`$ instead preserves the entire Gram matrix and changes $`\det C`$ to $`512/3`$. Thus the phase is a choice of frame.

## Weil generators and the transported columns

For each embedding, use the eigenvector with dual component $`y_j`$ in the source and the eigenvector with first real component $`e_j`$ in the target. On the source plus line these are $`(-2i\theta(y_j),y_j)`$ by Markman's §2.4. Their ordered wedge restricts on the dual factor to its volume class. Indeed, $`-\theta`$ is pullback by the principal polarization isomorphism, and its determinant in symplectic coordinates is one.

This also fixes the normalization against the generators used in [cycle 18](cycle-18.md). Under the cohomological map $`\phi'`$, the second pure spinor is first conjugated by $`\tau`$. Restricting after the addition map to the second factor therefore multiplies two inverse Chern exponentials, leaving the unit class. The shifted inverse Fourier transform sends that unit to the normalized point class by the formula in §6.3. Proposition 6.4.1 puts its degree-six image on the corresponding plus or minus line. Since restriction of the normalized wedge to the dual factor is the same point class, the two generators agree in this frame. [Markman, §2.4](https://arxiv.org/html/2502.03415v2#S2.SS4) · [Markman, §§6.1 and 6.3–6.4](https://arxiv.org/html/2502.03415v2#S6)

Taking top exterior powers multiplies the plus generator by $`\det C=-512i/3`$ and the minus generator by its conjugate. In the real-and-imaginary bases, this sends the first vector to $`512/3`$ times the second and the second to $`-512/3`$ times the first. Applying this map to the two columns in cycle 18 gives target-frame columns $`(0,-320/3)`$ and $`(-14080/3,-12480)`$, with determinant $`-4505600/9`$.

## What would carry a cycle

The preceding matrix relates rational frames. A direct isogeny between the two endpoint varieties cannot realize it. In the cycle 10 model the fourfold factor is simple. Any isogeny from the Jacobian product to the target would compose with the target projection to a surjection onto that factor. Each genus-three source factor maps trivially to the simple fourfold because its image is a connected abelian subvariety of dimension at most three. The same obstruction applies to an invertible rational map of the degree-one Hodge structures by the equivalence for abelian varieties and polarizable tori. [Cycle 10](cycle-10.md) · [Milne, §2, Theorem 2.9](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=20)

To identify the displayed coordinates with a transported cycle would require a marked family with the desired endpoint identifications and a relative cycle that specializes along it, or a geometric correspondence acting on the middle cohomology. Markman's semiregularity and algebraicity-locus argument already gives existence of algebraic representatives on the split sixfold. The calculation here supplies neither a relative cycle with the specified marking nor such a correspondence. [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)

Run [the exact calculation](weil_hermitian_frames.py) with `python -B weil_hermitian_frames.py`. The variant `python -B weil_hermitian_frames.py --use-real-partner` passes the norm check and fails on the first Gram pairing.
