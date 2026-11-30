namespace WeilMixedTheta

-- Elements of F_19[i], encoded as r + 19s in the basis (1,i).
abbrev F := Nat
abbrev Point := Nat × Nat × Nat
abbrev EllipticPoint := Option (F × F)

def residue (z : Int) : Nat := (z % 19).toNat
def encode (r s : Int) : F := residue r + 19 * residue s
def real (a : F) : Int := a % 19
def imag (a : F) : Int := a / 19

def add (a b : F) : F := encode (real a + real b) (imag a + imag b)
def neg (a : F) : F := encode (-real a) (-imag a)
def sub (a b : F) : F := add a (neg b)
def mul (a b : F) : F :=
  encode (real a * real b - imag a * imag b) (real a * imag b + imag a * real b)

def powF (a : F) : Nat → F
  | 0 => 1
  | n+1 => mul (powF a n) a

def divF (a b : F) : F :=
  let u := real b
  let v := imag b
  let inverseNorm : Int := ((residue (u*u + v*v))^17 % 19 : Nat)
  mul a (encode (u * inverseNorm) (-v * inverseNorm))

def i : F := 19
def eta : F := 73
def c : F := add 1 i

def polynomial (coefficients : List Int) (t : F) : F :=
  coefficients.foldl (fun acc coefficient => add (mul acc t) (residue coefficient)) 0

def markingPolynomial (x : F) : F :=
  polynomial [1, -12, -26, 52, 1] (mul x x)

-- All coefficient lists here are in ascending degree in t = x^2.
def coeffProd (a b : List Int) (degree : Nat) : Int :=
  (List.range (degree+1)).foldl
    (fun sum k => sum + a.getD k 0 * b.getD (degree-k) 0) 0

def polyProd (a b : List Int) : List Int :=
  (List.range (a.length + b.length - 1)).map (coeffProd a b)

def divisionFactorization : List Int :=
  polyProd [1, -2, 5] [1, 52, -26, -12, 1]

def divisionRecurrence : List Int :=
  let psi3 := [-1, -6, 3]
  let first := polyProd [0, 32, -64, 32] [1, -5, -5, 1]
  let second := polyProd (polyProd psi3 psi3) psi3
  first.zipWith (· - ·) second

def ellipticNeg : EllipticPoint → EllipticPoint
  | none => none
  | some (x, y) => some (x, neg y)

def ellipticAdd : EllipticPoint → EllipticPoint → EllipticPoint
  | none, q => q
  | p, none => p
  | some (x, y), some (u, v) =>
    if x == u && add y v == 0 then none else
      let slope :=
        if x == u then divF (sub (mul 3 (powF x 2)) 1) (mul 2 y)
        else divF (sub v y) (sub u x)
      let w := sub (powF slope 2) (add x u)
      some (w, sub (mul slope (sub x w)) y)

def ellipticMul (p : EllipticPoint) : Nat → EllipticPoint
  | 0 => none
  | n+1 => ellipticAdd p (ellipticMul p n)

def a : EllipticPoint := some (5, 5)
def b : EllipticPoint := some (14, 95)

def onElliptic : EllipticPoint → Bool
  | none => true
  | some (x, y) => powF y 2 == sub (powF x 3) x

def markingGrid : List EllipticPoint :=
  (List.range 5).foldr (fun r rest =>
    ((List.range 5).map fun s => ellipticAdd (ellipticMul a r) (ellipticMul b s)) ++ rest) []

def uniqueCount [BEq α] (values : List α) : Nat :=
  (values.foldl (fun seen item => if seen.contains item then seen else item :: seen) []).length

def onFermat (point : Point) : Bool :=
  let (x, y, z) := point
  add (add (powF x 4) (powF y 4)) (powF z 4) == 0

def quotient (point : Point) : EllipticPoint :=
  let (x, y, z) := point
  let numerator := add (powF z 2) (mul i (powF x 2))
  if y == 0 then
    if numerator == 0 then some (0, 0) else none
  else
    let d := mul (mul eta y) c
    some (divF (mul 2 numerator) (powF d 2), divF (mul (mul 4 z) numerator) (powF d 3))

def witness : List (Point × Point) :=
  [((60, 0, 1), (320, 0, 1)), ((180, 13, 1), (200, 13, 1)),
   ((180, 247, 1), (200, 247, 1)), ((100, 240, 1), (280, 240, 1))]

def splitPair (p q : Point) : Bool :=
  let (x, y, z) := p
  let (u, v, w) := q
  p != q && u == neg x && y == v && z == w && onFermat p && onFermat q

def pullbackFibres (divisors : List (Point × Point)) : List (EllipticPoint × EllipticPoint) :=
  divisors.map fun (p, q) => (quotient p, quotient q)

def requiredFibres : List EllipticPoint :=
  [none, ellipticNeg a, ellipticNeg b, ellipticNeg (ellipticAdd a b)]

theorem fieldScalars :
    mul i i = neg 1 ∧ mul eta eta = i ∧ powF c 4 = neg 4 := by decide

theorem divisionPolynomialCoefficients :
    divisionRecurrence = divisionFactorization ∧
      divisionFactorization = [1, 50, -125, 300, -105, -62, 5] := by decide

theorem controlBasis :
    markingPolynomial 5 = 0 ∧ onElliptic a = true ∧ onElliptic b = true ∧
      b = some (neg 5, mul i 5) ∧ ellipticMul a 5 = none ∧ ellipticMul b 5 = none ∧
      uniqueCount markingGrid = 25 := by decide

theorem witnessCurvePoints : witness.all (fun (p, q) => splitPair p q) = true := by decide

theorem witnessImages :
    pullbackFibres witness = requiredFibres.map (fun pt => (pt, pt)) := by decide

theorem finiteCountInputs :
    (476*477 : Nat)/2 = 113526 ∧ (3*2 : Nat)%5 = 1 := by decide

#print axioms fieldScalars
#print axioms divisionPolynomialCoefficients
#print axioms controlBasis
#print axioms witnessCurvePoints
#print axioms witnessImages
#print axioms finiteCountInputs

end WeilMixedTheta
