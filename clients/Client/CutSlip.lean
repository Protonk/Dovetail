import Dovetail.Commission

namespace Client.CutSlip
open Lean.Grind Dovetail.Commission
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem reserve (p q w : R) (h : p+q+w=1) : (1-q)-p=w := by grind

theorem lastPiece (a u x : R) (h : 0 ≤ x ∧ x ≤ a+u ∧ u ≤ a) :
    x-a ≤ a ∧ a-x ≤ a := by grind

theorem gap (r x y : R) (h : 0 ≤ x ∧ x ≤ r ∧ 0 ≤ y ∧ y ≤ r) :
    14*r ≤ 15*r+y-x ∧ 15*r+y-x ≤ 16*r := by grind

theorem share (n u w : R) (h : w=n*u ∧ 0 < u) :
    (u ≤ w-u ↔ 2 ≤ n) ∧ n*(w-u)=(n-1)*w := block n u w h.1 h.2

theorem marked (a b x y : R) (h : 2*x ≤ a ∧ b ≤ x ∧ 0 < y) :
    b-y < a-x := by grind

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem readShare (n m : R) : (n-1)*m=(m-1)*n ↔ n=m := by grind

-- One unit is 1/4096 of the slack after the initial prefix. T can
-- have arbitrary further gaps, with its two extreme tails available.
def stages (t : R → Prop) (c : R) :=
  let rest := EitherCut 15 t
  Reversal (Can (EitherCut 3840 (EitherCut 240 rest)) (4096*c))
    (Can (EitherCut 4080 rest) (4096*c))
    (Can (Shift 3840 (EitherCut 240 rest)) (4096*c))
    (Can (Shift 4080 rest) (4096*c))

theorem byTail (t : R → Prop) (ends : Ends t 0 1) (c : R) :
    stages t c ↔ 15 ≤ 16*c ∧ 256*c < 255 := by
  have tail : Ends (EitherCut 15 t) 0 16 := by
    rw [show (16:R)=15+1 by grind]
    exact twoEnds ends (by grind)
  have early : Ends (EitherCut 240 (EitherCut 15 t)) 0 256 := by
    rw [show (256:R)=240+16 by grind]
    exact twoEnds tail (by grind)
  unfold stages Reversal
  dsimp only
  rw [firstCut early (by grind), firstCut tail (by grind), translate, translate,
      firstCut tail (by grind), firstCut ends (by grind)]
  grind

def change (c : R) := ∀ t, Ends t 0 1 → stages t c

theorem window (c : R) : change c ↔ 15 ≤ 16*c ∧ 256*c < 255 := by
  constructor
  · intro all
    have e : Ends (fun x : R => x=0 ∨ x=1) 0 1 := by unfold Ends; grind
    exact (byTail _ e c).mp (all _ e)
  · intro w t e; exact (byTail t e c).mpr w

end Client.CutSlip
