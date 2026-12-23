import Dovetail.Commission

namespace Client.SeamString
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem meter (e x y : R) (h : y=10-e-x) :
    (y ≤ 9 ↔ 1-e ≤ x) ∧ (y<9 ↔ 1-e<x) := by grind

theorem lifted (a h : R) (p : 0 ≤ a ∧ 256*a ≤ 30 ∧ 0 ≤ h ∧ 512*h ≤ 96) :
    a^2+h^2<1 := by
  have := OrderedRing.mul_nonneg (show 0 ≤ 1-2*a by grind) (show 0 ≤ 1+2*a by grind)
  have := OrderedRing.mul_nonneg (show 0 ≤ 1-2*h by grind) (show 0 ≤ 1+2*h by grind)
  grind

theorem visit (z x e d : R) (p : x= -30*z ∧ e=7*z-2 ∧ d=7-24*z) :
    x+23*z= -2-e ∧ x+30*z=0 ∧ x+54*z=7-d := by grind

theorem charge (i u v : Int) (p : 7 ≤ i ∧ i<31 ∧ u=i-6 ∧ v=i+25) :
    v-u=31 ∧ (v=55 ↔ u=24) := by omega

end Client.SeamString
