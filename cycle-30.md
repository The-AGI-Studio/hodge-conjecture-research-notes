# Cycle 30 · Two order-five subgroups on the Fermat Jacobian

We tested whether two proposed groups of five points on the Fermat Jacobian met the finite conditions for the construction. The chosen groups produced twenty-five distinct sums, while the failing pairs produced either repeated sums or a collapsed elliptic projection. This supplies candidate points for a known case of the Hodge conjecture, and the required geometric intersections on the Fermat Jacobian still need checking.

## Lift explicit elliptic points to the Jacobian

Let $`F`$ be the Fermat quartic and $`X=\mathrm{Jac}(F)`$. For $`j=1,2,3`$, let $`f_j:F\to E_j`$ be the quotient by the sign change of coordinate $`j`$. Use the square elliptic markings from [Cycle 26](cycle-26.md), and write $`a_j,b_j`$ for the classes of $`1/5,i/5`$ on $`E_j`$. These are the two basis elements of its five-torsion. [Beauville, Example 3](https://www.numdam.org/article/JEP_2014__1__101_0.pdf)

Define $`\Phi=(f_{1*},f_{2*},f_{3*})`$ by the norms on degree-zero line bundles and $`\Psi=\sum_j f_j^*`$ on the elliptic product. Each diagonal composite $`f_{j*}f_j^*`$ is multiplication by two, since the quotient map has degree two. Each off-diagonal composite vanishes. The involution for $`E_j`$ fixes the norm to $`E_j`$ and acts by minus one on the other two elliptic summands from the sign characters in Cycle 26. Thus an off-diagonal homomorphism equals its negative. Its image is connected and killed by two, so the image is zero. Consequently $`\Phi\Psi=[2]`$ on the product. The inverse to $`\Phi`$ on five-torsion is $`[3]\Psi`$, since $`2\cdot3=1`$ modulo five and the two five-torsion groups have the same order $`5^6`$. [Stacks Project, norm for a finite locally free morphism](https://stacks.math.columbia.edu/tag/0BD2)

Set
```math
P=[3]\Psi(a_1,a_2,a_3),
\qquad
Q=[3]\Psi(b_1,2b_2,3b_3),
\qquad
G_1=\langle P\rangle,\quad G_2=\langle Q\rangle.
```

Both are groups of order five. Write $`h_{r,s}=rP+sQ`$ for $`r,s`$ modulo five and $`H=G_1+G_2`$. On the $`j`$-th elliptic factor the two generator columns have determinant $`1`$, $`2`$ or $`3`$ modulo five. The calculation enumerates twenty-five distinct $`h_{r,s}`$, and each elliptic projection is injective on these twenty-five points. The groups intersect only at zero. Choosing $`Q=2P`$ instead leaves two generators of order five with only five distinct sums. A second comparison replaces the third component of $`\Phi(Q)`$ by $`2a_3`$. It still gives twenty-five distinct sums, but its third elliptic projection has only five points.

Trivial intersection gives the distinct-sum condition of Markman's Assumption 9.2.1(2). The finite check also gives twenty-five distinct pairs $`(x-y,x+y)`$ for $`x\in G_1`$, $`y\in G_2`$. The polarization identification on the second factor turns these into the projected translation group in his sixfold. Injectivity of the elliptic projections matches the pattern used in Markman's degeneration to an elliptic chain. The smooth Fermat theta divisor still requires its own intersection calculation. [Markman, Assumption 9.2.1 and Lemmas 9.3.1 and 9.3.3](https://arxiv.org/html/2502.03415v2#S9)

## List the geometric checks still open

Fix a theta divisor $`\Theta`$ on the actual $`X`$, using one common translation to identify the degree-two Picard variety with $`X`$. Markman rewrites the surfaces in Assumption 9.2.1(1) as the translates $`\Theta+h_{r,s}`$, up to a common translation. The following list specifies the outstanding conditions for this pair.

| Objects | Required result | Instances |
| --- | --- | --- |
| The intersection of $`\Theta+h`$ for any three distinct $`h\in H`$ | Zero-dimensional | 2300 triples, or 92 representatives under simultaneous translation |
| The intersection of $`\Theta+h`$ for any four distinct $`h\in H`$ | Empty | 12650 quadruples, or 506 representatives under simultaneous translation |
| Two different Abel–Jacobi curve translates within each cyclic orbit | Disjoint | Test differences $`P,2P`$ for the first orbit and $`Q,2Q`$ for the second, up to translation and reversal |

A nonzero translation on $`H`$ has order five and cannot stabilize a subset of three or four elements. This is why every orbit in the first two rows has size twenty-five. The script lists the exact representatives as pairs $`(r,s)`$ by translating an element of each subset to zero and taking the lexicographically first result. For the separate sufficient condition (9.1.1) for the vanishing in Assumption 9.1.1, the pair sums of distinct labels in a cyclic orbit run over all five possible labels, up to a common translate and orientation. Thus the corresponding five-fold theta intersections for $`G_1`$ and $`G_2`$ are empty if the quadruple checks pass. This leaves the curve-disjointness checks as a separate requirement. [Markman, §§9.1–9.3](https://arxiv.org/html/2502.03415v2#S9)

Run [the finite calculation](weil_fermat_torsion.py) with `python -B weil_fermat_torsion.py`. Use `--list-intersections` to output the 598 label sets. The failing runs use `--pair dependent` and `--pair collapsed-projection`. The code enumerates labels. It evaluates no theta divisor or curve intersection.
