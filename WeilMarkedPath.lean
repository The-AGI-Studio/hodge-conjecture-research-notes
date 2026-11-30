-- Finite arithmetic for the marked deformation and the symplectic squeeze.
namespace WeilMarkedPath

structure Boost where
  n : Int
  d : Int
  weight : Int
  endpointC : Int
  endpointSSquared : Int

def boosts : List Boost := [
  ⟨1, 3, 1, 2, 3⟩,
  ⟨1, 2, 1, 3, 8⟩,
  ⟨3, 5, 3, 4, 5⟩
]

-- Coefficients of (d + nz)^2 - 4dnz and (d - nz)^2, where z = t^2.
def determinantNumerator (b : Boost) : List Int :=
  [b.d * b.d, b.d * b.n + b.n * b.d - 4 * b.d * b.n, b.n * b.n]

def denominatorSquared (b : Boost) : List Int :=
  [b.d * b.d, -(b.d * b.n) - b.n * b.d, b.n * b.n]

def hasMargin (b : Boost) : Bool :=
  decide (0 < b.n ∧ b.n < b.d ∧ 2 * b.d ≤ 5 * (b.d - b.n))

def matchesEndpoint (b : Boost) : Bool :=
  decide (b.weight > 0 ∧ b.d + b.n = b.endpointC * (b.d - b.n) ∧
    4 * b.n * b.d = b.endpointSSquared * b.weight * (b.d - b.n)^2)

def midpointNumerator (b : Boost) : Int := 4 * b.d - b.n

def plusSigns : List Int := [1, 1, -1, -1, 1, -1]
def minusSigns : List Int := plusSigns.map Int.neg

def typeCounts (signs : List Int) : Nat × Nat :=
  ((signs.filter (· == 1)).length, (signs.filter (· == -1)).length)

def flipFirst (signs : List Int) : List Int :=
  match signs with
  | a :: rest => (-a) :: rest
  | [] => []

-- With denominator two, the squeeze entries are 4 and 1.
def squeezeX : Int := 4
def squeezeY : Int := 1
def sameNumerator : Int := squeezeX + squeezeY
def oppositeNumerator : Int := squeezeX - squeezeY

theorem encodedDeterminants :
    boosts.map determinantNumerator = boosts.map denominatorSquared ∧
    boosts.map determinantNumerator = [[9, -6, 1], [4, -4, 1], [25, -30, 9]] := by decide

theorem encodedMargins :
    boosts.all hasMargin = true ∧
    boosts.map (fun b => (midpointNumerator b, 4 * b.d)) =
      [(11, 12), (7, 8), (17, 20)] ∧
    boosts.any (fun b => 5 * (b.d - b.n) == 2 * b.d) = true := by decide

theorem encodedEndpoints : boosts.all matchesEndpoint = true := by decide

theorem encodedBalancedTypes :
    typeCounts plusSigns = (3, 3) ∧ typeCounts minusSigns = (3, 3) := by decide

theorem encodedSqueeze :
    squeezeX * squeezeY = 4 ∧ sameNumerator = 5 ∧ oppositeNumerator = 3 ∧
    typeCounts (flipFirst plusSigns) = (2, 4) ∧
    typeCounts (flipFirst minusSigns) = (4, 2) := by decide

#print axioms encodedDeterminants
#print axioms encodedMargins
#print axioms encodedEndpoints
#print axioms encodedBalancedTypes
#print axioms encodedSqueeze

end WeilMarkedPath
