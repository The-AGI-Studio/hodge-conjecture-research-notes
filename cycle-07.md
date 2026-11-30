# Cycle 7 · Lean checks the integer transfer calculation

We asked Lean to check the arithmetic behind the sixfold transfer in a model built from integer coefficients. The graph-divisor calculation recovered both directions, and the ordinary product polarization recovered neither. This is a machine-checked integer computation on a known case, and the general Hodge conjecture remains open.

## What the file checks

[WeilTransfer.lean](WeilTransfer.lean) models the auxiliary surface from [cycle 2](cycle-02.md) using four ordered one-forms $`a,b,c,d`$. It builds the two graph-divisor differences and the product polarization from wedges of those one-forms. The pairing is the coefficient of $`a\wedge b\wedge c\wedge d`$ in the wedge of two degree-two forms. The signs come from that order.

For the two pairings $`(p,q)`$, the file forms the same transfer matrix as the Python computation.

```math
\begin{pmatrix}p&q\\-q&p\end{pmatrix}
```

The rank function uses the minor criterion for a two by two integer matrix over the rationals. A nonzero determinant gives rank two. The zero matrix has rank zero. All remaining cases have rank one.

| Auxiliary divisor | Pairings | Determinant | Rank |
| --- | --- | --- | --- |
| First graph-divisor difference | $`(-2,0)`$ | 4 | 2 |
| Second graph-divisor difference | $`(0,-2)`$ | 4 | 2 |
| Product polarization | $`(0,0)`$ | 0 | 0 |

## Run the check

Run `lean WeilTransfer.lean` from this directory with Lean 4.8.0. The file uses Lean’s core library and `decide`. Lean checks the stated equalities and prints that each named theorem has no axiom dependencies.

The negative control is the claim that the product polarization has rank two. The file checks its negation. Replacing the first graph-rank assertion with `(transfer productPolarization).rank = 2` makes the same command reject the false statement. The model starts with specified lattice forms. The facts that identify these forms with divisor classes and supply algebraic cycle representatives on the sixfold are the geometric input discussed in cycle 2.
