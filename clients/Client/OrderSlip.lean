import Dovetail.Commission

namespace Client.OrderSlip
open Lean.Grind Dovetail.Commission
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem crossing (c : R) :
    (400-c ≤ 144 ∧ 144 ≤ 16+c) ↔ 256 ≤ c := by grind

theorem opening (x : R) (h : x ≤ 400 ∨ 484 ≤ x) :
    468 ≤ x-16 ∨ 468 ≤ 900-x := by grind

theorem marks (x y : R) (h : (x ≤ 5 ∨ 10 ≤ x) ∧ (y ≤ 8 ∨ 10 ≤ y)) :
    (10 ≤ 17-x ∨ 10 ≤ x) ∧ (9 ≤ 17-y ∨ 9 ≤ y) := by grind

-- Project the surviving slips to order only after applying exclusions.
def change (c : R) :=
  Reversal (Can (fun x => x=16 ∨ x=144 ∨ x=400) (384*c))
    (Can (fun x => x=16 ∨ x=400) (384*c))
    (Can (fun x => x=16 ∨ x=144) (384*c))
    (Can (fun x => x=16) (384*c))

theorem window (c : R) : change c ↔ 2 ≤ 3*c ∧ c < 1 := by
  unfold change Reversal
  rw [triple 16 144 400 _ (by grind) (by grind), pair 16 400 _ (by grind),
      pair 16 144 _ (by grind), single]
  grind

end Client.OrderSlip
