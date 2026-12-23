import Dovetail.Commission

namespace Client.ExactSignal
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem arrows (x y u v : R)
    (h : x^2+y^2=1 ∧ u^2+v^2=1) :
    (1-x+u)^2+(v - y)^2=3-2*x+2*u - 2*(x*u+y*v) := by grind

theorem debit (v s d K l p w y : R)
    (h : 0≤l ∧ l≤p ∧ 0≤w ∧ 2*w≤2*v - 2*d*s - d^2*K ∧ 2*v - 2*d*s - d^2*K≤2*y) :
    l*w≤p*y := by
  have := OrderedRing.mul_nonneg (show 0 ≤ p-l by grind) (show 0 ≤ w by grind)
  have := OrderedRing.mul_nonneg (show 0 ≤ p by grind) (show 0 ≤ y-w by grind)
  grind

theorem books (x y : Int) :
    y^2-x^2-2*x*(y - x)=(x - y)^2 := by grind

theorem ray (m E T r z : R)
    (h : r≤3+z*T ∧ m*E≤3*r+4*T) :
    m*E≤9+(4+3*z)*T := by grind

end Client.ExactSignal
