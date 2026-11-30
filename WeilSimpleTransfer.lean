/- Exact exterior arithmetic for the simple fourfold transfer in Cycle 14. -/
namespace HodgeSimpleTransfer

structure Term where
  indices : List Nat
  value : Int

abbrev Form := List Term

def insertIndex (index : Nat) : List Nat → List Nat
  | [] => [index]
  | first :: rest =>
      if index < first then index :: first :: rest
      else first :: insertIndex index rest

def wedgeTerms (x y : Term) : Form :=
  if x.indices.any (fun i => y.indices.contains i) then []
  else
    let inversions := x.indices.foldl
      (fun count i => count + (y.indices.filter (fun j => decide (j < i))).length) 0
    let sign : Int := if inversions % 2 = 0 then 1 else -1
    let indices := y.indices.foldl (fun ordered i => insertIndex i ordered) x.indices
    [⟨indices, sign * x.value * y.value⟩]

def wedge (left right : Form) : Form :=
  left.foldr (fun x rest => right.foldr (fun y terms => wedgeTerms x y ++ terms) rest) []

def scale (multiplier : Int) (form : Form) : Form :=
  form.map (fun term => ⟨term.indices, multiplier * term.value⟩)

def coordinate (index : Nat) : Form := [⟨[index], 1⟩]

def appendEmbeddingFactor (volume : Form × Form) (factor : Nat × Int) : Form × Form :=
  let (real, imaginary) := volume
  let a := coordinate (2 * factor.1)
  let b := scale factor.2 (coordinate (2 * factor.1 + 1))
  (wedge real a ++ scale (-1) (wedge imaginary b), wedge real b ++ wedge imaginary a)

def embeddingVolumes (factors : List (Nat × Int)) : Form × Form :=
  factors.foldl appendEmbeddingFactor ([⟨[], 1⟩], [])

def targetFactors : List (Nat × Int) := [(0, 1), (1, 1), (2, -1), (3, -1)]
def surfaceFactors : List (Nat × Int) := [(4, 1), (5, -1)]
def target := embeddingVolumes targetFactors
def surface := embeddingVolumes surfaceFactors
def sixfold := embeddingVolumes (targetFactors ++ surfaceFactors)

def weightedPolarization : Form :=
  wedge (coordinate 8) (coordinate 9) ++ scale 3 (wedge (coordinate 10) (coordinate 11))

def integrateSurface (form : Form) : Form :=
  (form.filter (fun term => term.indices.drop 4 == [8, 9, 10, 11])).map
    (fun term => ⟨term.indices.take 4, term.value⟩)

def transfer (divisor : Form) : Form × Form :=
  (integrateSurface (wedge sixfold.1 divisor), integrateSurface (wedge sixfold.2 divisor))

def coefficient (indices : List Nat) (form : Form) : Int :=
  form.foldl (fun total term => if term.indices == indices then total + term.value else total) 0

def sameCoefficients (left right : Form) : Bool :=
  (left ++ right).all (fun term =>
    coefficient term.indices left == coefficient term.indices right)

structure Matrix where
  m00 : Int
  m01 : Int
  m10 : Int
  m11 : Int

def Matrix.det (m : Matrix) : Int := m.m00 * m.m11 - m.m01 * m.m10

def Matrix.rank (m : Matrix) : Nat :=
  if m.det ≠ 0 then 2
  else if m.m00 = 0 ∧ m.m01 = 0 ∧ m.m10 = 0 ∧ m.m11 = 0 then 0
  else 1

def matrixOf (columns : Form × Form) : Matrix :=
  let realIndex := [0, 2, 4, 6]
  let imaginaryIndex := [1, 2, 4, 6]
  ⟨coefficient realIndex columns.1, coefficient realIndex columns.2,
   coefficient imaginaryIndex columns.1, coefficient imaginaryIndex columns.2⟩

def e (j : Nat) : Form := wedge (coordinate (2 * j)) (coordinate (2 * j + 1))

def h : Form := e 0 ++ e 1 ++ e 2 ++ scale 3 (e 3)

def square := wedge h h
def graphSum : Form := surface.1 ++ surface.2

