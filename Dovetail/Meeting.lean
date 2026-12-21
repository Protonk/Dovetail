import Std

/-! One exact comparison per pass. A pass with agreement everywhere
makes the gap on the next pass constant. The analytic proof of this
input is in Start at the Other End. Pass zero is the common input. -/
namespace Dovetail.Meeting

variable {X : Type} (same : Nat → X → Prop)

/-- Only the zero test on the gap needs to be independent of position. -/
def Transfer : Prop :=
  ∀ k, (∀ x, same k x) → ∀ x y, same (k+1) x → same (k+1) y

/-- Pass i+1 is sampled at site i. The sites can come from the actual
history of play. No restriction on the rule choosing them is needed. -/
theorem through (start : ∀ x, same 0 x) (step : Transfer same)
    (site : Nat → X) (n : Nat) :
    (∀ i, i < n → same (i+1) (site i)) ↔ (∀ i, i ≤ n → ∀ x, same i x) := by
  constructor
  · intro seen i hi
    induction i with
    | zero => exact start
    | succ i ih =>
      intro x
      exact step i (ih (by omega)) (site i) x (seen i hi)
  · exact fun all i hi => all (i+1) hi (site i)

theorem failure (start : ∀ x, same 0 x) (step : Transfer same)
    (site : Nat → X) (n : Nat) (seen : ∀ i, i < n → same (i+1) (site i))
    (miss : ¬ same (n+1) (site n)) : ∀ x, ¬ same (n+1) x := by
  have prev := (through same start step site n).mp seen n (Nat.le_refl _)
  exact fun x eq => miss (step n prev x (site n) eq)

/-- Filter one observer's three integer readings, after any common scaling. -/
def second (a b c : Int) : Int := a - 2*b + c

/-- A common constant k and a slope m drop out of the comparison.
Supply the three gap equations already multiplied by two. -/
theorem recover {a b c d e f k m t : Int}
    (lo : 2*(a-d) = 2*k - 2*m + t)
    (mid : b-e = k)
    (hi : 2*(c-f) = 2*k + 2*m + t) :
    second a b c - second d e f = t := by
  unfold second
  omega

end Dovetail.Meeting
