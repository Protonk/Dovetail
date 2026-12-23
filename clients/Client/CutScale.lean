import Dovetail.Commission

namespace Client.CutScale
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem fold (s x : R) (h : s=1-2*x^2) :
    27-25*s = 2*(1+25*x^2) := by grind

theorem rates (a b v : R) (h : 0 < b ∧ b < a ∧ 2*a-1 ≤ v ∧ v ≤ 1) :
    2*b-1 ≤ 2*b-v ∧ 2*b-v < 1 := by grind

theorem trial (m h p : R) (g : 64*h^2 ≤ m ∧ m-p ≤ 4*h^2) :
    15*m ≤ 16*p := by grind

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem remainder (v w p s t a b : R) (h : w=2*p*b-v ∧ 2*p=s+t) :
    w-t*b=s*(b-a)-(v-s*a) := by
  rcases h with ⟨rfl, h⟩
  rw [h]
  grind

theorem peak (x y u v e : R) (h : v ≤ u ∧ u-x ≤ e ∧ y-v ≤ e) : y-x ≤ 2*e := by grind

end Client.CutScale