def signedDeterminant (weights : List Int) : Int := weights.foldl (· * ·) 1

def boostDet (c weight cross radicand : Int) : Int :=
  c * c - weight * cross * cross * radicand

theorem determinantInputs :
    boostDet 2 1 1 3 = 1 ∧ boostDet 3 1 2 2 = 1 ∧ boostDet 4 3 1 5 = 1 ∧
    signedDeterminant [1, 1, -1, -3] = 3 ∧
    signedDeterminant [1, -3] = -3 ∧
    signedDeterminant [1, 1, -1, -3, 1, -3] = -(3 * 3) := by
  decide

theorem sixfoldProductColumns :
    sameCoefficients sixfold.1 (wedge target.1 surface.1 ++ scale (-1) (wedge target.2 surface.2)) = true ∧
    sameCoefficients sixfold.2 (wedge target.1 surface.2 ++ wedge target.2 surface.1) = true := by
  decide

theorem graphColumns :
    sameCoefficients (transfer surface.1).1 (scale (-2) target.1) = true ∧
    sameCoefficients (transfer surface.1).2 (scale (-2) target.2) = true ∧
    sameCoefficients (transfer surface.2).1 (scale 2 target.2) = true ∧
    sameCoefficients (transfer surface.2).2 (scale (-2) target.1) = true := by
  decide

theorem sumAndAmpleColumns :
    sameCoefficients (transfer graphSum).1 (scale (-2) target.1 ++ scale 2 target.2) = true ∧
    sameCoefficients (transfer graphSum).2 (scale (-2) target.1 ++ scale (-2) target.2) = true ∧
    sameCoefficients (transfer weightedPolarization).1 [] = true ∧
    sameCoefficients (transfer weightedPolarization).2 [] = true := by
  decide

theorem transferRanksAndDeterminants :
    (matrixOf (transfer surface.1)).rank = 2 ∧
    (matrixOf (transfer surface.1)).det = 4 ∧
    (matrixOf (transfer surface.2)).rank = 2 ∧
    (matrixOf (transfer surface.2)).det = 4 ∧
    (matrixOf (transfer graphSum)).rank = 2 ∧
    (matrixOf (transfer graphSum)).det = 8 ∧
    (matrixOf (transfer weightedPolarization)).rank = 0 ∧
    (matrixOf (transfer weightedPolarization)).det = 0 := by
  decide

theorem targetCoordinates :
    coefficient [0, 2, 4, 6] target.1 = 1 ∧
    coefficient [0, 2, 4, 6] target.2 = 0 ∧
    coefficient [1, 2, 4, 6] target.1 = 0 ∧
    coefficient [1, 2, 4, 6] target.2 = 1 := by
  decide

-- These are a diagonal minor for the columns h², T_r(gamma1), T_r(gamma2).
theorem outsideDivisorProductLine :
    coefficient [0, 1, 2, 3] square = 2 ∧
    coefficient [0, 1, 2, 3] (transfer surface.1).1 = 0 ∧
    coefficient [0, 1, 2, 3] (transfer surface.1).2 = 0 ∧
    coefficient [0, 2, 4, 6] square = 0 ∧
    coefficient [0, 2, 4, 6] (transfer surface.1).1 = -2 ∧
    coefficient [0, 2, 4, 6] (transfer surface.1).2 = 0 ∧
    coefficient [1, 2, 4, 6] square = 0 ∧
    coefficient [1, 2, 4, 6] (transfer surface.1).1 = 0 ∧
    coefficient [1, 2, 4, 6] (transfer surface.1).2 = -2 := by
  decide

theorem primitiveOutputs :
    sameCoefficients (wedge h (transfer surface.1).1) [] = true ∧
    sameCoefficients (wedge h (transfer surface.1).2) [] = true := by
  decide

#print axioms determinantInputs
#print axioms sixfoldProductColumns
#print axioms graphColumns
#print axioms sumAndAmpleColumns
#print axioms transferRanksAndDeterminants
#print axioms targetCoordinates
#print axioms outsideDivisorProductLine
#print axioms primitiveOutputs

end HodgeSimpleTransfer
