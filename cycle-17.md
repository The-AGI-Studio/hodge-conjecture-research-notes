# Cycle 17 · Lean checks the sixfold projector

We asked Lean to check the arithmetic behind the map that separates two Weil directions in our sixfold model. It accepted six checks and rejected the claim that the simpler map keeps only those two directions. This checks exact arithmetic in a model, and the existence of algebraic cycles with those directions remains a geometric question addressed for this case by Markman's work.

## What the file checks

[The Lean file](SixfoldWeilProjector.lean) represents each Gaussian integer by two integers. It builds the seven eigenvalues by multiplication in those pairs, obtains the sector sizes from the sixth row of Pascal's triangle, and evaluates the numerator of the projector from [cycle 16](cycle-16.md) on each eigenvalue.

With denominator $`D=57000000000000000`$, the numerator values in sector order are $`(D,0,0,0,0,0,D)`$. Each value satisfies the scaled idempotence equation $`N^2=DN`$. The sector sizes are $`(1,36,225,400,225,36,1)`$ and sum to 924. Counting only the sectors with value $`D`$ gives rank 2. The $`i`$-only variant keeps four sectors with sizes 1, 225, 225 and 1, so its rank is 452.

The Lean file checks the integer calculations on sector values. The eigenspace decomposition of the cohomology, its identification with these sectors, and the use of graphs as algebraic correspondences are cited in cycle 16. Applying the polynomial directly in the lattice basis to the two Weil generators and two divisor-product controls is a separate exact Python check. Neither program constructs a starting algebraic cycle. [Markman, §9.3](https://arxiv.org/html/2502.03415v2#S9.SS3)

## Rerun and failed control

Run `lean SixfoldWeilProjector.lean` from this directory with Lean 4.8.0. All six theorems use `decide`, and `#print axioms` returns the empty axiom list `[]` for each. In a disposable copy, changing the rank of the $`i`$-only operator from 452 to 2 makes Lean exit with code 1 and report that the proposition is false.
