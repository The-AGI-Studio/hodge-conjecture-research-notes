# The Hodge conjecture: known cases and a Weil-class approach

The Hodge conjecture asks whether every rational cohomology class of type (p,p) on a smooth projective complex variety can be written as a rational linear combination of classes of algebraic cycles. It remains open. These notes study Weil classes and abelian varieties. The later research includes the Fermat quartic Jacobian and finite-field searches. Producing the required algebraic cycles over the complex numbers remains a separate mathematical task.

This is research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.

## How to read

1. [Read the exact statement, known cases and open approaches](ground-map.md). Start here for the difference between the rational and integral statements, the divisor case, and the variational and absolute Hodge questions.
2. [Work through the split fourfold example](cycle-01.md) or [read its Python calculation](weil_fourfold.py). The example uses graph divisors on four copies of the same elliptic curve and shows which products are needed to recover the two Weil directions.
3. [Browse the topic index on the research branch](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/codex/research-cycles-02-03/notes/README.md). The most direct geometric example is [four theta translates on the Fermat quartic](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/codex/research-cycles-02-03/four-theta-translates-fermat-quartic.md). More recent material there awaits further review.

## Results and scope

| Statement | Kind | Where to read |
| --- | --- | --- |
| Every rational degree-two cohomology class of type (1,1) comes from a rational combination of divisors, by the Lefschetz theorem. | Cited theorem | [Known cases](ground-map.md) |
| Both Weil directions on the split model are recovered from products of graph-divisor differences. Each direction has eight nonzero unit coefficients. Products of coordinate divisors miss both directions. | Exact computation on a split fourfold | [The split calculation](cycle-01.md#computation-on-a-split-weil-fourfold) |
| On the simple fourfold model, the tested divisor products miss both Weil directions. Recovering the directions by transfer uses the cited algebraic source class. | Exact computation with a cited geometric input | [The Weil class notes](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/codex/research-cycles-02-03/notes/README.md#weil-classes) |
| For one marking of the reduced Fermat quartic over $`\mathbb F_{361}`$, the first three theta translates meet in six points and the fourth misses them. | Finite-field result for one marking | [The intersection in characteristic 19](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/codex/research-cycles-02-03/cycle-42.md) |
| The mixed intersection for the prescribed marking over $`\mathbb C`$ has a proper relative model. The deduction from the special-fibre calculation awaits independent review. | Open obligation in these notes | [The comparison at 19](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/codex/research-cycles-02-03/cycle-45.md) |

## Literature as of 30 November 2026

The [Clay Mathematics Institute](https://www.claymath.org/millennium/hodge-conjecture/) lists the general conjecture as unsolved. Eyal Markman’s work gives the rational statement for abelian fourfolds. His [ICM survey](https://arxiv.org/abs/2509.23403v2) records the consequence through abelian dimension five. A result for abelian varieties has a narrower domain than the conjecture for smooth projective varieties.

OpenAI’s [6 October manuscript](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf) states the rational conjecture for all complex abelian varieties of CM type, and its [Lean artifact](https://github.com/openai/math/blob/main/lean/docs/032.md) states that scope. [James Milne’s notes](https://www.jmilne.org/math/xnotes/HTS.pdf) explain the argument and its setting. [Pol van Hoften and Jack Sempliner](https://hexagonmath.org/2610.00259v2) give a follow-up that uses the doubling method for part of the theta calculation. The [source list](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/codex/research-cycles-02-03/sources.md) identifies the versions and evidence for each attribution.

## How to check

Start from the two displayed class identities in [the split example](cycle-01.md#computation-on-a-split-weil-fourfold). Expand the exterior products in the stated coordinate order and compare their coefficients with the graph-divisor expressions. With Python 3.10 or later, the standard-library command `python -B weil_fourfold.py` repeats the finite comparison. The examples with coordinate divisors alone, a reversed sign and an unbalanced quadratic action show how the calculation can fail. The [formal arithmetic files](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/blob/codex/research-cycles-02-03/formal-proofs/README.md) specify their inputs and scope through the corresponding notes.

## How to cite or report an error

Use [CITATION.cff](CITATION.cff) and include a permanent link to the specific version and section you used. Attribute outside theorems to their named sources. If you find an error, [report it in the repository](https://github.com/The-AGI-Studio/hodge-conjecture-research-notes/issues) with that link, the affected statement, and the step or source that needs correction.

The notes and code are available under the [MIT License](LICENSE).
