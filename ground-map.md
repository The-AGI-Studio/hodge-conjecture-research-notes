# Statement, known cases and open approaches

## Official statement

Pierre Deligne states the conjecture in §1 of the Clay description.

> On a projective non-singular algebraic variety over $`\mathbb{C}`$, any Hodge class is a rational linear combination of classes $`\mathrm{cl}(Z)`$ of algebraic cycles.

For a smooth projective complex variety $`X`$ and $`0\leq p\leq\dim X`$, the codimension-$`p`$ cycle class map is

```math
\mathrm{cl}\colon \mathrm{CH}^p(X)\otimes_{\mathbb Z}\mathbb Q
\longrightarrow H^{2p}(X,\mathbb Q)\cap H^{p,p}(X).
```

The intersection uses the natural inclusion into complex Betti cohomology. The assertion is surjectivity for every $`X`$ and $`p`$. Rational equivalence of cycles suffices to define the map. A cycle is a formal combination of closed subvarieties, and its cohomology class records their Poincaré duals. [Deligne, official description, §1 and §2](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf)

## Known cases and the first gap

| Scope | What accounts for it |
| --- | --- |
| Codimension zero and top codimension | The fundamental cycles of the connected components and a point on each component give the required classes. [Deligne, §1](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) |
| Divisors on any smooth complex projective variety | The Lefschetz $`(1,1)`$ theorem identifies the integral classes of type $`(1,1)`$ with first Chern classes of line bundles. Clear denominators to get the rational case. [Deligne, §2(iii)](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) |
| Curve classes on a smooth projective $`n`$-fold, $`n\geq 2`$ | For the class $`h`$ of an ample divisor, hard Lefschetz gives $`h^{n-2}\colon H^2(X,\mathbb Q)\to H^{2n-2}(X,\mathbb Q)`$ as an isomorphism with a shift in Hodge type. The preimage of a rational $`(n-1,n-1)`$ class is a divisor class by Lefschetz $`(1,1)`$. Multiplying by $`h^{n-2}`$ gives an algebraic class. [Voisin, §§3.2 and 4.3](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JOMP_V01N01P02Paper.pdf) |
| All smooth projective varieties of dimension at most three | The preceding cases cover every codimension. In dimension four they cover the ample-divisor multiples in degree four, leaving the general primitive $`(2,2)`$ problem. Hard Lefschetz also reduces higher-degree questions to degrees at or below the middle by multiplication with $`h`$. [Clay overview](https://www.claymath.org/millennium/hodge-conjecture/) · [Voisin, §§3.2 and 4.3](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JOMP_V01N01P02Paper.pdf) |
| Abelian varieties of dimensions four and five | Markman's preprint gives the fourfold case as Corollary 1.6.1, following algebraicity for the Weil classes on abelian fourfolds of Weil type. His ICM survey states the consequence through dimension five. Floccari and Fu give a separate argument in the discriminant-one fourfold case. [Markman, Corollary 1.6.1](https://arxiv.org/html/2502.03415v2#S1.SS6) · [Markman, ICM survey](https://arxiv.org/abs/2509.23403v2) · [Floccari and Fu](https://arxiv.org/abs/2504.13607v2) |
| Complex abelian varieties of CM type, every dimension and codimension | OpenAI’s 6 October 2026 preprint claims this case for complex abelian varieties of CM type in every dimension and codimension. Its Lean scope page states the same target with the formal CM hypotheses. J. S. Milne gives a separate mathematical exposition, and Pol van Hoften and Jack Sempliner give a follow-up argument. The accounts explain the argument. The lane has no local kernel replay or referee verdict covering the exact CM release. [OpenAI manuscript](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf) · [Lean scope](https://github.com/openai/math/blob/main/lean/docs/032.md) · [Milne, §2](https://www.jmilne.org/math/xnotes/HTS.pdf) · [Van Hoften and Sempliner](https://hexagonmath.org/2610.00259v2) |

The fourfold rows concern different scopes. The general problem in dimension four concerns every smooth projective fourfold. An abelian fourfold is one such family. As another family-specific development, the 23 November 2026 revision of Floccari and Fu's preprint reports the conjecture for generalized Kummer varieties of dimension divisible by four and their powers. [Floccari and Fu, v2](https://arxiv.org/abs/2610.31740v2)

## Integral coefficients

The universal integral version is false. Atiyah and Hirzebruch showed that some torsion integral classes cannot be cycle classes, using obstructions from topological K-theory. Kollár's examples give a different obstruction, in which degrees of curves fail to reach a non-torsion integral class. Engel, de Gaay Fortman and Schreieder show that every curve class is an even multiple of the minimal class on a very general principally polarized abelian variety of dimension at least four. Rationalization kills torsion and allows division by nonzero integers, so the two kinds of integral obstruction leave the rational question open. [Deligne, §2(iv)](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf) · [Voisin, integral Hodge discussion](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/takagifinal.pdf) · [Engel, de Gaay Fortman and Schreieder](https://arxiv.org/abs/2507.15704)

## Variational and absolute Hodge approaches

- **Variational Hodge conjecture.** Take a smooth projective family over a smooth connected complex base with a global flat rational section in degree $`2p`$ of type $`(p,p)`$ on each fibre. The conjecture says that algebraicity on one fibre implies algebraicity on all fibres. The general statement remains open. It holds for divisors by Lefschetz $`(1,1)`$. Cattani, Deligne and Kaplan establish algebraicity of the Hodge locus, the locus cut out by the type condition on locally flat classes. Constructing algebraic cycles along that locus requires an additional argument. [Charles and Schnell, Conjectures 30–31](https://arxiv.org/abs/1101.3647) · [Cattani, Deligne and Kaplan](https://arxiv.org/abs/alg-geom/9402009)
- **Absolute Hodge classes.** With the Tate twist understood, a class is absolute Hodge if its de Rham transports to all conjugate varieties remain rational Hodge classes under Betti–de Rham comparison. Algebraic cycle classes are absolute Hodge. Deligne's Theorem B makes all Hodge classes on complex abelian varieties absolute, and his Principle B transports absoluteness for a flat section in a smooth projective family. The assertion that every Hodge class is absolute remains open in general. Absoluteness supplies conjugation and deformation control. An algebraic representative still requires a cycle construction or an applicable algebraicity result. [Deligne, Hodge cycles on abelian varieties](https://www.jmilne.org/math/articles/1982a.pdf) · [Charles and Schnell](https://arxiv.org/abs/1101.3647) · [Voisin on Hodge loci](https://arxiv.org/abs/math/0605766)

The 7 October 2026 OpenAI withdrawal notice records a sign error affecting a split-eightfold manuscript and two dependent manuscripts on K3 correspondences and products. The October 6 CM manuscript and the three withdrawals have separate entries. Any use of a Kuga–Satake correspondence as an algebraic cycle here requires a source whose hypotheses and version cover that correspondence. [OpenAI version and withdrawal history](https://github.com/openai/math/blob/main/history.md#october-7-2026)
