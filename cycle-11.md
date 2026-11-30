# Cycle 11 · Lean checks the endomorphism ranks

We asked Lean to check the two equation systems used to tell whether the fourfold models split. It found two free directions in the mixed model and twelve in the earlier product model. This checks the finite linear algebra used to analyze these models, while the existence of algebraic representatives for the Weil classes remains an input from Markman’s work and the general conjecture remains open.

## The reduction and the checks

[WeilEndomorphismRanks.lean](WeilEndomorphismRanks.lean) takes the exact integer coefficient matrices in [cycle 10](cycle-10.md) as its inputs. It checks both constant diagonal matrices. Each scalar coefficient acts on the corresponding real block by the planar quarter-turn $`R`$.

If two constant diagonal weights are $`a,b`$, their block $`X`$ must satisfy $`XbR=aRX`$. Squaring the two actions shows that $`a^2\ne b^2`$ forces $`X=0`$. Equal nonzero weights leave the two-dimensional space of blocks commuting with $`R`$. Opposite nonzero weights leave the two-dimensional space of blocks anticommuting with $`R`$. In each case the two entries in the first column determine the others. This is the block reduction used before the finite computation.

The program constructs the surviving block parameters, builds the remaining commutator rows for every nonconstant coefficient, and eliminates over the integers without division. For pivot $`p\ne 0`$ and coefficient $`b`$ in its column, the remaining row is replaced by $`p`$ times that row minus $`b`$ times the pivot row. This preserves the rational rank contribution of the remaining columns after counting the pivot.

| System | Parameters after the constant equation | Remaining rank | Total rank on 64 entries | Nullity |
| --- | --- | --- | --- | --- |
| Mixed fourfold model | 8 | 6 | 62 | 2 |
| Decomposable control | 16 | 4 | 52 | 12 |

Subtract the remaining rank from the parameter count to get the nullity. Subtract the nullity from 64 to get the full rank. This gives an independent elimination route to the counts checked in Python on the unreduced systems.

## Rerun and failed control

Run `lean WeilEndomorphismRanks.lean` in this directory with Lean 4.8.0. The file checks five named theorems with no axiom dependencies. In a disposable copy, change the total rank of the decomposable control from 52 to 62 in `totalRanksAndNullities`. Lean rejects the modified statement.

For these encoded integer matrices, Lean evaluates the block parameterization and elimination and returns the displayed counts. The argument that the parameterization captures the full rational kernel and that this elimination computes its rank is given in the text. The passage from the geometric period to these matrices and the deduction of simplicity are outside the Lean statements. Markman’s work supplies the separate geometric result that the Weil classes on the fourfold have algebraic representatives, via the split sixfold. Lean does not check that geometric result. [Markman, ICM §11.5](https://arxiv.org/html/2509.23403v2#S11.SS5)
