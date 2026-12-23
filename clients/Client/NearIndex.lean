import Dovetail.Commission

namespace Client.NearIndex
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem lead (a b h d : R) (e : h=b-a) :
    (a+d<b ↔ d<h) ∧ (a+d=b ↔ d=h) := by grind

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem order (m i A : R) : (m+i)*(A-i^2)-(m-i+1)*(A-(i-1)^2) =
    (2*i-1)*(A-i^2-(m-i+1)) := by grind

theorem rise (u v : R) : 2*(u+v) ≤ 2+u^2+v^2 := by
  have := OrderedRing.sq_nonneg (a:=u-1)
  have := OrderedRing.sq_nonneg (a:=v-1)
  grind

theorem back (x y z h b c : R) (g : -h ≤ x ∧ x ≤ h ∧ -b ≤ y ∧ y ≤ b ∧ -c ≤ z ∧ z ≤ c) :
    -(h+b+2*c) ≤ x-y-2*z ∧ x-y-2*z ≤ h+b+2*c := by grind

theorem crest (n u s : R) (h : 0<n ∧ n*u=1 ∧ n^2*s=1) : u=n*s := by
  by_cases g : u < n*s
  · have := OrderedRing.mul_pos h.1 (show 0 < n*s-u by grind)
    grind
  · by_cases l : n*s < u
    · have := OrderedRing.mul_pos h.1 (show 0 < u-n*s by grind)
      grind
    · grind

theorem errors (x y z : R) (h : 12*(x-y) ≤ 1 ∧ 12*(y-x) ≤ 1 ∧
    12*(y-z) ≤ 1 ∧ 12*(z-y) ≤ 1) : 6*(x-z) ≤ 1 ∧ 6*(z-x) ≤ 1 := by grind

end Client.NearIndex
