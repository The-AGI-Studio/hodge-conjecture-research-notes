/- Exact Hermitian frame and determinant arithmetic for Cycle 20. -/
namespace WeilHermitianFrames

abbrev Gaussian := Int × Int
abbrev Matrix := List (List Gaussian)

def zero : Gaussian := (0, 0)
def one : Gaussian := (1, 0)

def add (a b : Gaussian) : Gaussian := (a.1 + b.1, a.2 + b.2)
def mul (a b : Gaussian) : Gaussian := (a.1 * b.1 - a.2 * b.2, a.1 * b.2 + a.2 * b.1)
def conjugate (z : Gaussian) : Gaussian := (z.1, -z.2)
def norm (z : Gaussian) : Int := z.1 * z.1 + z.2 * z.2

def weights : List Int := [1, 1, -1, -3, 1, -3]

def frame : Matrix :=
  [[(3,0), zero, (3,0), zero, zero, zero],
   [(0,12), zero, (0,-12), zero, zero, zero],
   [zero, (3,3), zero, (3,0), (3,0), zero],
   [zero, (-4,4), zero, (0,-4), (0,4), zero],
   [zero, (-3,0), zero, zero, (3,-3), (3,0)],
   [zero, (0,-4), zero, zero, (4,4), (0,-4)]]

def squarePairing (u v : List Gaussian) : Gaussian :=
  (List.zipWith (fun w t => mul (w, 0) t) weights
    (List.zipWith (fun x y => mul (conjugate x) y) u v)).foldl add zero

def gram (columns : Matrix) : Matrix :=
  columns.map (fun u => columns.map (squarePairing u))

def rows := List.range 6

def targetGram : Matrix :=
  rows.map (fun i => rows.map (fun j =>
    if i % 2 = 0 ∧ j = i + 1 then (0,72)
    else if i % 2 = 1 ∧ j + 1 = i then (0,-72)
    else zero))

def omit (position : Nat) (column : List Gaussian) : List Gaussian :=
  column.take position ++ column.drop (position + 1)

def determinant : Nat → Matrix → Gaussian
  | 0, _ => one
  | fuel + 1, first :: rest =>
      (List.range first.length).foldl (fun acc row =>
        let entry := first.getD row zero
        if entry = zero then acc
        else
          let sign : Gaussian := if row % 2 = 0 then one else (-1,0)
          add acc (mul (mul sign entry) (determinant fuel (rest.map (omit row))))) zero
  | _ + 1, [] => zero

def phase (columns : Matrix) : Matrix :=
  columns.map (fun c => match c with
    | first :: rest => mul (0,1) first :: rest
    | [] => [])

def wrongPartner : Matrix :=
  match frame with
  | first :: second :: rest => first :: (second.map (mul (0,-1))) :: rest
  | _ => []

-- A multiplier on the complex generator gives this map on real coordinates.
def realAction (scalar vector : Gaussian) : Gaussian :=
  (scalar.1 * vector.1 + scalar.2 * vector.2, -scalar.2 * vector.1 + scalar.1 * vector.2)

def pairDet (a b : Gaussian) : Int := a.1 * b.2 - a.2 * b.1

theorem fullGramCheck : gram frame = targetGram := by decide

theorem frameDeterminant :
    determinant 6 frame = (0,-124416) ∧ (3 : Int)^6 * (-512) = -124416 * 3 ∧
    9 * norm (determinant 6 frame) = (72 : Int)^6 := by decide

theorem phaseControl :
    gram (phase frame) = targetGram ∧ determinant 6 (phase frame) = (124416,0) := by decide

theorem wrongPartnerControl :
    norm (determinant 6 wrongPartner) = norm (determinant 6 frame) ∧
    squarePairing (wrongPartner.getD 0 []) (wrongPartner.getD 1 []) = (72,0) ∧
    gram wrongPartner ≠ targetGram := by decide

def first := realAction (0,-512) (-10,0)
def second := realAction (0,-512) (-1170,440)

theorem transportedColumns :
    first = (0,-5120) ∧ second = (-225280,-599040) ∧
    pairDet first second * 9 = -4505600 * (48 : Int)^2 := by decide

#print axioms fullGramCheck
#print axioms frameDeterminant
#print axioms phaseControl
#print axioms wrongPartnerControl
#print axioms transportedColumns

end WeilHermitianFrames
