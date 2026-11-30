-- Exact certificates for the graph path between the two marked periods.
namespace WeilPeriodBridge

abbrev Gaussian := Int × Int
abbrev Matrix := List (List Gaussian)

def zero : Gaussian := (0,0)
def add (x y : Gaussian) : Gaussian := (x.1+y.1,x.2+y.2)
def neg (x : Gaussian) : Gaussian := (-x.1,-x.2)
def mul (x y : Gaussian) : Gaussian := (x.1*y.1-x.2*y.2,x.1*y.2+x.2*y.1)
def conj (x : Gaussian) : Gaussian := (x.1,-x.2)

def rows : List Nat := [0,1,2]
def atEntry (m : Matrix) (i j : Nat) : Gaussian := (m.getD i []).getD j zero
def column (m : Matrix) (j : Nat) : List Gaussian := rows.map (fun i => atEntry m i j)

def dot (xs ys : List Gaussian) : Gaussian := (List.zipWith mul xs ys).foldl add zero
def matrixProduct (a b : Matrix) : Matrix :=
  a.map (fun row => rows.map (fun j => dot row (column b j)))

def top : Matrix := [
  [(18,0),zero,zero],
  [zero,(10,10),(-10,0)],
  [zero,(10,0),(10,-10)]]
def bottom : Matrix := [
  [(-6,0),zero,zero],
  [zero,(2,0),zero],
  [zero,zero,(2,0)]]
def graphNumerator : Matrix := [
  [(-5,0),zero,zero],
  [zero,(1,-1),(1,0)],
  [zero,(-1,0),(1,1)]]
def denominator : Int := 15

def detTop : Gaussian :=
  mul (atEntry top 0 0)
    (add (mul (atEntry top 1 1) (atEntry top 2 2))
      (neg (mul (atEntry top 1 2) (atEntry top 2 1))))

theorem graphCertificate :
    (atEntry top 0 1, atEntry top 0 2) = (zero,zero) ∧ detTop = (5400,0) ∧
    matrixProduct graphNumerator top =
      bottom.map (fun row => row.map (mul (denominator,0))) := by decide

def weights : List Gaussian := [(1,0),(3,0),(3,0)]
def weightedGram : Matrix :=
  rows.map (fun i => rows.map (fun j =>
    dot ((column graphNumerator i).map conj) (List.zipWith mul weights (column graphNumerator j))))

def losses : List Int := rows.map (fun j => (atEntry weightedGram j j).1)

theorem weightedLoss :
    weightedGram = [[(25,0),zero,zero],[zero,(9,0),zero],[zero,zero,(9,0)]] := by decide

theorem encodedMargin :
    losses.all (fun c => decide (0 ≤ c ∧ c ≤ 25)) = true ∧
    losses.any (· == 25) = true ∧ 9 * (denominator^2 - 25) = 8 * denominator^2 := by decide

-- For t=a/b the scale is (b-a)(b+k*a)/b^2.
def scaleNumerator (k a b : Int) : Int := (b-a)*(b+k*a)

def gramNumerators (k a b : Int) : List Int :=
  let n := scaleNumerator k a b
  losses.map (fun c => denominator^2 * b^4 - c*n^2)

theorem commonEndpoints :
    (scaleNumerator 0 0 1,scaleNumerator 14 0 1) = (1,1) ∧
    (scaleNumerator 0 1 1,scaleNumerator 14 1 1) = (0,0) := by decide

theorem midpointChecks :
    (scaleNumerator 0 1 2,scaleNumerator 14 1 2) = (2,16) ∧
    gramNumerators 0 1 2 = [3500,3564,3564] ∧
    gramNumerators 14 1 2 = [-2800,1296,1296] := by decide

#print axioms graphCertificate
#print axioms weightedLoss
#print axioms encodedMargin
#print axioms commonEndpoints
#print axioms midpointChecks

end WeilPeriodBridge
