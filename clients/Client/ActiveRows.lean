import Dovetail.ActiveRows

/-! The same endpoint as SteinScale.v. Rows can have different lengths. -/
namespace Client.ActiveRows
open Dovetail.ActiveRows

def bounds : Table := [[0,1,-2], [0,-1,1]]
def priced : Table := [-10,0,1] :: bounds

theorem noPrecision (d : Int) : Closes ([d,-1] :: bounds) ↔ Closes bounds :=
  precision_unused (h := 2) (t := [1]) d (by decide) (by unfold Fits; decide +kernel)

theorem equality : Survivor ([20,-1] :: priced) [1,20,10] := by
  unfold Survivor Fits
  decide +kernel

theorem next : Exclusion ([21,-1] :: priced) [1,2,1,0] := by
  constructor
  · simp [priced, bounds, Valid]
  · unfold Axis
    decide +kernel

-- A shorter proposed vector acquires the missing coordinate during the lift.
theorem tight : ¬ Survivor (active bounds [0,2,1]) [1,1] := by
  unfold Survivor Fits
  decide +kernel

theorem padded : Survivor bounds (add [1,1] (scale (copies bounds [1,1]) [0,3,2])) :=
  lift_active rfl (by unfold Fits; decide +kernel) (by unfold Survivor Fits; decide +kernel)

end Client.ActiveRows
