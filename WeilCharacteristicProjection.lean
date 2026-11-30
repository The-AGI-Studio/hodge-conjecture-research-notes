/- Exact characteristic-class projection arithmetic for Cycle 18. -/
namespace WeilCharacteristicProjection

abbrev Gaussian := Int × Int

def mul (a b : Gaussian) : Gaussian :=
  (a.1 * b.1 - a.2 * b.2, a.1 * b.2 + a.2 * b.1)

def conjugate (a : Gaussian) : Gaussian := (a.1, -a.2)

def plusInt (a : Gaussian) (n : Int) : Gaussian := (a.1 + n, a.2)

def scale (n : Int) (a : Gaussian) : Gaussian := (n * a.1, n * a.2)

def pow (a : Gaussian) : Nat → Gaussian
  | 0 => (1, 0)
  | n + 1 => mul (pow a n) a

def add (a b : Gaussian) : Gaussian := (a.1 + b.1, a.2 + b.2)

def quadratic (coefficient : Int) (z : Gaussian) : Gaussian :=
  plusInt (add (mul z z) (scale coefficient z)) 15625

def q (z : Gaussian) : Gaussian :=
  mul (plusInt z (-125)) (mul (quadratic 150 z) (quadratic 70 z))

def denominator : Int := 57000000000000000

def numerator (z : Gaussian) : Gaussian := mul (plusInt (scale (-9881) z) 609029) (q z)

-- The two input coefficients have common denominator 4.
def a : Gaussian := (2, -1)
def b : Gaussian := (2, 1)
def scaledPure := mul a b
def plusEigen := pow (1, 2) 6
def minusEigen := pow (1, -2) 6
def cubeEigen := mul (pow (1, 2) 3) (pow (1, -2) 3)

def coordinates (plus minus : Gaussian) : Gaussian :=
  (plus.1 + minus.1, minus.2 - plus.2)

-- Use the integral sector weights and represent output columns with denominator 16.
def columns (coefficient : Gaussian) : Gaussian × Gaussian :=
  let plus := mul coefficient (numerator plusEigen)
  let minus := mul coefficient (numerator minusEigen)
  let first := coordinates plus minus
  let second := coordinates (mul plus plusEigen) (mul minus minusEigen)
  ((first.1 / denominator, first.2 / denominator),
   (second.1 / denominator, second.2 / denominator))

def pairDet (vectors : Gaussian × Gaussian) : Int :=
  vectors.1.1 * vectors.2.2 - vectors.1.2 * vectors.2.1

theorem spinorProductCoefficients :
    scaledPure = (5, 0) ∧ mul a a = (3, -4) ∧ mul b b = (3, 4) := by decide

theorem threeEigenvalues :
    plusEigen = (117, 44) ∧ minusEigen = (117, -44) ∧ cubeEigen = (125, 0) := by decide

theorem projectorWeights :
    numerator plusEigen = (denominator, 0) ∧
    numerator minusEigen = (denominator, 0) ∧
    numerator cubeEigen = (0, 0) := by decide

theorem normalizedColumns :
    columns (scale (-1) scaledPure) = ((-10, 0), (-1170, 440)) := by decide

theorem determinantNumerators :
    pairDet (columns (scale (-1) scaledPure)) = -4400 ∧
    -4400 * (16 : Int) = -275 * (16 * 16) := by decide

theorem polarizationCubeControl :
    columns (0, 0) = ((0, 0), (0, 0)) ∧ pairDet (columns (0, 0)) = 0 := by decide

#print axioms spinorProductCoefficients
#print axioms threeEigenvalues
#print axioms projectorWeights
#print axioms normalizedColumns
#print axioms determinantNumerators
#print axioms polarizationCubeControl

end WeilCharacteristicProjection
