import Dovetail.Commission

namespace Client.GaugeSlip
open Lean.Grind Dovetail.Commission
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem contrast (e r : R) :
    2*((1+(7-e)*(1+r)^2+e*(1+r)^2)-(1+(7-e)*(1-r)^2+e*(1-r)^2))=56*r := by
  grind

theorem signed [DecidableLT R] (e x u : R) (h : x=14-2*e ∧ u=2*e-1) :
    Dovetail.TwoReadings.magnitude u = 1 ↔ x=12 ∨ x=14 := by
  unfold Dovetail.TwoReadings.magnitude
  split <;> grind

theorem precision (p q u x e : R) (h : p+u ≤ q ∧ x-p ≤ e ∧ q-x ≤ e) :
    u ≤ 2*e := by grind

-- Quote the true slope at one. The check mark is on the error ruler.
def change (c : R) :=
  Reversal (Can (fun x => x=12 ∨ x=13 ∨ x=14) (2*c))
    (Can (fun x => x=12 ∨ x=14) (2*c))
    (Can (fun x => x=13 ∨ x=14) (2*c))
    (Can (fun x => x=14) (2*c))

theorem window (c : R) : change c ↔ 1 ≤ 2*c ∧ c < 1 := by
  unfold change Reversal
  rw [triple 12 13 14 _ (by grind) (by grind), pair 12 14 _ (by grind),
      pair 13 14 _ (by grind), single]
  grind

end Client.GaugeSlip
