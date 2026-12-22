import Dovetail.TwoReadings

namespace Client.Fifth
open Lean.Grind Dovetail.TwoReadings

variable {R : Type} [CommRing R]

theorem readings (K x l m r : R) (h : l=K+x ∧ m=K ∧ r=K+x) :
    r-l=0 ∧ l-2*m+r=2*x := by grind

theorem reprice (a c u w t : R) :
    (2*a)*(2*u)+c*(4*w)+4*t = 4*(a*u+c*w+t) := by grind

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

theorem nearest (u : R) : 25*u ≤ 3 ↔ (25*u)^2 ≤ (25*u-6)^2 := by
  rw [show (25*u-6)^2 = (25*u)^2 - 12*(25*u) + 36 by grind]
  grind

theorem price [DecidableLT R] (A C b x : R) (h : b = 2*x) :
    A ≤ C*magnitude x ↔ 2*A ≤ C*magnitude b := by
  have e : magnitude b = 2*magnitude x := by unfold magnitude; split <;> split <;> grind
  rw [e, show C*(2*magnitude x)=2*(C*magnitude x) by grind]
  grind

end Client.Fifth
