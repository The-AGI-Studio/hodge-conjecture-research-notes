import Lean

/- Cycle 43. Encoded tangent-line and length arithmetic for Cycle 42. -/
namespace WeilThetaTriple

-- The two encodings are r + 19s for r + si, and a + 361b for a + bw.
def addBase (a b : Int) : Int :=
  (a % 19 + b % 19) % 19 + 19 * ((a / 19 + b / 19) % 19)

def negBase (a : Int) : Int :=
  (- (a % 19)) % 19 + 19 * ((- (a / 19)) % 19)

def mulBase (a b : Int) : Int :=
  let r := a % 19
  let s := a / 19
  let u := b % 19
  let v := b / 19
  (r * u - s * v) % 19 + 19 * ((r * v + s * u) % 19)

def add (a b : Int) : Int :=
  addBase (a % 361) (b % 361) + 361 * addBase (a / 361) (b / 361)

def neg (a : Int) : Int :=
  negBase (a % 361) + 361 * negBase (a / 361)

def mul (a b : Int) : Int :=
  let r := a % 361
  let s := a / 361
  let u := b % 361
  let v := b / 361
  addBase (mulBase r u) (mulBase 20 (mulBase s v)) +
    361 * addBase (mulBase r v) (mulBase s u)

def sub (a b : Int) : Int := add a (neg b)
def cube (a : Int) : Int := mul (mul a a) a
def fourth (a : Int) : Int := mul (cube a) a
def conjugate (a : Int) : Int := a % 361 + 361 * negBase (a / 361)

abbrev Coordinates := Int × Int × Int

def coordsConjugate : Coordinates → Coordinates
  | (x, y, z) => (conjugate x, conjugate y, conjugate z)

def onCurve : Coordinates → Bool
  | (x, y, z) => add (add (fourth x) (fourth y)) (fourth z) == 0

def cross : Coordinates → Coordinates → Coordinates
  | (x, y, z), (u, v, w) =>
    (sub (mul y w) (mul z v), sub (mul z u) (mul x w), sub (mul x v) (mul y u))

def dot : Coordinates → Coordinates → Int
  | (x, y, z), (u, v, w) => add (add (mul x u) (mul y v)) (mul z w)

def rawLine (first second : Coordinates) : Coordinates :=
  if first == second then (cube first.1, cube first.2.1, cube first.2.2)
  else cross first second

structure LineCertificate where
  first : Coordinates
  second : Coordinates
  normal : Coordinates

def checkLine (cert : LineCertificate) : Bool :=
  let a := cert.first
  let b := cert.second
  let zero : Coordinates := (0, 0, 0)
  let raw := rawLine a b
  let split := coordsConjugate a == a && coordsConjugate b == b
  let conjugatePair := coordsConjugate a == b && coordsConjugate b == a
  onCurve a && onCurve b && (split || conjugatePair) &&
    raw != zero && cert.normal != zero && cross raw cert.normal == zero

def tripleCertificates : List (LineCertificate × LineCertificate × LineCertificate) := [
  (⟨(3, 160, 1), (93, 333, 1), (1, 223, 182)⟩,
   ⟨(207, 78, 1), (253, 360, 1), (1, 71, 81)⟩,
   ⟨(23132, 113359, 1), (114104, 23831, 1), (1, 282, 101)⟩),
  (⟨(32578, 101578, 1), (104778, 35876, 1), (1, 19, 223)⟩,
   ⟨(47462, 89882, 1), (90060, 48006, 1), (1, 247, 120)⟩,
   ⟨(19, 95, 1), (228, 152, 1), (1, 9, 209)⟩),
  (⟨(15, 15, 1), (15, 15, 1), (1, 1, 8)⟩,
   ⟨(23, 346, 1), (23, 346, 1), (1, 64, 250)⟩,
   ⟨(44, 136, 1), (329, 231, 1), (1, 16, 3)⟩),
  (⟨(160, 57, 1), (304, 217, 1), (1, 342, 217)⟩,
   ⟨(3, 160, 1), (217, 3, 1), (1, 149, 115)⟩,
   ⟨(20, 253, 1), (200, 247, 1), (1, 220, 342)⟩),
  (⟨(39713, 26563, 1), (97473, 111037, 1), (1, 312, 203)⟩,
   ⟨(29601, 67160, 1), (108299, 70048, 1), (1, 49, 227)⟩,
   ⟨(91, 323, 1), (358, 58, 1), (1, 302, 221)⟩),
  (⟨(21545, 77875, 1), (116127, 59825, 1), (1, 314, 212)⟩,
   ⟨(59825, 116127, 1), (77875, 21545, 1), (1, 150, 354)⟩,
   ⟨(22862, 12563, 1), (114556, 125195, 1), (1, 208, 149)⟩)
]

def determinant (data : LineCertificate × LineCertificate × LineCertificate) : Int :=
  dot data.1.normal (cross data.2.1.normal data.2.2.normal)

def controlFirst : LineCertificate := ⟨(60, 0, 1), (73, 0, 1), (0, 1, 0)⟩
def controlSecond : LineCertificate := ⟨(60, 0, 1), (307, 0, 1), (0, 1, 0)⟩

set_option maxRecDepth 10000 in
theorem rationalDivisorLines :
    tripleCertificates.all (fun (a, b, c) => checkLine a && checkLine b && checkLine c) = true := by
  decide

set_option maxRecDepth 10000 in
theorem tripleDeterminants :
    tripleCertificates.map determinant = [212, 39, 349, 308, 250, 112] ∧
    tripleCertificates.all (fun cert => determinant cert != 0) = true := by
  decide

theorem controlLines :
    checkLine controlFirst = true ∧ checkLine controlSecond = true ∧
    cross controlFirst.normal controlSecond.normal = (0, 0, 0) := by
  decide

theorem residualLength : tripleCertificates.length = 6 ∧ 3 * 2 * 1 - tripleCertificates.length = 0 := by
  decide

theorem frobeniusArithmetic :
    (361 + 1 - 400 : Int) = -38 ∧ 361 + 19 * (-38 : Int) + 19^2 = 0 ∧
    (-19 : Int) % 2 = 1 ∧ fourth 73 = neg 1 := by
  decide

#print axioms rationalDivisorLines
#print axioms tripleDeterminants
#print axioms controlLines
#print axioms residualLength
#print axioms frobeniusArithmetic

end WeilThetaTriple
