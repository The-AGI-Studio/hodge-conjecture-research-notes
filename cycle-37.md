# Cycle 37 · Checking the finite witness in Lean

We asked Lean to check the coordinates behind the nonempty control from the previous cycle. Lean accepted six exact statements and rejected a version that matched the four point pairs to the wrong positions. This checks the control arithmetic in the finite-field model and leaves the mixed intersection over the complex numbers open.

## What Lean checked

The file encodes an element $`r+si`$ of $`\mathbb F_{19}[i]`$ as $`r+19s`$, using residues from $`0`$ to $`18`$. Its table records the same four pairs of quartic points as [Cycle 36](cycle-36.md).

| Lean theorem | Statement checked | Axioms |
| --- | --- | --- |
| `fieldScalars` | The encodings satisfy $`i^2=-1`$, $`\eta^2=i`$ and $`(1+i)^4=-4`$. | `[]` |
| `divisionPolynomialCoefficients` | Multiplying the coefficient lists of the proposed factors gives the same seven coefficients as the encoded fifth-division recurrence. | `[]` |
| `controlBasis` | The two points lie on the elliptic curve, the second is the specified rotate of the first, both are killed by five, and their grid contains 25 distinct elements. The first coordinate satisfies the marking polynomial in the finite field. | `[]` |
| `witnessCurvePoints` | Each of the four pairs consists of two distinct points of the quartic interchanged by the first sign change. | `[]` |
| `witnessImages` | In the listed order, the two points of each pair map to the required elliptic point under the encoded quotient formula. | `[]` |
| `finiteCountInputs` | The unordered-pair count with repetitions from 476 points is 113,526, and $`3\cdot2=1`$ modulo five. | `[]` |

Run [the Lean file](WeilMixedTheta.lean) with Lean 4.8.0.

```sh
lean WeilMixedTheta.lean
```

Lean prints the axiom dependencies for each statement. For the failing control, change the right-hand side of `witnessImages` from `requiredFibres.map (fun pt => (pt, pt))` to `(requiredFibres.reverse).map (fun pt => (pt, pt))`. Lean rejected the resulting assertion with exit code 1.

The finite-field formulas, divisor pullback and the complex marking are interpreted using the geometry in Cycle 36. The Lean file evaluates the specific coordinates and arithmetic. It leaves the geometric quotient construction, the real-period identification and the full enumeration of mixed candidates to the preceding cycle. Neither the control nor the finite search determines whether the mixed intersection is empty over the complex numbers.
