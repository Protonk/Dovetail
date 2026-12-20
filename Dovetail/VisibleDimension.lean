import Std

/-! Recover dimensions when every decrease is even. This is arithmetic on
dimensions. The caller supplies the bound on lost dimensions and parity. -/
namespace Dovetail.VisibleDimension

/-- cap is the starting dimension, seen is the dimension of today's image,
loss is an upper bound on the dimension of the kernel of the reading. -/
def candidates (cap seen loss : Nat) : List Nat :=
  (List.range (cap+1)).filter fun d =>
    decide (seen ≤ d ∧ d ≤ seen + loss ∧ d % 2 = cap % 2)

theorem mem_candidates {d cap seen loss : Nat} :
    d ∈ candidates cap seen loss ↔
    d ≤ cap ∧ seen ≤ d ∧ d ≤ seen + loss ∧ d % 2 = cap % 2 := by
  simp only [candidates, List.mem_filter, List.mem_range, decide_eq_true_eq]
  omega

theorem unique_of_loss_one {a b cap seen : Nat}
    (ha : a ∈ candidates cap seen 1) (hb : b ∈ candidates cap seen 1) : a = b := by
  have h₁ := mem_candidates.mp ha
  have h₂ := mem_candidates.mp hb
  omega

/-- An even drop is impossible if a permanent lower bound is less than
two below the current value. The bound can be supplied by one witness. -/
theorem stable {dim : Nat → Nat} {n lower : Nat}
    (step : ∀ i, dim (i+1) ≤ dim i ∧ dim (i+1) % 2 = dim i % 2)
    (protect : ∀ i, n ≤ i → lower ≤ dim i) (gap : dim n < lower + 2)
    (m : Nat) (later : n ≤ m) : dim m = dim n := by
  induction later with
  | refl => rfl
  | @step i hi ih =>
    change dim (i+1) = dim n
    have step_i := step i
    have bound_i := protect (i+1) (Nat.le.step hi)
    omega

end Dovetail.VisibleDimension
