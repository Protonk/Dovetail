import Dovetail.Completeness

/-!
One unknown magnitude z. A released row is k*z ≤ 0. The only checker
asks whether its coefficient is positive. The actual z is zero throughout.
An external process controls when it releases a useful comparison.
-/
namespace Client.Release

def check (k : Nat) : Bool := 0 < k

theorem sound (z k : Nat) (row : k*z ≤ 0) (pass : check k = true) : z = 0 := by
  simp [check] at pass
  exact (Nat.eq_zero_of_not_pos (fun hz => (Nat.not_lt_of_ge row) (Nat.mul_pos pass hz)))

/-- Only the producer depends on p. The reader gets one coefficient. -/
def release (p : Nat → Nat → Bool) (i n : Nat) : Nat := if p i n then 1 else 0

def served (p : Nat → Nat → Bool) :=
  ∀ i, ∃ n, check (release p i n) = true

theorem same_truth (p : Nat → Nat → Bool) (i n : Nat) :
    release p i n * 0 ≤ 0 := by simp

theorem one_bit (p : Nat → Nat → Bool) :
    served p ↔ ∀ i, ∃ n, p i n = true := by
  have same (i n : Nat) : check (release p i n) = p i n := by
    unfold release
    cases p i n <;> decide
  simp only [served, same]

def later (k : Nat) (_i n : Nat) : Bool := k < n

/-- Even a prefix common to *all* inputs doesn't say whether the language
    will get sufficient evidence. No impossibility for a fixed curve follows. -/
theorem identical_prefix (k : Nat) :
    (∀ i n, n ≤ k → release (later k) i n = release (fun _ _ => false) i n) ∧
    served (later k) ∧ ¬ served (fun _ _ => false) := by
  refine ⟨?_, (one_bit _).mpr ?_, ?_⟩
  · intro i n h
    simp [release, later, Nat.not_lt.mpr h]
  · exact fun _ => ⟨k+1, by simp [later]⟩
  · intro total
    obtain ⟨_, bad⟩ := (one_bit _).mp total 0
    contradiction

end Client.Release
