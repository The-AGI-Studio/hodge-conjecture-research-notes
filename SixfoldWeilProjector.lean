/- Exact sector arithmetic for the sixfold Weil projector in Cycle 16. -/
namespace SixfoldWeilProjector

abbrev Gaussian := Int × Int

def mul (a b : Gaussian) : Gaussian :=
  (a.1 * b.1 - a.2 * b.2, a.1 * b.2 + a.2 * b.1)

def conjugate (a : Gaussian) : Gaussian := (a.1, -a.2)

def plusInt (a : Gaussian) (n : Int) : Gaussian := (a.1 + n, a.2)

def scale (n : Int) (a : Gaussian) : Gaussian := (n * a.1, n * a.2)

def pow (a : Gaussian) : Nat → Gaussian
  | 0 => (1, 0)
  | n + 1 => mul (pow a n) a

def counts := List.range 7

def eigenvalues (a : Gaussian) : List Gaussian :=
  counts.map (fun k => mul (pow a k) (pow (conjugate a) (6 - k)))

def pascalRow : Nat → List Nat
  | 0 => [1]
  | n + 1 =>
    let row := pascalRow n
    List.zipWith (· + ·) (0 :: row) (row ++ [0])

def multiplicities : List Nat :=
  let row := pascalRow 6
  List.zipWith (· * ·) row row.reverse

def add (a b : Gaussian) : Gaussian := (a.1 + b.1, a.2 + b.2)

def quadratic (coefficient : Int) (z : Gaussian) : Gaussian :=
  plusInt (add (mul z z) (scale coefficient z)) 15625

def q (z : Gaussian) : Gaussian :=
  mul (plusInt z (-125)) (mul (quadratic 150 z) (quadratic 70 z))

def denominator : Int := 57000000000000000

def numerator (z : Gaussian) : Gaussian := mul (plusInt (scale (-9881) z) 609029) (q z)

def projectorValues : List Gaussian := (eigenvalues (1, 2)).map numerator

def iOnlyValues : List Gaussian := (eigenvalues (0, 1)).map (fun z => plusInt (scale (-1) z) 1)

def imageRank (values : List Gaussian) (divisor : Int) : Nat :=
  (List.zip values multiplicities).foldl
    (fun total entry => if entry.1 == (divisor, 0) then total + entry.2 else total) 0

theorem sectorSpectrum :
    eigenvalues (1, 2) = [(117, -44), (-35, 120), (-75, -100), (125, 0),
                         (-75, 100), (-35, -120), (117, 44)] := by decide

theorem sectorDimensions :
    multiplicities = [1, 36, 225, 400, 225, 36, 1] ∧
      multiplicities.foldl (· + ·) 0 = 924 := by decide

theorem projectorOnSevenSectors :
    projectorValues = [(denominator, 0), (0, 0), (0, 0), (0, 0),
                       (0, 0), (0, 0), (denominator, 0)] := by decide

theorem scaledIdempotence :
    (projectorValues.all (fun z => mul z z == scale denominator z)) = true := by decide

theorem imageHasDimensionTwo : imageRank projectorValues denominator = 2 := by decide

theorem iOnlyRetainsMixedSectors :
    iOnlyValues = [(2, 0), (0, 0), (2, 0), (0, 0), (2, 0), (0, 0), (2, 0)] ∧
      imageRank iOnlyValues 2 = 452 := by decide

#print axioms sectorSpectrum
#print axioms sectorDimensions
#print axioms projectorOnSevenSectors
#print axioms scaledIdempotence
#print axioms imageHasDimensionTwo
#print axioms iOnlyRetainsMixedSectors

end SixfoldWeilProjector
