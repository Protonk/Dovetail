import Std

/-! Does a report that settles the question also tell us who wrote an entry?
The public record includes all observations except the report. -/
namespace Dovetail.Anonymous

variable {X V R W : Type}

/-- Test against every two plays that the reader cannot distinguish. -/
def Settles (see : X → V) (report : X → R) (answer : X → Bool) : Prop :=
  ∀ x y, see x = see y → report x = report y → answer x = answer y

/-- On any public record where both answers still occur, one sufficient
bit is fixed by the answer. The reporting rule can inspect the whole play. -/
theorem spent {see : X → V} {report answer : X → Bool}
    (wins : Settles see report answer) {x y z : X}
    (xy : see x = see y) (xz : see x = see z)
    (agree : answer x = answer y) (diff : answer x ≠ answer z) :
    report x = report y := by
  have a : report x ≠ report z := fun h => diff (wins x z xz h)
  have b : report y ≠ report z :=
    fun h => diff (agree.trans (wins y z (xy.symm.trans xz) h))
  revert a b
  cases report x <;> cases report y <;> cases report z <;> decide

/-- Preserve every possible writer, even if the answer is later disclosed. -/
theorem all_writers {see : X → V} {report answer : X → Bool} {writer : X → W}
    (full : ∀ x e w, ∃ y, see y = see x ∧ answer y = e ∧ writer y = w)
    (wins : Settles see report answer) (x : X) (w : W) :
    ∃ y, see y = see x ∧ report y = report x ∧ answer y = answer x ∧ writer y = w := by
  obtain ⟨y, yv, ye, yw⟩ := full x (answer x) w
  obtain ⟨z, zv, ze, _⟩ := full x (!(answer x)) w
  have diff : answer x ≠ answer z := by rw [ze]; cases answer x <;> decide
  exact ⟨y, yv, (spent wins yv.symm zv.symm ye.symm diff).symm, ye, yw⟩

end Dovetail.Anonymous
