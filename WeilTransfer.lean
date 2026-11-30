/- Exact integer exterior pairing for the auxiliary surface in Cycle 2. -/
namespace HodgeTransfer

structure OneForm where
  c0 : Int
  c1 : Int
  c2 : Int
  c3 : Int

structure TwoForm where
  c01 : Int
  c02 : Int
  c03 : Int
  c12 : Int
  c13 : Int
  c23 : Int

def OneForm.add (x y : OneForm) : OneForm :=
  ⟨x.c0 + y.c0, x.c1 + y.c1, x.c2 + y.c2, x.c3 + y.c3⟩

def wedgeOne (x y : OneForm) : TwoForm :=
  ⟨x.c0 * y.c1 - x.c1 * y.c0,
   x.c0 * y.c2 - x.c2 * y.c0,
   x.c0 * y.c3 - x.c3 * y.c0,
   x.c1 * y.c2 - x.c2 * y.c1,
   x.c1 * y.c3 - x.c3 * y.c1,
   x.c2 * y.c3 - x.c3 * y.c2⟩

def TwoForm.add (x y : TwoForm) : TwoForm :=
  ⟨x.c01 + y.c01, x.c02 + y.c02, x.c03 + y.c03,
   x.c12 + y.c12, x.c13 + y.c13, x.c23 + y.c23⟩

def TwoForm.sub (x y : TwoForm) : TwoForm :=
  ⟨x.c01 - y.c01, x.c02 - y.c02, x.c03 - y.c03,
   x.c12 - y.c12, x.c13 - y.c13, x.c23 - y.c23⟩

def a : OneForm := ⟨1, 0, 0, 0⟩
def b : OneForm := ⟨0, 1, 0, 0⟩
def c : OneForm := ⟨0, 0, 1, 0⟩
def d : OneForm := ⟨0, 0, 0, 1⟩

def productPolarization : TwoForm :=
  (wedgeOne a b).add (wedgeOne c d)

def realGraph : TwoForm :=
  (wedgeOne (a.add ⟨0, 0, 0, -1⟩) (b.add c)).sub productPolarization

def imaginaryGraph : TwoForm :=
  productPolarization.sub (wedgeOne (a.add c) (b.add d))

-- Coefficient of the orientation a ∧ b ∧ c ∧ d in x ∧ y.
def pairing (x y : TwoForm) : Int :=
  x.c01 * y.c23 - x.c02 * y.c13 + x.c03 * y.c12
  + x.c12 * y.c03 - x.c13 * y.c02 + x.c23 * y.c01

structure TransferMatrix where
  m00 : Int
  m01 : Int
  m10 : Int
  m11 : Int

def transfer (divisor : TwoForm) : TransferMatrix :=
  let p := pairing realGraph divisor
  let q := pairing imaginaryGraph divisor
  ⟨p, q, -q, p⟩

def TransferMatrix.determinant (m : TransferMatrix) : Int :=
  m.m00 * m.m11 - m.m01 * m.m10

-- The minor criterion for rational rank of a two by two integer matrix.
def TransferMatrix.rank (m : TransferMatrix) : Nat :=
  if m.determinant ≠ 0 then 2
  else if m.m00 = 0 ∧ m.m01 = 0 ∧ m.m10 = 0 ∧ m.m11 = 0 then 0
  else 1

theorem cycleTwoTransfer :
    pairing realGraph realGraph = -2 ∧
    pairing imaginaryGraph realGraph = 0 ∧
    (transfer realGraph).determinant = 4 ∧
    (transfer realGraph).rank = 2 ∧
    pairing realGraph imaginaryGraph = 0 ∧
    pairing imaginaryGraph imaginaryGraph = -2 ∧
    (transfer imaginaryGraph).determinant = 4 ∧
    (transfer imaginaryGraph).rank = 2 ∧
    pairing realGraph productPolarization = 0 ∧
    pairing imaginaryGraph productPolarization = 0 ∧
    (transfer productPolarization).determinant = 0 ∧
    (transfer productPolarization).rank = 0 := by
  decide

theorem productPolarizationCannotReachRankTwo :
    (transfer productPolarization).rank ≠ 2 := by
  decide

#print axioms cycleTwoTransfer
#print axioms productPolarizationCannotReachRankTwo

end HodgeTransfer
