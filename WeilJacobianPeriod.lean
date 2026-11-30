-- Exact finite arithmetic for the Fermat Jacobian period in Cycle 26.
namespace WeilJacobianPeriod

abbrev Gaussian := Int × Int
abbrev Column := List Gaussian

def add (x y : Gaussian) : Gaussian := (x.1+y.1, x.2+y.2)
def neg (x : Gaussian) : Gaussian := (-x.1, -x.2)
def sub (x y : Gaussian) : Gaussian := add x (neg y)
def mul (x y : Gaussian) : Gaussian := (x.1*y.1-x.2*y.2, x.1*y.2+x.2*y.1)
def conjugate (x : Gaussian) : Gaussian := (x.1,-x.2)
def zero : Gaussian := (0,0)

def branchDegree : Int := 2
def ramification : Int := 4
def candidateGenus : Int := 3

def characters : List (List Int) := [[1,-1,-1],[-1,1,-1],[-1,-1,1]]

theorem quotientData :
    2*candidateGenus-2 = branchDegree*(2*(1 : Int)-2)+ramification ∧
    characters.all (fun signs => (signs.filter (· == 1)).length == 1) = true ∧
    characters.any (· == [1,1,1]) = false := by decide

def twiceBlock (x y : Gaussian) : Gaussian × Gaussian :=
  (mul (-4,0) y, x)

theorem sourcePeriodBlock :
    twiceBlock (2,0) (0,-1) = ((0,4),(2,0)) ∧
    twiceBlock (2,0) (0,1) = ((0,-4),(2,0)) ∧
    (mul (0,8) (1,0), mul (0,-8) (-4,0)) = ((0,8),(0,32)) := by decide

-- The six columns are the integer matrix 3C of Cycle 20.
def c1 : Column := [(3,0),zero,(3,0),zero,zero,zero]
def c2 : Column := [(0,12),zero,(0,-12),zero,zero,zero]
def c3 : Column := [zero,(3,3),zero,(3,0),(3,0),zero]
def c4 : Column := [zero,(-4,4),zero,(0,-4),(0,4),zero]
def c5 : Column := [zero,(-3,0),zero,zero,(3,-3),(3,0)]
def c6 : Column := [zero,(0,-4),zero,zero,(4,4),(0,-4)]

def image (sign : Int) (first second : Column) : Column :=
  List.zipWith (fun a b => add (mul (2,0) a) (mul (0,-sign) b)) first second

def positive : List Column := [image 1 c1 c2, image 1 c3 c4, image 1 c5 c6]
def negative : List Column := [image (-1) c1 c2, image (-1) c3 c4, image (-1) c5 c6]
def reflected : List Column := [image (-1) c1 c2, image 1 c3 c4, image 1 c5 c6]

def weights : List Int := [1,1,-1,-3,1,-3]

def pairing (first second : Column) : Gaussian :=
  (List.zipWith (fun weight (a,b) => mul (weight,0) (mul (conjugate a) b))
    weights (first.zip second)).foldl add zero

def gram (vectors : List Column) : List (List Gaussian) :=
  vectors.map (fun first => vectors.map (pairing first))

def gramDiagonal (entries : List Int) : List (List Gaussian) :=
  (List.range entries.length).map (fun j => (List.range entries.length).map
    (fun k => if j == k then (entries.getD j 0,0) else zero))

theorem transportedGram :
    gram (positive ++ negative) = gramDiagonal [288,288,288,-288,-288,-288] :=
  by decide

def area (a b c d : Gaussian) : Gaussian := sub (mul a d) (mul b c)

def projectionDeterminant : Gaussian :=
  let a := positive.getD 0 []
  let b := positive.getD 1 []
  let c := positive.getD 2 []
  -- The first column vanishes in the second and fifth rows.
  mul (a.getD 0 zero) (area (b.getD 1 zero) (c.getD 1 zero) (b.getD 4 zero) (c.getD 4 zero))

theorem referenceProjection :
    ((positive.getD 0 []).getD 1 zero, (positive.getD 0 []).getD 4 zero) = (zero,zero) ∧
    projectionDeterminant = (5400,0) ∧ (positive.getD 0 []).getD 2 zero = (-6,0) := by decide

theorem reflectedFailure :
    gram reflected = gramDiagonal [-288,288,288] := by decide

#print axioms quotientData
#print axioms sourcePeriodBlock
#print axioms transportedGram
#print axioms referenceProjection
#print axioms reflectedFailure

end WeilJacobianPeriod
