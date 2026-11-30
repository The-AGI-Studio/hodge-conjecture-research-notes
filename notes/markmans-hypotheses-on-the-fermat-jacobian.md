# Markman’s hypotheses for the marked Fermat Jacobian

We compared the checks on this particular Jacobian with the conditions in Markman’s construction. The first family of curves passes its disjointness and vanishing checks, and two classes of fourfold intersections have recorded complex conclusions. The second family and the remaining intersections are still open for this marking, so these checks give no new case of the Hodge conjecture.

## Setup and status

Let $`F`$ be the complex Fermat quartic, $`J`$ its Jacobian and $`\Theta=W_2(F)`$ in $`\mathrm{Pic}^2(F)`$. For $`d=4`$, use the [specified marking](../four-theta-translates-fermat-quartic.md#the-marking) to form $`G_1=\langle P\rangle`$, $`G_2=\langle Q\rangle`$ and $`H=G_1+G_2`$. Fix a point $`p\in F`$. The first family consists of the five $`G_1`$-translates of $`C_p=\{[p+r]:r\in F\}`$; the second consists of the five $`G_2`$-translates of $`\Sigma_p=\{K_F-[p+r]:r\in F\}`$. By Riemann–Roch, $`\Sigma_p-C_p=K_F-2p-W_2(F)`$ is a common translate of $`\Theta`$ in the appropriate Picard torsor. As both subgroups are closed under negation, the 25 surfaces in §9.2 are indexed, after one common translation, by the shifts in $`H`$. [Markman, §9.1 and §9.2, footnote 23](https://arxiv.org/html/2502.03415v2#S9)

| Requirement | Status for this marking | Evidence |
| --- | --- | --- |
| §9.3, two cyclic subgroups of order five with trivial intersection | Checked | The first elliptic quotient sends $`P,Q`$ to the independent five-torsion points $`a,ia`$. [Subgroup calculation](../cycle-30.md) |
| §9.1, pairwise disjointness of the five first-family curves | Checked over the complex numbers | A nonzero multiple of $`P`$ cannot be a point difference. The cyclic symmetry restricts a putative difference to two fixed points, and their first elliptic quotient rules it out. [Disjointness argument](../four-theta-translates-fermat-quartic.md#where-this-calculation-enters-markmans-construction) |
| §9.1, pairwise disjointness of the five second-family curves | **Open** | This asks whether each $`kQ`$ for $`k=1,2,3,4`$ avoids the difference locus $`\{[q-r]:q,r\in F\}`$ on the complex Jacobian. |
| Assumption 9.1.1, the required vanishing of global sections for every degree-zero twist of the first-family ideal sheaf tensored with twice theta | Checked for the first family | The translates in (9.1.1) have empty intersection by the cyclic theta calculation. With first-family disjointness, Lemma 9.1.2 gives the stated vanishing. [Cyclic argument](../four-theta-translates-fermat-quartic.md#where-this-calculation-enters-markmans-construction) · [Markman, Assumption 9.1.1 and Lemma 9.1.2](https://arxiv.org/html/2502.03415v2#S9.SS1) |
| Assumption 9.2.1(1), empty intersections of every four distinct surfaces | Two recorded complex configurations; the uniform condition is open | The cyclic quartet $`\{0,P,2P,3P\}`$ and the mixed quartet $`\{0,P,Q,P+Q\}`$ have recorded complex arguments. [Cyclic case](../four-theta-translates-fermat-quartic.md#the-elliptic-curve-that-tests-the-intersection) · [Mixed case](mixed-theta-translates-of-the-fermat-quartic.md) |
| Assumption 9.2.1(1), zero-dimensional intersections of every three distinct surfaces | One finite-field model checked; the uniform complex condition is open | The triple $`\{0,P,Q\}`$ has six geometric points of length one in the selected model at 19. [Six-point calculation](../cycle-42.md) |
| Assumption 9.2.1(2), all 25 sums of translation parameters distinct | Checked | An equality of sums gives a relation between $`P`$ and $`Q`$. The subgroup calculation makes both coefficients vanish modulo five. [Subgroup calculation](../cycle-30.md) · [Markman, Assumption 9.2.1](https://arxiv.org/html/2502.03415v2#S9.SS2) |

## The count of remaining cases

The 25 labels give 506 quadruple classes and 92 triple classes up to common translation. The [calculated action](symmetries-of-the-marked-fermat-theta-translates.md), allowing conjugation of algebraic coefficients, gives 82 quadruple classes and 16 triple classes. Conjugation can move the place used in the finite calculation. The numbers below use the 82 classes to track complex obligations.

| Evidence for a quadruple class | Representatives |
| --- | ---: |
| Recorded complex emptiness | 2 |
| Empty at the selected place, with the complex conclusion held | 19 |
| Nonempty at the selected place, with the complex intersection open | 2 |
| Outside the recorded complex cases and the finite batch | 59 |

Thus 80 representatives lack a recorded complex conclusion. Of the 22 representatives in the [finite batch](all-fourth-shifts-through-a-fermat-theta-triple.md), one already has a recorded complex conclusion, 19 have only an empty special intersection, and two have an explicit special point. The separate cyclic case is outside that batch. The two special points may occur only on reduction.

Markman’s Lemma 9.3.1 gives suitable subgroups for a generic curve by degeneration. The fixed Fermat marking still has the open conditions above. Constructing the relevant semiregular secant sheaf and following its deformation for this marking are separate steps. [Markman, §9.3, Lemmas 9.3.1 and 9.3.11](https://arxiv.org/html/2502.03415v2#S9.SS3)

## Reproduce the class count

Use the JSON output of the [fourth-shift computation](all-fourth-shifts-through-a-fermat-theta-triple.md#reproduce-the-comparison) and the [scope-count calculation](../computations/check_fermat_scope_counts.py). The last command deliberately promotes the second mixed finite result to complex evidence and is rejected. The program counts classes against the listed evidence. The geometric arguments are in the linked notes.

~~~sh
python -B computations/check_fermat_scope_counts.py fourth-shifts.json
python -B computations/check_fermat_scope_counts.py fourth-shifts.json --count-finite-only-as-complex
~~~
