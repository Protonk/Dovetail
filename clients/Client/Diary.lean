import Dovetail.Commission

namespace Client.Diary
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem pencil (u x e : R)
    (h : 1-u-x ≤ e ∧ x-(1-16*u) ≤ e) : 15*u ≤ 2*e := by grind

theorem change (x y a b : Int)
    (h : 0 ≤ x ∧ x ≤ 1 ∧ 0 ≤ y ∧ y ≤ 1 ∧ 0 ≤ a ∧ a ≤ 1 ∧ 0 ≤ b ∧ b ≤ 1) :
    (x = y ↔ a = b) ↔ ((x = a ∧ y = b) ∨ (x = 1-a ∧ y = 1-b)) := by omega

theorem blocks (k a x y : Int)
    (h : 2 ≤ k ∧ 1 ≤ a ∧ 1 ≤ x ∧ x ≤ a ∧ (k-1)*a < y ∧ y ≤ k*a) :
    (k-2)*a+2 ≤ y+1-x ∧ (y+1-x = (k-2)*a+2 ↔ x = a ∧ y = (k-1)*a+1) := by
  have heq : (k-1)*a = (k-2)*a + a := by grind
  omega

end Client.Diary
