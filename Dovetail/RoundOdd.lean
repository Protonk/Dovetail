import Dovetail.AfterReading

/-! Which comparisons survive a change of grid? -/
namespace Dovetail.RoundOdd

/-- Keep integers. Between consecutive integers take the odd one. -/
def toOdd (x : Rat) : Int :=
  if x = (x.floor : Rat) ∨ x.floor % 2 = 1 then x.floor else x.floor + 1

/-- Keep equality separate so the caller can choose how to break ties. -/
def side (x cut : Rat) : Ordering :=
  if x < cut then .lt else if x = cut then .eq else .gt

theorem keeps_integer (n : Int) : toOdd n = n := by
  simp [toOdd, Rat.floor_intCast]

/-- An even mark can be neither crossed nor reached from another input. -/
theorem even (x : Rat) (n : Int) :
    side (toOdd x) ((2*n : Int) : Rat) = side x ((2*n : Int) : Rat) := by
  have below : toOdd x < 2*n ↔ x < ((2*n : Int) : Rat) := by
    rw [← Rat.floor_lt_iff]
    unfold toOdd
    split <;> omega
  have hit : toOdd x = 2*n ↔ x = ((2*n : Int) : Rat) := by
    constructor
    · intro h
      unfold toOdd at h
      split at h
      · rename_i choice
        rcases choice with e | odd
        · rw [← h, ← e]
        · omega
      · omega
    · rintro rfl
      exact keeps_integer _
  simp only [side, Rat.intCast_lt_intCast, Rat.intCast_inj, below, hit]

def quarter (x : Rat) : Rat := (toOdd (4*x) : Rat) / 4

/-- Every midpoint between consecutive integers is an even number of quarters. -/
theorem midpoint (x : Rat) (n : Int) :
    side (quarter x) (n + 1/2 : Rat) = side x (n + 1/2 : Rat) := by
  have h := even (4*x) (2*n+1)
  simp only [Rat.intCast_mul, Rat.intCast_add, Rat.intCast_ofNat] at h
  unfold quarter side
  unfold side at h
  grind

theorem enough : AfterReading.Enough quarter
    (fun x (n : Int) => side x (n + 1/2 : Rat)) :=
  AfterReading.sufficient (fun r n => side r (n + 1/2 : Rat)) midpoint

end Dovetail.RoundOdd
