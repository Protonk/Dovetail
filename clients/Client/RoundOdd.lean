import Dovetail.RoundOdd

namespace Client.RoundOdd
open Dovetail.RoundOdd Dovetail.AfterReading

-- Report equality separately on the way from scale 128 back to scale 64.
theorem at31 (x : Rat) : side (quarter x) (63/2) = side x (63/2) := by
  have h := midpoint x 31
  have e : ((31 : Int) : Rat) + 1/2 = 63/2 := by decide +kernel
  rwa [e] at h

-- A nearest quarter, with an explicit tie report. Count in quarters.
def nearest (x : Rat) : Option Int :=
  let k := (4*x).floor
  match side (4*x) (k + 1/2 : Rat) with
  | .lt => some k
  | .eq => none
  | .gt => some (k+1)

-- 31.49 and 31.51 agree to the nearest quarter and straddle 31.50.
theorem losesSide : ¬ Enough nearest (fun x (_ : Unit) => side x (63/2)) :=
  distinguish (x:=3149/100) (y:=3151/100) (q:=()) (by decide +kernel) (by decide +kernel)

-- Even after settling that side, 31.51 and 31.63 give different nearest quarters.
theorem losesNearest : ¬ Enough quarter (fun x (_ : Unit) => nearest x) :=
  distinguish (x:=3151/100) (y:=3163/100) (q:=()) (by decide +kernel) (by decide +kernel)

-- Measure from the lower neighbor in units of the full gap 2^58.
-- The walk is e above its midpoint. A quarter of this gap is 2^56.
theorem walk (e : Rat) :
    side (quarter (1/2 + e/2^58)) (1/2) = side e 0 := by
  have h := midpoint (1/2 + e/2^58) 0
  simp only [Rat.intCast_zero, Rat.zero_add] at h
  rw [h]
  unfold side
  grind

example : quarter (1/2 - 7/2^58) = 1/4 ∧ quarter (1/2 + 9/2^58) = 3/4 := by
  decide +kernel

end Client.RoundOdd
