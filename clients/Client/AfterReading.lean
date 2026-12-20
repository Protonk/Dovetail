import Dovetail.AfterReading

namespace Client.AfterReading
open Dovetail.AfterReading

-- A first leg of length u and a second of fixed squared length v2.
-- The state is the final point. Four and nine give the example in the text.
def ends (u v2 : Int) := {p : Int × Int // (p.1-u)^2 + p.2^2 = v2}
def sq {u v2 : Int} (p : ends u v2) := p.val.1^2 + p.val.2^2
def east {u v2 : Int} (p : ends u v2) (a : Int) := (p.val.1+a)^2 + p.val.2^2

theorem eastOnly (u v2 : Int) (hu : u ≠ 0) :
    Enough (@sq u v2) (@east u v2) := by
  intro x y h a
  have hx := x.property
  have hy := y.property
  unfold sq at h
  unfold east
  have e : u * (x.val.1-y.val.1) = 0 := by grind
  have p := (Int.mul_eq_zero.mp e).resolve_left hu
  grind

-- A single perpendicular step distinguishes the two mirrors.
def north (p : ends 4 9) (b : Int) := p.val.1^2 + (p.val.2+b)^2
theorem losesNorth : ¬ Enough (@sq 4 9) north :=
  distinguish (x:=⟨(4,3),by decide⟩) (y:=⟨(4,-3),by decide⟩)
    (q:=1) (by decide) (by decide)

-- Cancel the eastward baseline. The nonzero hypothesis on u mattered.
theorem overwrite : ¬ Enough (@sq 0 9) (@east 0 9) :=
  distinguish (x:=⟨(3,0),by decide⟩) (y:=⟨(-3,0),by decide⟩)
    (q:=1) (by decide) (by decide)

-- Two currents in the voltage frame, at fixed real part three.
def meter (i : Int) := (360, 9+i*i)
def load (i k : Int) := 9 + (i+k)^2

theorem losesBranch : ¬ Enough meter load :=
  distinguish (x:=-4) (y:=4) (q:=4) (by decide) (by decide)

theorem branch (i k : Int) : load i k - load (-i) k = 4*i*k := by
  unfold load
  grind

end Client.AfterReading
