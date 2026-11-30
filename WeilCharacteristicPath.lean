-- Exact monomial and midpoint arithmetic for Cycle 24.
namespace WeilCharacteristicPath

def weights : List Int := [1, 1, -1, -3, 1, -3]
def plusSigns : List Int := [1, 1, -1, -1, 1, -1]

-- In each tuple the first entry lists the chosen coordinate pairs.
def subsets : List (Nat × Int) → List (List Nat × Int)
  | [] => [([], 1)]
  | (j, weight) :: rest =>
    let tail := subsets rest
    tail ++ tail.map (fun (indices, product) => (j :: indices, weight * product))

def coordinates : List Nat := List.range weights.length
def weightedSubsets : List (List Nat × Int) :=
  subsets (coordinates.map (fun j => (j, weights.getD j 0)))

def terms (exponent : Nat) : List (List Nat × Int) :=
  weightedSubsets.filter (fun (pairs, _) => pairs.length == exponent)

def factorial (n : Nat) : Int := match n with
  | 0 => 1
  | k + 1 => (Int.ofNat (k + 1)) * factorial k

def wedgeCoefficient (exponent : Nat) (term : List Nat × Int) : Int :=
  factorial exponent * term.2

def pairIndices (j : Nat) : List Nat := [2 * j, 2 * j + 1]
def support (term : List Nat × Int) : List Nat := term.1.foldr (fun j indices => pairIndices j ++ indices) []

def holomorphic (index : Nat) : Bool :=
  plusSigns.getD (index / 2) 0 == (if index % 2 == 0 then 1 else -1)

def bidegree (support : List Nat) : Nat × Nat :=
  ((support.filter holomorphic).length, (support.filter (fun k => !holomorphic k)).length)

def exponents : List Nat := List.range (weights.length + 1)
def plusWedge : List Nat := coordinates.map (fun j => 2 * j)
def minusWedge : List Nat := coordinates.map (fun j => 2 * j + 1)

-- At t=1/2 in the first, weight-one boost, q=1/3.
def scale : Int := 4 * 3 - 1
def diagonal : Int := 4 * 3 + 1
def offSquare : Int := 16 * 1 * 3
def radicalPart : Int := 4

-- Ordered supports of the two cross terms of the coordinate product.
def crossSupports : List (List Nat) := [[0, 5, 8, 9], [4, 1, 8, 9]]
def crossTypes : List (Nat × Nat) := crossSupports.map bidegree

theorem polarizationCounts :
    exponents.map (fun p => (terms p).length) = [1, 6, 15, 20, 15, 6, 1] ∧
    (terms 6).map (wedgeCoefficient 6) = [-6480] := by decide

theorem pairedTypes :
    exponents.all (fun p => (terms p).all (fun term => bidegree (support term) == (p, p))) = true :=
  by decide

theorem middleSupports :
    bidegree plusWedge = (3, 3) ∧ bidegree minusWedge = (3, 3) ∧ plusWedge ≠ minusWedge ∧
    (terms 3).all (fun term => support term != plusWedge && support term != minusWedge) = true :=
  by decide

theorem midpointArithmetic :
    (scale, diagonal, offSquare) = (11, 13, 48) ∧
    diagonal^2 - offSquare = scale^2 ∧
    radicalPart^2 * 3 = offSquare ∧
    (diagonal * radicalPart, scale^2) = (52, 121) := by decide

theorem coordinateComparison :
    bidegree (pairIndices 0 ++ pairIndices 4) = (2, 2) ∧
    crossTypes = [(3, 1), (1, 3)] := by decide

#print axioms polarizationCounts
#print axioms pairedTypes
#print axioms middleSupports
#print axioms midpointArithmetic
#print axioms coordinateComparison

end WeilCharacteristicPath
