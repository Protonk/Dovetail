import Client.SignSlip
import Client.GaugeSlip
import Client.OrderSlip
import Client.CutSlip

namespace Client.FourSlips
open Lean.Grind Dovetail.Commission
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

/-- A single fixed fraction of each opening span. Each change means
yes/no/yes in one order and yes/yes/yes in the other. -/
theorem window (c : R) :
    (SignSlip.change c ∧ GaugeSlip.change c ∧ OrderSlip.change c ∧ CutSlip.change c) ↔
      15 ≤ 16*c ∧ 256*c < 255 := by
  rw [SignSlip.window, GaugeSlip.window, OrderSlip.window, CutSlip.window]
  grind

end Client.FourSlips
