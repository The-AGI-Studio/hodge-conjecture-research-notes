# Cycle 16 · Isolating the two Weil directions

We tested whether a map on the sixfold model could separate its two Weil directions from classes made by multiplying divisors. The map kept both directions and removed two nonzero divisor products, while a simpler map let one product through. This calculation shows how to isolate the two directions in the model, and obtaining algebraic cycles with those directions still depends on the underlying geometry.

## Compute the projector

Use the sixfold $`Z=A\times B`$ from [cycle 14](cycle-14.md) and let $`T`$ be pullback on degree-six cohomology by the endomorphism $`1+2i`$ in the quadratic action. On degree one the two embeddings have eigenvalues $`1+2i`$ and $`1-2i`$, each with multiplicity six. Cohomology is the exterior algebra on degree one. The sector with $`k`$ factors from the first embedding has eigenvalue and multiplicity

```math
\mu_k=(1+2i)^k(1-2i)^{6-k},\qquad m_k=\binom{6}{k}\binom{6}{6-k}.
```

The Weil plane is the rational space corresponding to the two pure sectors, $`k=0,6`$. [Van Geemen, §3.3](https://sites.unimi.it/vangeemen/cime.pdf) · [Voisin, §2.2](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/Exp1248-Voisin.pdf)

| First-embedding count | Eigenvalue | Multiplicity | Projector output |
| --- | --- | --- | --- |
| 0, 6 | $`117\mp44i`$ | 1 each | 1 |
| 1, 5 | $`-35\pm120i`$ | 36 each | 0 |
| 2, 4 | $`-75\mp100i`$ | 225 each | 0 |
| 3 | $`125`$ | 400 | 0 |

The signs in each pair correspond to the order of the counts. The five middle eigenvalues are the roots of $`Q`$. To recover either pure eigenvector unchanged, use the following polynomial in $`T`$.

```math
Q(X)=(X-125)(X^2+150X+15625)(X^2+70X+15625),
\qquad
P(T)=\frac{(609029-9881T)Q(T)}{57000000000000000}.
```

Evaluating the numerator at each pure eigenvalue gives the denominator, and all five other evaluations give zero. The eigenbasis thus gives an idempotent of rank two in dimension 924. The code also applies the polynomial to the actual rational lattice forms, using the exterior pullbacks of the powers of the degree-one map.

## Controls and geometric scope

The first control is the cube of the total polarization. It is nonzero and has three factors from each embedding. The second is the product of the square of the fourfold polarization and the first graph difference on the auxiliary surface. It is nonzero and lies in the sum of the sectors with counts two and four. The exact calculation sends both products to zero and fixes each rational Weil generator.

The endomorphism $`i`$ alone has coincident eigenvalues on counts zero, two, four and six. Its minus-one projector still fixes both Weil generators and kills the polarization cube, but leaves the whole mixed divisor product unchanged. Its rank is 452 because it retains both mixed sectors of dimension 225 as well as the two pure directions. The stronger control exposes that failure.

Markman uses algebraic correspondences from the quadratic-field action in the proof of Theorem 1.5.1. Here the graph of the specified endomorphism, with the convention for pullback, and its powers realize the polynomial on degree six. Applying it to an algebraic cycle can isolate that cycle's Weil component. Producing a source cycle with a nonzero component still uses geometric input, and this computation neither constructs that cycle nor identifies a representative on the chosen model. [Markman, §9.3](https://arxiv.org/html/2502.03415v2#S9.SS3)

Run [the Python calculation](weil_sixfold_projector.py) with `python -B weil_sixfold_projector.py`. Run the failed attempt with `python -B weil_sixfold_projector.py --use-i`. The latter fails on the nonzero mixed control.
