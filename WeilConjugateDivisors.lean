import Lean

/- Cycle 41. Point counts and an exact comparison for the conjugate-pair control. -/
namespace WeilConjugateDivisors

-- Encode r + si by r + 19s and a + bw by a + 361b, with w² = 1 + i.
def addBase (a b : Int) : Int :=
  (a % 19 + b % 19) % 19 + 19 * ((a / 19 + b / 19) % 19)

def negBase (a : Int) : Int :=
  (- (a % 19)) % 19 + 19 * ((- (a / 19)) % 19)

def mulBase (a b : Int) : Int :=
  let r := a % 19
  let s := a / 19
  let u := b % 19
  let v := b / 19
  (r * u - s * v) % 19 + 19 * ((r * v + s * u) % 19)

def addExt (a b : Int) : Int :=
  addBase (a % 361) (b % 361) + 361 * addBase (a / 361) (b / 361)

def negExt (a : Int) : Int :=
  negBase (a % 361) + 361 * negBase (a / 361)

def conjugate (a : Int) : Int := a % 361 + 361 * negBase (a / 361)

def mulExt (a b : Int) : Int :=
  let r := a % 361
  let s := a / 361
  let u := b % 361
  let v := b / 361
  addBase (mulBase r u) (mulBase 20 (mulBase s v)) +
    361 * addBase (mulBase r v) (mulBase s u)

def fourth (a : Int) : Int :=
  let square := mulExt a a
  mulExt square square

def pointCount (size : Nat) : Nat := Id.run do
  let mut fourthCounts := Array.mkArray size (0 : Nat)
  for a in [:size] do
    let index := (fourth (Int.ofNat a)).toNat
    fourthCounts := fourthCounts.set! index (fourthCounts.getD index 0 + 1)
  let mut total := fourthCounts.getD 18 0
  for x in [:size] do
    let target := negExt (addExt (fourth (Int.ofNat x)) 1)
    total := total + fourthCounts.getD target.toNat 0
  return total

set_option maxRecDepth 10000 in
theorem extensionParameter :
    (List.range 361).all (fun a => mulBase (Int.ofNat a) (Int.ofNat a) != 20) = true := by
  decide

theorem fermatPointCounts : pointCount 361 = 476 ∧ pointCount (361 * 361) = 128156 := by
  native_decide

theorem divisorCounts :
    (128156 - 476 : Nat) / 2 = 63840 ∧ 476 * 477 / 2 + 63840 = 177366 := by
  decide

def onAffineQuartic (x y : Int) : Bool := addExt (addExt (fourth x) (fourth y)) 1 == 0

theorem orbitWitness :
    conjugate 60287 = 76893 ∧ conjugate 76893 = 60287 ∧ conjugate 224 = 224 ∧
      60287 ≠ (76893 : Int) ∧ onAffineQuartic 60287 224 = true ∧
      onAffineQuartic 76893 224 = true := by
  decide

def takePivot (rows : List (List Int)) : Option (List Int × List (List Int)) :=
  match rows with
  | [] => none
  | row :: more =>
    if row.headD 0 != 0 then some (row, more)
    else (takePivot more).map (fun (pivot, rest) => (pivot, row :: rest))

def pivots : Nat → List (List Int) → Nat
  | 0, _ => 0
  | width + 1, rows =>
    match takePivot rows with
    | none => pivots width (rows.map (fun row => row.drop 1))
    | some (pivot, rest) =>
      let eliminate (row : List Int) :=
        List.zipWith
          (fun x y => addExt (mulExt (pivot.headD 0) x) (negExt (mulExt (row.headD 0) y)))
          (row.drop 1) (pivot.drop 1)
      1 + pivots width (rest.map eliminate)

def comparisonPoints : List (Int × Int) :=
  [(73, 0), (76, 285), (180, 114), (200, 114), (285, 285), (307, 0),
    (60287, 224), (76893, 224)]

def comparisonMatrix : List (List Int) :=
  comparisonPoints.map (fun (x, y) => [1, y, mulExt y y, x, mulExt x y, mulExt x x])

set_option maxRecDepth 10000 in
theorem conjugateControlRank : pivots 6 comparisonMatrix = 5 := by
  decide

#print axioms extensionParameter
#print axioms fermatPointCounts
#print axioms divisorCounts
#print axioms orbitWitness
#print axioms conjugateControlRank

end WeilConjugateDivisors
