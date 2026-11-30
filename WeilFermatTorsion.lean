-- Finite five-torsion and label arithmetic for Cycle 30.
namespace WeilFermatTorsion

abbrev Label := Nat × Nat
abbrev Point := List Label

def residues : List Nat := List.range 5
def grid : List Label := residues.foldr
  (fun a rest => (residues.map (fun b => (a,b))) ++ rest) []

def p : Point := [(1,0),(1,0),(1,0)]
def q : Point := [(0,1),(0,2),(0,3)]
def dependent : Point := [(2,0),(2,0),(2,0)]
def collapsed : Point := [(0,1),(0,2),(2,0)]

def point (coefficients : Label) (second : Point) : Point :=
  p.zipWith (fun (x,y) (u,v) =>
    ((coefficients.1*x+coefficients.2*u)%5,(coefficients.1*y+coefficients.2*v)%5)) second

def uniqueCount [BEq α] (values : List α) : Nat :=
  (values.foldl (fun seen item => if seen.contains item then seen else item :: seen) []).length

def firstGroup (second : Point) : List Point := residues.map (fun a => point (a,0) second)
def secondGroup (second : Point) : List Point := residues.map (fun b => point (0,b) second)
def sumGrid (second : Point) : List Point := grid.map (fun label => point label second)
def overlap (second : Point) : Nat :=
  ((firstGroup second).filter (fun item => (secondGroup second).contains item)).length

def projectionSizes (second : Point) : List Nat :=
  (List.range 3).map (fun j => uniqueCount ((sumGrid second).map (fun item => item.getD j (0,0))))

def determinants (second : Point) : List Nat :=
  p.zipWith (fun (x,y) (u,v) => (x*v + 5 - (u*y)%5)%5) second

theorem goodGrid :
    (2 * 3 : Nat) % 5 = 1 ∧
    uniqueCount (firstGroup q) = 5 ∧ uniqueCount (secondGroup q) = 5 ∧
    overlap q = 1 ∧ uniqueCount (sumGrid q) = 25 := by decide

theorem fullProjections :
    determinants q = [1,2,3] ∧ projectionSizes q = [25,25,25] := by decide

theorem failingPairs :
    uniqueCount (secondGroup dependent) = 5 ∧
    overlap dependent = 5 ∧ uniqueCount (sumGrid dependent) = 5 ∧
    overlap collapsed = 1 ∧ uniqueCount (sumGrid collapsed) = 25 ∧
    determinants collapsed = [1,2,0] ∧ projectionSizes collapsed = [25,25,5] := by decide

def translationImages : List (Point × Point) :=
  grid.map (fun (a,b) => (point (a,(5-b)%5) q, point (a,b) q))

theorem quotientTranslations : uniqueCount translationImages = 25 := by decide

def multiple (n : Nat) (u : Label) : Label := (n*u.1%5,n*u.2%5)
def hasOrderFive (u : Label) : Bool :=
  (multiple 5 u == (0,0)) && ([1,2,3,4].all (fun n => multiple n u != (0,0)))

def cyclicPairSums : List Nat :=
  (grid.filter (fun (a,b) => a < b)).map (fun (a,b) => (a+b)%5)

theorem orbitInputs :
    (grid.filter (· != (0,0))).all hasOrderFive = true ∧
    uniqueCount cyclicPairSums = 5 := by decide

theorem intersectionCounts :
    (25*24*23 : Nat) = 6*2300 ∧ (25*24*23*22 : Nat) = 24*12650 ∧
    (25*92 : Nat) = 2300 ∧ (25*506 : Nat) = 12650 := by decide

#print axioms goodGrid
#print axioms fullProjections
#print axioms failingPairs
#print axioms quotientTranslations
#print axioms orbitInputs
#print axioms intersectionCounts

end WeilFermatTorsion
