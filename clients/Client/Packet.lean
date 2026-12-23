import Std

/-! Independent finite check using *unfolded* integer Lagrange products.
For site i at (i-m)/m multiply the weight by (2m)! 2^(2m).
The full odd product includes a final -1. Omit precisely factor 4m-1-2i.
Index m in the list of charges denotes the additional probe cut. -/
namespace Client.Packet

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

def odds : Nat → Nat
  | 0 => 1
  | n+1 => (2*n+1)*odds n

def weight (m i : Nat) : Int :=
  let choose := fac (2*m) / (fac i * fac (2*m-i))
  let product : Int := - (odds (2*m):Int)
  let reduced := product / (4*(m:Int)-1-2*i)
  if i%2 = 0 then choose*reduced else -(choose*reduced)

def pair (m j : Nat) : Int :=
  if j = 0 then weight m m else weight m (m-j) + weight m (m+j)

/-- d=(2m)², x=(2m times the radius)². Multiply both heights by 288 d^11.
The factor in parentheses is d^7 T₇(1-2x/d). -/
def height (changed : Bool) (d x : Int) : Int :=
  let u := d-2*x
  let h := 288*(d^2-x^2)*d^9
  if changed then h - x*(d-4*x)*(9*d-16*x)*(d-x)*
    (64*u^7-112*u^5*d^2+56*u^3*d^4-7*u*d^6)
  else h

def atRadius (m : Nat) (changed : Bool) (x : Int) := height changed ((2*(m:Int))^2) (x^2)

def prices (m : Nat) : List Int :=
  let inside := (List.range m).map (pair m)
  ((inside.scanl (· + ·) 0).drop 1) ++ [-pair m m]

def bills (m : Nat) (changed : Bool) : List Int :=
  let y := atRadius m changed
  let samples := ((List.range m).map fun (j : Nat) => y (2*(j:Int))) ++ [y (2*(m:Int)-1), y (2*m)]
  (prices m).zipWith (· * ·) (samples.zipWith (· - ·) samples.tail)

def strict (p : List Int) (j : Nat) : Bool :=
  j < p.length && p.zipIdx.all fun (v,i) =>
    i == j || v.natAbs < (p[j]?.getD 0).natAbs

def check (m j k : Nat) : Bool :=
  let a := bills m true
  let b := bills m false
  ((List.range (m+1)).map (pair m)).sum == ((fac (2*m):Int)*2^(2*m)) &&
    a.length == m+1 && b.length == m+1 &&
    a.sum == 0 && b.sum == 0 && strict a j && strict b k

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
theorem retreat : check 63 13 9 = true ∧ check 64 3 9 = true := by decide +kernel


/-- An independent comparison at the two sides of the observed change.
The common weight scale is positive. The second Nat is the denominator. -/
def rungeTerm (m : Nat) (raise : Bool) (w : Int) (i : Nat) : Nat × Nat :=
  let b := (2*m)^2
  let x := (if i = m then 2*m-1 else 2*i)^2
  let y := (if i = m then 2*m else if i+1 = m then 2*m-1 else 2*i+2)^2
  let h := (b+25*x)*(b+25*y)
  let extra := if raise && i == 0 then h else 0
  (w.natAbs*(2500*b*(y-x)+extra), 100*h)

def leads (m : Nat) (raise : Bool) (j : Nat) : Bool :=
  let costs := (prices m).zipIdx.map fun (w,i) => rungeTerm m raise w i
  let (a,b) := costs[j]?.getD (0,0)
  costs.length == m+1 && 0 < b && costs.zipIdx.all fun ((x,y),i) =>
    0 < y && (i == j || x*b < a*y)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 5000000 in
theorem hundredth : leads 139 false 7 = true ∧ leads 139 true 7 = true ∧
    leads 140 false 7 = true ∧ leads 140 true 0 = true := by decide +kernel

end Client.Packet
