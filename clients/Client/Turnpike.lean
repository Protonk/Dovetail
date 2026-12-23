import Client.MarkFile
import Client.GridLabel
import Client.MarkBill

namespace Client.Turnpike
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

/-- x is any optimal marked centre on one of the listed rulers.
    The actual price p is within e of its grid price q. -/
theorem cut (x t b : Int) (p q e : R)
    (row : MarkBill.bill t b) (centre : max x (17-x) = b)
    (units : (b = 9 ∧ q = 9) ∨ (b = 10 ∧ q = 10))
    (close : 2*e < 1 ∧ q-e ≤ p ∧ p ≤ q+e) :
    (2*p < 19 ↔ t = 0) ∧ (t = 0 ↔ x = 8 ∨ x = 9) := by
  have hc := MarkFile.centre x
  have ht := (MarkBill.classes t b).mp row
  have hg := GridLabel.transfer p q e (by grind)
  constructor
  · grind
  · omega

end Client.Turnpike
