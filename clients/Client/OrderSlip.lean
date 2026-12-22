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

-- x and y record displacements a and b. The common seven marks
-- appear in both products, the remaining two differ.
omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem factors (x y g h s : R)
    (eq : g=1+x+x^3*y ∧ h=(1+x*y)*(1+x^5*y^2) ∧
          s=1+x+x*y+x^6*y^2+x^6*y^3+x^8*y^3+x^9*y^4) :
    g*(h-x^4*y^2)=s+x^2*y+x^3*y ∧
    g*(h-x^2*y)=s+x^4*y^2+x^7*y^3 := by
  rcases eq with ⟨rfl, rfl, rfl⟩
  constructor <;> grind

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
