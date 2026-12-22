import Dovetail.Commission

namespace Client.SignSlip
open Lean.Grind Dovetail.Commission
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem parity (i j k : Int)
    (h : 0 ≤ i ∧ i ≤ 1 ∧ 0 ≤ j ∧ j ≤ 1 ∧ i+j=2*k) : i=j := by omega

theorem factor (m : Int) : 3 ∣ 9*m ∧ (3 ∣ 16*m ↔ 3 ∣ m) := by omega

theorem centre [DecidableLT R] (l h x c u : R) (eq : u=2*x-l-h) :
    (h-c ≤ x ∧ x ≤ l+c) ↔ h-l + Dovetail.TwoReadings.magnitude u ≤ 2*c := by
  unfold Dovetail.TwoReadings.magnitude
  split <;> grind

-- A is plus at 11. B is plus at 17. The three rational combinations
-- and the product law supply the possible counts, including both ends.
def change (c : R) :=
  Reversal (Can (fun x => x=0 ∨ x=1 ∨ x=2) (2*c))
    (Can (fun x => x=0 ∨ x=2) (2*c))
    (Can (fun x => x=0 ∨ x=1) (2*c))
    (Can (fun x => x=0) (2*c))

theorem window (c : R) : change c ↔ 1 ≤ 2*c ∧ c < 1 := by
  unfold change Reversal
  rw [triple 0 1 2 _ (by grind) (by grind), pair 0 2 _ (by grind),
      pair 0 1 _ (by grind), single]
  grind

end Client.SignSlip
