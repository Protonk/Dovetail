import Dovetail.Commission

namespace Client.SeamSignal
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem budget (q w v t : R) (p : q*w ≤ v+t ∧ v<q*w) : 0<t := by grind

theorem pitch (z e d : R)
    (p : 9<31*z ∧ 24*z<7 ∧ e=7*z-2 ∧ d=7-24*z) :
    0<d ∧ d<e ∧ e<1 ∧ 24*e+7*d=1 := by grind

theorem width (g e y : R) (p : 0 ≤ y ∧ g-e ≤ y ∧ (y=0 ∨ y=g-e)) :
    (y=0 ↔ g ≤ e) ∧ (0<y ↔ e<g) := by grind

theorem mass (c h w : R) (p : h ≤ w ∧ 1-h<c) : 1<c+w := by grind

end Client.SeamSignal
