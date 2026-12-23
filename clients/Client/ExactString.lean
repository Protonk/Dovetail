import Dovetail.Commission

namespace Client.ExactString
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem root (a b r D : R)
    (h : r^2=D) :
    (1-r)*(a+b*r)=(a - b*D)+(b - a)*r := by grind

theorem pins (L : R)
    (h : 729≤L ∧ L≤904) :
    74^2*L<81*256^2 ∧ 81*256^2<128^2*L := by grind

theorem side (x y : Int)
    (h : x^2=y^2 ∧ ((x≤0 ∧ y≤0) ∨ (0≤x ∧ 0≤y))) :
    x=y := by
  have : (x-y)*(x+y)=0 := by grind
  rcases Int.mul_eq_zero.mp this with h | h <;> omega

theorem diagonal (d x : R)
    (h : 0<d ∧ 8*d^2=1 ∧ (x≤d ∨ 4*x≤1)) :
    1-2*d≤1-2*x := by
  have d1 : 1 ≤ 4*d := by
    by_cases k : 4*d < 1
    · have := OrderedRing.mul_pos (show 0<1-4*d by grind) (show 0<1+4*d by grind)
      grind
    · grind
  grind

end Client.ExactString
