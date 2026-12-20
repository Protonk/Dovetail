import Dovetail.GramError

/-! Six evaluations of a ternary quadratic form suffice. Use integers
after clearing denominators. An error budget on the six evaluations
gives a bound on every combination without enumerating the vectors. -/
namespace Dovetail.GramTests
open GramError

def extend (u v w uv uw vw x y z : Int) :=
  u*x*(x-y-z) + v*y*(y-x-z) + w*z*(z-x-y) + uv*x*y + uw*x*z + vw*y*z

theorem recover (a b c d e f x y z : Int) :
    let q := form a b c d e f
    q x y z = extend (q 1 0 0) (q 0 1 0) (q 0 0 1)
      (q 1 1 0) (q 1 0 1) (q 0 1 1) x y z := by
  simp only [form, extend]
  grind

def within (m h : Int) := -m ≤ h ∧ h ≤ m

/-- Apply to a difference of forms. The common budget m is absolute
even on the three sums. -/
theorem six {a b c d e f m : Int}
    (hu : within m a) (hv : within m d) (hw : within m f)
    (huv : within m (a+d+2*b)) (huw : within m (a+f+2*c))
    (hvw : within m (d+f+2*e)) (x y z : Int) :
    within (4*m*(x*x+y*y+z*z)) (form a b c d e f x y z) := by
  unfold within at *
  have h := upper (a:=2*a) (b:=2*b) (c:=2*c) (d:=2*d) (e:=2*e) (f:=2*f)
      (B:=3*m) (C:=3*m) (E:=3*m) (R:=8*m)
      (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) x y z
  have l := upper (a:=-2*a) (b:=-2*b) (c:=-2*c) (d:=-2*d) (e:=-2*e) (f:=-2*f)
      (B:=3*m) (C:=3*m) (E:=3*m) (R:=8*m)
      (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) x y z
  unfold form at *
  grind

/-- Twice the contribution of cross pairs between ±u and ±v. The sum
of their squared lengths is a, the inner product is t, and pij are
the squared distances used as prices. -/
def crossCost (a t p13 p14 p23 p24 : Int) :=
  (a-2*t)*(p13+p24) + (a+2*t)*(p14+p23)

theorem contrast (a t p13 p14 p23 p24 : Int) :
    crossCost a t p13 p14 p23 p24 - crossCost a 0 p13 p14 p23 p24 =
      2*t*(p14+p23-p13-p24) := by
  unfold crossCost
  grind

end Dovetail.GramTests
