/- Exact rank checks on the two integer coefficient systems from Cycle 10. -/
namespace WeilEndomorphismRanks

-- Scalar four-by-four matrices. Each entry multiplies a planar quarter-turn.
-- The constant coefficient comes first for each model.
def mixed : List (List (List Int)) := [
  [[7, 0, 0, 0], [0, 1055, 0, 0], [0, 0, -71, 0], [0, 0, 0, -991]],
  [[0, 0, -12, 0], [0, 0, 0, 0], [12, 0, 0, 0], [0, 0, 0, 0]],
  [[0, 0, 0, 0], [0, 0, -192, 0], [0, 192, 0, 0], [0, 0, 0, 0]],
  [[0, 32, 0, 0], [32, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
  [[0, 0, 0, 0], [0, 0, 0, -792], [0, 0, 0, 0], [0, 264, 0, 0]],
  [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
  [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, -144], [0, 0, -48, 0]],
  [[0, 0, 0, -24], [0, 0, 0, 0], [0, 0, 0, 0], [8, 0, 0, 0]]
]
def product : List (List (List Int)) := [
  [[73, 0, 0, 0], [0, 25, 0, 0], [0, 0, -25, 0], [0, 0, 0, -73]],
  [[0, 0, 0, -84], [0, 0, 0, 0], [0, 0, 0, 0], [28, 0, 0, 0]]
]

abbrev Matrix := List (List Int)

def entry (matrix : Matrix) (i j : Nat) : Int :=
  (matrix.getD i []).getD j 0

def diagonal (values : List Int) : Matrix :=
  (List.range 4).map (fun i =>
    (List.range 4).map (fun j => if i = j then values.getD i 0 else 0))

def mixedDiagonal : List Int := [7, 1055, -71, -991]
def productDiagonal : List Int := [73, 25, -25, -73]

theorem constantCoefficients :
    mixed.headD [] = diagonal mixedDiagonal ∧ product.headD [] = diagonal productDiagonal := by
  decide

structure Parameter where
  row : Nat
  col : Nat
  sameSign : Bool
  diagonalEntry : Bool

-- A surviving block has two parameters. Equal weights give matrices
-- commuting with the quarter-turn, and opposite weights give anticommuting ones.
def parameters (weights : List Int) : List Parameter :=
  (List.range 4).foldr (fun i rest =>
    (List.range 4).foldr (fun j terms =>
      let a := weights.getD i 0
      let b := weights.getD j 0
      if a = b ∨ a = -b then
        ⟨i, j, decide (a = b), true⟩ :: ⟨i, j, decide (a = b), false⟩ :: terms
      else terms) rest) []

def basis (p : Parameter) (r c : Nat) : Int :=
  if p.diagonalEntry then
    if r = c then
      if r = 0 ∨ p.sameSign then 1 else -1
    else 0
  else if r = c then 0
  else if r = 0 ∧ p.sameSign then -1 else 1

def timesRotation (p : Parameter) (r c : Nat) : Int :=
  if c = 0 then basis p r 1 else -(basis p r 0)

def rotationTimes (p : Parameter) (r c : Nat) : Int :=
  if r = 0 then -(basis p 1 c) else basis p 0 c

-- Coefficient of one endomorphism parameter in the selected commutator entry.
def commutatorEntry (m : Matrix) (p : Parameter) (i j : Nat) : Int :=
  let row := i / 2
  let col := j / 2
  let r := i % 2
  let c := j % 2
  let right := if p.row = row then entry m p.col col * timesRotation p r c else 0
  let left := if p.col = col then entry m row p.row * rotationTimes p r c else 0
  right - left

def equations (matrix : Matrix) (vars : List Parameter) : Matrix :=
  (List.range 8).foldr (fun i rest =>
    (List.range 8).foldr (fun j rows =>
      let row := vars.map (fun p => commutatorEntry matrix p i j)
      if row.any (fun n => n != 0) then row :: rows else rows) rest) []

def reducedSystem (coefficients : List Matrix) (vars : List Parameter) : Matrix :=
  coefficients.foldr (fun matrix rows => equations matrix vars ++ rows) []

-- Eliminates a nonzero column without division. For pivot a and entry b the
-- row becomes a * row - b * pivot, preserving rational rank after extracting
-- this pivot. An all-zero column can simply be dropped.
def checkedRank : Nat → Matrix → Nat
  | 0, _ => 0
  | columns + 1, rows =>
      match rows.find? (fun row => row.headD 0 != 0) with
      | none => checkedRank columns (rows.map (fun row => row.drop 1))
      | some pivot =>
          let a := pivot.headD 0
          let remaining := rows.map (fun row =>
            let b := row.headD 0
            (List.zipWith (fun x y => a * x - b * y) row pivot).drop 1)
          1 + checkedRank columns (remaining.filter (fun row => row.any (fun n => n != 0)))

def mixedVariables := parameters mixedDiagonal
def productVariables := parameters productDiagonal

theorem constantKernelDimensions :
    mixedVariables.length = 8 ∧ productVariables.length = 16 := by
  decide

theorem mixedConstraintRank :
    checkedRank mixedVariables.length (reducedSystem (mixed.drop 1) mixedVariables) = 6 := by
  decide

theorem productConstraintRank :
    checkedRank productVariables.length (reducedSystem (product.drop 1) productVariables) = 4 := by
  decide

def nullity (inputs : List Matrix) (vars : List Parameter) : Nat :=
  vars.length - checkedRank vars.length (reducedSystem (inputs.drop 1) vars)

theorem totalRanksAndNullities :
    64 - nullity mixed mixedVariables = 62 ∧ nullity mixed mixedVariables = 2 ∧
    64 - nullity product productVariables = 52 ∧ nullity product productVariables = 12 := by
  decide

#print axioms constantCoefficients
#print axioms constantKernelDimensions
#print axioms mixedConstraintRank
#print axioms productConstraintRank
#print axioms totalRanksAndNullities

end WeilEndomorphismRanks
