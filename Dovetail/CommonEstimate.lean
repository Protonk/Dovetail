import Std

/-! Read "high j n x" as "the score of x at stage n exceeds j + 1/2".
The same test (including its parameters) must occur on both sides.
The set of available choices may change with n. -/
namespace Dovetail.CommonEstimate

variable {Choice : Nat → Type} {r a : Nat}
variable (high : (j n : Nat) → Choice n → Prop)

/-- One threshold at the proposed upper value would already suffice. -/
theorem bound
    (lower : ∀ j, j < r → ∃ N, ∀ n, N ≤ n → ∀ x, high j n x)
    (upper : ∀ N, ∃ n, N ≤ n ∧ ∃ x, ¬ high a n x) : r ≤ a := by
  apply Nat.le_of_not_gt
  intro ha
  obtain ⟨N, good⟩ := lower a ha
  obtain ⟨n, hn, x, bad⟩ := upper N
  exact bad (good n hn x)

/-- A coefficient query needs just one cut, without computing the order. -/
theorem vanishes {α : Type} [Zero α] {c : Nat → α} {j : Nat}
    (below : ∀ k, k < a → c k = 0)
    (lower : ∃ N, ∀ n, N ≤ n → ∀ x, high j n x)
    (upper : a ≤ j → ∀ N, ∃ n, N ≤ n ∧ ∃ x, ¬ high j n x) : c j = 0 := by
  apply below
  apply Nat.lt_of_not_ge
  intro ha
  obtain ⟨N, good⟩ := lower
  obtain ⟨n, hn, x, bad⟩ := upper ha N
  exact bad (good n hn x)

end Dovetail.CommonEstimate
