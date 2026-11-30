# Hodge conjecture research notes

The Hodge conjecture asks whether every rational cohomology class of type $`(p,p)`$ on a smooth projective complex variety comes from a rational linear combination of algebraic cycles. This is research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## Status on 30 November 2026

The general rational Hodge conjecture remains open. Clay lists it as unsolved, and the recent literature checked for this cycle yields no verified general resolution. Important special cases have moved. Eyal Markman's work covers abelian fourfolds, and his ICM survey records the consequence through abelian dimension five. OpenAI posted a claim for all complex abelian varieties of CM type and a Lean artifact with that scope. James Milne independently sketches the argument in his November notes. Pol van Hoften and Jack Sempliner present a follow-up proof that reworks parts of the argument, including the theta calculation via the doubling method. We compared the October 6 theorem statement, the posted Lean scope and the two mathematical accounts. A local Lean replay and a line-by-line referee verdict for the CM preprint remain unverified in this cycle. The CM case concerns a specific class of abelian varieties. [Clay status](https://www.claymath.org/millennium/hodge-conjecture/) · [Markman, ICM survey](https://arxiv.org/abs/2509.23403v2) · [CM manuscript](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf) · [Lean scope](https://github.com/openai/math/blob/main/lean/docs/032.md) · [Milne's exposition](https://www.jmilne.org/math/xnotes/HTS.pdf) · [Van Hoften and Sempliner](https://hexagonmath.org/2610.00259v2)

- [Running summary of the research cycles](cycle-summary.md)
- [Statement, known cases and open approaches](ground-map.md)
- [Cycle 1, ranked research directions and the split fourfold calculation](cycle-01.md)
- [Exact calculation in Python](weil_fourfold.py)
- [Cycle 2, the sixfold-to-fourfold transfer](cycle-02.md)
- [Cycle 3, the transfer on a non-split fourfold](cycle-03.md)
- [Cycle 4, graph-divisor classes under deformation](cycle-04.md)
- [Cycle 5, replacing the first failed graph divisor](cycle-05.md)
- [Cycle 6, the transfer outside the original isogeny class](cycle-06.md)
- [Cycle 7, the machine-checked integer transfer](cycle-07.md)
- [Cycle 8, direct products on two surfaces](cycle-08.md)
- [Cycle 9, the machine-checked deformed transfer](cycle-09.md)
- [Cycle 10, endomorphisms of a simple fourfold model](cycle-10.md)
- [Cycle 11, the machine-checked endomorphism ranks](cycle-11.md)
- [Cycle 12, what products of divisors can reach](cycle-12.md)
- [Cycle 13, the machine-checked divisor-product calculation](cycle-13.md)
- [Cycle 14, the sixfold transfer on the simple fourfold](cycle-14.md)
- [Cycle 15, the machine-checked simple-fourfold transfer](cycle-15.md)
- [Cycle 16, isolating the two Weil directions](cycle-16.md)
- [Cycle 17, the machine-checked sixfold projector](cycle-17.md)
- [Cycle 18, projecting the characteristic class](cycle-18.md)
- [Cycle 19, the machine-checked characteristic-class calculation](cycle-19.md)
- [Cycle 20, matching the two Hermitian frames](cycle-20.md)
- [Cycle 21, the machine-checked Hermitian frame change](cycle-21.md)
- [Cycle 22, following both Weil classes through a deformation](cycle-22.md)
- [Cycle 23, the machine-checked marked path arithmetic](cycle-23.md)
- [Cycle 24, the other characteristic classes along the path](cycle-24.md)
- [Cycle 25, the machine-checked characteristic-class arithmetic](cycle-25.md)
- [Cycle 26, placing the Fermat Jacobian in the marked frame](cycle-26.md)
- [Cycle 27, the machine-checked Jacobian period arithmetic](cycle-27.md)
- [Cycle 28, connecting the Fermat and elliptic-product periods](cycle-28.md)
- [Cycle 29, the machine-checked period path arithmetic](cycle-29.md)
- [Cycle 30, two order-five subgroups on the Fermat Jacobian](cycle-30.md)
- [Cycle 31, the machine-checked five-torsion arithmetic](cycle-31.md)
- [Cycle 32 · Four theta translates on the Fermat Jacobian](cycle-32.md)
- [Cycle 33 · Checking the theta-intersection arithmetic in Lean](cycle-33.md)
- [Sources and version checks](sources.md)

Published mathematics is attributed to its source. The lane labels its own work as a conjecture, heuristic, computation or failed attempt until a proof assistant accepts it against stated definitions and an independent reviewer has tried to break it. The code and notes are available under the [MIT License](LICENSE).
