import Dovetail.Commission

namespace Client.AgainSignal
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem outside (u v a b : R) (h : a=6*u ∧ b=6*(u-v)) :
    2*(a-b)=12*v ∧ (2*a=12*v ↔ u=v) := by grind

theorem touch (a b h e : R) (g : a+2*h=b ∧ 0 ≤ h) :
    ((∃ z : R, a-e ≤ z ∧ z ≤ a+e ∧ b-e ≤ z ∧ z ≤ b+e) ↔ h ≤ e) := by
  constructor
  · rintro ⟨z,hz⟩
    grind
  · intro
    exact ⟨a+h, by grind⟩

theorem visit (n : Int) (p : 1 ≤ n) :
    (4*(n+1)^2 < (2*n+1)*(n+8) ↔ n ≤ 4) := by
  by_cases a : n ≤ 4
  · have := Int.mul_nonneg (show 0 ≤ 4-n by omega) (show 0 ≤ 2*n+1 by omega)
    grind
  · have := Int.mul_nonneg (show 0 ≤ n-5 by omega) (show 0 ≤ 2*n+1 by omega)
    grind

theorem repair (x e : R) (p : x^2<1 ∧ e=1-x^2) : e<3*(1-x^2) := by grind

end Client.AgainSignal
