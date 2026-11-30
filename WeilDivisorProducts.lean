/- Exact divisor and degree-four arithmetic for the two models in Cycle 12. -/
namespace WeilDivisorProducts

-- Coefficients of the same complex structures as in Cycle 11.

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

def coefficient (indices : List Nat) (form : Form) : Int :=
  form.foldl (fun total term => if term.indices == indices then total + term.value else total) 0

def sameCoefficients (left right : Form) : Bool :=
  (left ++ right).all (fun term =>
    coefficient term.indices left == coefficient term.indices right)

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

def e (factor : Nat) : Form :=
  wedge (coordinate (2 * factor)) (coordinate (2 * factor + 1))

def surface (left right : Nat) : Form × Form :=
  embeddingVolumes [(left, 1), (right, -1)]

def realWeight (i : Nat) : Int := if i = 5 ∨ i = 7 then -1 else 1

def realEntry (m : Matrix) (i j : Nat) : Int :=
  if i % 2 = j % 2 then 0
  else
    let rotation : Int := if i % 2 = 0 then -1 else 1
    rotation * realWeight i * realWeight j * ((m.getD (i / 2) []).getD (j / 2) 0)

def entries := List.range 8
def pairs : List (Nat × Nat) :=
  entries.foldr (fun i rest =>
    entries.foldr (fun j tail => if i < j then (i, j) :: tail else tail) rest) []

def hasConstantWeights (m : Matrix) (weights : List Int) : Bool :=
  entries.all (fun i => entries.all (fun j =>
    let expected :=
      if i / 2 = j / 2 then
        if i % 2 < j % 2 then -(weights.getD (i / 2) 0)
        else if j % 2 < i % 2 then weights.getD (i / 2) 0 else 0
      else 0
    realEntry m i j == expected))

def parameters (weights : List Int) : List Form :=
  (List.range 4).map e ++
    (List.range 4).foldr (fun i rest =>
      (List.range 4).foldr (fun j tail =>
        if i < j ∧ weights.getD i 0 = weights.getD j 0 then
          let forms := surface i j
          forms.1 :: forms.2 :: tail
        else tail) rest) []

-- An elementary coefficient at (a,b) represents an alternating matrix.
-- This is the (u,v) entry of J^T F + F J for one coefficient matrix J.
def response (m : Matrix) (form : Form) (u v : Nat) : Int :=
  form.foldl (fun total term =>
    match term.indices with
    | [a,b] =>
        let first := if b = v then realEntry m a u else 0
        let second := if a = v then realEntry m b u else 0
        let third := if a = u then realEntry m b v else 0
        let fourth := if b = u then realEntry m a v else 0
        total + term.value * (first - second + third - fourth)
    | _ => total) 0

def equations (matrices : List Matrix) (vars : List Form) : Matrix :=
  matrices.foldr (fun m rest =>
    pairs.foldr (fun p rows =>
      let row := vars.map (fun f => response m f p.1 p.2)
      if row.any (fun x => x != 0) then row :: rows else rows) rest) []

def mixedWeights : List Int := [7, 1055, 71, 991]
def productWeights : List Int := [73, 25, 25, 73]
def mixedVars := parameters mixedWeights
def productVars := parameters productWeights
def h14 := e 0 ++ scale 3 (e 3)
def h := h14 ++ e 1 ++ e 2
def firstDivisors : List Form := [h14, (surface 0 3).1, (surface 0 3).2]
def secondDivisors : List Form := [e 1, e 2, (surface 1 2).1, (surface 1 2).2]
def firstVolume : Form := [⟨[0, 1, 6, 7], 1⟩]
def secondVolume : Form := [⟨[2, 3, 4, 5], 1⟩]
def wholeVolume : Form := [⟨List.range 8, 1⟩]
def weil := embeddingVolumes [(0, 1), (1, 1), (2, -1), (3, -1)]

def disjoint (a b : Form) : Bool :=
  a.all (fun term => coefficient term.indices a == 0 || coefficient term.indices b == 0)

def independentDisjoint : List Form → Bool
  | [] => true
  | form :: rest =>
      form.any (fun term => coefficient term.indices form != 0)
      && rest.all (disjoint form) && independentDisjoint rest

def invariant (matrices : List Matrix) (forms : List Form) : Bool :=
  matrices.all (fun m =>
    forms.all (fun f => pairs.all (fun p => response m f p.1 p.2 == 0)))

theorem divisorDimensions :
    hasConstantWeights (mixed.headD []) mixedWeights = true ∧
    hasConstantWeights (product.headD []) productWeights = true ∧
    mixedVars.length = 4 ∧ productVars.length = 8 ∧
    checkedRank mixedVars.length (equations (mixed.drop 1) mixedVars) = 3 ∧
    checkedRank productVars.length (equations (product.drop 1) productVars) = 1 := by
  decide

theorem divisorBasisChecks :
    invariant mixed [h] = true ∧ independentDisjoint [h] = true ∧
    invariant product (firstDivisors ++ secondDivisors) = true ∧
    independentDisjoint (firstDivisors ++ secondDivisors) = true := by
  decide

def square := wedge h h

theorem simpleProductsAndWeil :
    independentDisjoint [square, weil.1, weil.2] = true ∧
    sameCoefficients (wedge square square) (scale 72 wholeVolume) = true ∧
    sameCoefficients (wedge h weil.1) [] = true ∧
    sameCoefficients (wedge h weil.2) [] = true := by
  decide

def productSpan : List Form :=
  firstVolume :: secondVolume ::
    firstDivisors.foldr (fun a rest => secondDivisors.map (wedge a) ++ rest) []

def productsOf (generators : List Form) : List Form :=
  generators.foldr (fun a rest => generators.map (wedge a) ++ rest) []

def inVolume (indices : List Nat) (volume form : Form) : Bool :=
  sameCoefficients form (scale (coefficient indices form) volume)

def fromSurfaceProducts : Form × Form :=
  let (a, b) := surface 0 3
  let (c, d) := surface 1 2
  (wedge a c ++ scale (-1) (wedge b d), wedge a d ++ wedge b c)

theorem productSpanCertificate :
    productSpan.length = 14 ∧
    independentDisjoint productSpan = true ∧
    sameCoefficients (wedge h14 h14) (scale 6 firstVolume) = true ∧
    sameCoefficients (wedge (e 1) (e 2)) secondVolume = true ∧
    (productsOf firstDivisors).all (inVolume [0, 1, 6, 7] firstVolume) = true ∧
    (productsOf secondDivisors).all (inVolume [2, 3, 4, 5] secondVolume) = true ∧
    sameCoefficients weil.1 fromSurfaceProducts.1 = true ∧
    sameCoefficients weil.2 fromSurfaceProducts.2 = true := by
  decide

#print axioms divisorDimensions
#print axioms divisorBasisChecks
#print axioms simpleProductsAndWeil
#print axioms productSpanCertificate

end WeilDivisorProducts
