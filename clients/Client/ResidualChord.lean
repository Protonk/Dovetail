import Dovetail.ResidualChord

namespace Client.Chords
open Dovetail.ResidualChord

def stein : Curve Int := ⟨1, -1, 0, -79, 289⟩
def line (t : Int) : Line Int := ⟨1, -15, t⟩

-- We know the point (4,3). Its displacement from the base is 3.
example : point (line 6) (other stein (line 6) 3) = (38,207) := by decide
example : disc stein (line 6) = disc stein (line (-5)) := by decide
example : point (line (-5)) (other stein (line (-5)) (-8)) = (27,-145) := by decide

-- Retaining only the gap would allow the first displacement on the second line.
example : residual stein (line 6) 3 = 0 ∧ residual stein (line (-5)) 3 ≠ 0 := by decide

-- On a new curve, use a rational point and a slope to certify both intersections.
-- y² = x³ − x, through the origin with slope zero.
def cubic : Curve Rat := ⟨0, 0, 0, -1, 0⟩
def horizontal : Line Rat := ⟨0, 0, 0⟩

example : value cubic (1,0) = 0 ∧ value cubic (-1,0) = 0 := by
  have base : value cubic (horizontal.x, horizontal.y) = 0 := by
    simp [cubic, horizontal, value] <;> grind
  have root : residual cubic horizontal 1 = 0 := by
    simp [cubic, horizontal, residual, sum, prod] <;> grind
  have both := intersections cubic horizontal 1 base root
  have h : other cubic horizontal 1 = -1 := by simp [cubic, horizontal, other, sum] <;> grind
  rw [h] at both
  have a : point horizontal 1 = (1,0) := by simp [point, horizontal] <;> grind
  have b : point horizontal (-1) = (-1,0) := by simp [point, horizontal] <;> grind
  rwa [a,b] at both

-- Without cancellation of four a squared gap can match a false root.
-- This example has smooth reduction at 2 (the y coefficient is 1).
def modTwo : Curve (BitVec 1) := ⟨0, 0, 1, 1, 0⟩
def axis : Line (BitVec 1) := ⟨0, 0, 0⟩
example : (0 - other modTwo axis 0)^2 = disc modTwo axis ∧
    residual modTwo axis 0 ≠ 0 := by decide

end Client.Chords
