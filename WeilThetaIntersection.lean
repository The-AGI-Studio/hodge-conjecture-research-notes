namespace WeilThetaIntersection

abbrev Eisenstein := Int × Int

def multiply (u v : Eisenstein) : Eisenstein :=
  (u.1 * v.1 - u.2 * v.2, u.1 * v.2 + u.2 * v.1 - u.2 * v.2)

def fourth (u : Eisenstein) : Eisenstein :=
  let square := multiply u u
  multiply square square

def one : Eisenstein := (1, 0)
def roots : List Eisenstein := [one, (0, 1), (-1, -1)]

def rotate {α : Type} : List α → List α
  | [] => []
  | head :: tail => tail ++ [head]

def eigenline (u : Eisenstein) : List Eisenstein :=
  [one, u, multiply u u]

def fermatValue (point : List Eisenstein) : Eisenstein :=
  point.foldl (fun acc u =>
    let v := fourth u
    (acc.1 + v.1, acc.2 + v.2)) (0, 0)

def fixedLineChecks : List Bool :=
  roots.map fun u => decide (rotate (eigenline u) = (eigenline u).map (multiply u))

def fermatValues : List Eisenstein := roots.map (fermatValue ∘ eigenline)

def branchContribution : Nat := (fermatValues.filter (· == (0, 0))).length * (3 - 1)

def genusCandidates : List Int :=
  [0, 1, 2, 3].filter fun g => 2 * 3 - 2 == 3 * (2 * g - 2) + (branchContribution : Int)

def diagonalLabel (k : Nat) : List (Nat × Nat) :=
  List.replicate 3 (k % 5, 0)

def labels : List (List (Nat × Nat)) := (List.range 5).map diagonalLabel

def uniqueCount [BEq α] (values : List α) : Nat :=
  (values.foldl (fun seen item => if seen.contains item then seen else item :: seen) []).length

def degreePairs (total : Nat) : List (Nat × Nat) :=
  let positive := (List.range total).map Nat.succ
  positive.foldr (fun m rest =>
    ((positive.filter fun n => m * n == total).map fun n => (m, n)) ++ rest) []

theorem fixedLinesAndFermatValues :
    fixedLineChecks = [true, true, true] ∧ fermatValues = [(3, 0), (0, 0), (0, 0)] := by
  decide

theorem quotientGenusInputs : branchContribution = 4 ∧ genusCandidates = [1] := by
  decide

theorem fourTranslationInputs :
    uniqueCount labels = 5 ∧ uniqueCount (labels.take 4) = 4 ∧
      labels.all (fun p => decide (rotate p = p)) = true ∧ (2 * 3) % 5 = 1 := by
  decide

theorem candidateDegrees :
    degreePairs 3 = [(1, 3), (3, 1)] ∧ degreePairs 2 = [(1, 2), (2, 1)] := by
  decide

theorem restrictionDegreeChecks :
    (degreePairs 3).all (fun (_, n) => decide (n < 4 ∧ n ≠ 2)) = true ∧
      (degreePairs 2).any (fun (_, n) => n == 2) = true := by
  decide

#print axioms fixedLinesAndFermatValues
#print axioms quotientGenusInputs
#print axioms fourTranslationInputs
#print axioms candidateDegrees
#print axioms restrictionDegreeChecks

end WeilThetaIntersection
