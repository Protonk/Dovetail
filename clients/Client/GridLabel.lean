import Dovetail.Commission

namespace Client.GridLabel
open Lean.Grind Dovetail.TwoReadings
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem residual [DecidableLT R] (r s e : R)
    (h : 6*e < 1 ∧ (r = 0 ∨ 1 ≤ magnitude r) ∧ r-3*e ≤ s ∧ s ≤ r+3*e) :
    magnitude s ≤ 3*e ↔ r = 0 := by
  unfold magnitude at *
  split at h <;> split <;> grind

theorem transfer (p q e : R)
    (h : 2*e < 1 ∧ (q = 9 ∨ q = 10) ∧ q-e ≤ p ∧ p ≤ q+e) :
    2*p < 19 ↔ q = 9 := by grind

end Client.GridLabel
