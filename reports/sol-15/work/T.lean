import Dovetail.VisibleDimension
open Dovetail.VisibleDimension

theorem stream_invariants (dim : Nat → Nat) (h0 : dim 0 = 7)
    (step : ∀ i, dim (i+1) ≤ dim i ∧ dim (i+1) % 2 = dim i % 2)
    (n : Nat) : dim n ≤ 7 ∧ dim n % 2 = 7 % 2 := by
  induction n with
  | zero => simp [h0]
  | succ i ih =>
    have hs := step i
    omega

theorem visible_four_loss_one (dim : Nat → Nat) (n : Nat)
    (h0 : dim 0 = 7)
    (step : ∀ i, dim (i+1) ≤ dim i ∧ dim (i+1) % 2 = dim i % 2)
    (read : 4 ≤ dim n ∧ dim n ≤ 4 + 1)
    (protect : ∀ i, n ≤ i → 4 ≤ dim i) :
    ∀ m, n ≤ m → dim m = 5 := by
  have inv := stream_invariants dim h0 step n
  have hd : dim n ∈ candidates 7 4 1 :=
    mem_candidates.mpr ⟨inv.1, read.1, read.2, inv.2⟩
  have h5 : 5 ∈ candidates 7 4 1 := by decide
  have eq := unique_of_loss_one hd h5
  intro m hm
  have gap : dim n < 4 + 2 := by omega
  exact (stable step protect gap m hm).trans eq

theorem visible_four_loss_three (dim : Nat → Nat) (n : Nat)
    (h0 : dim 0 = 7)
    (step : ∀ i, dim (i+1) ≤ dim i ∧ dim (i+1) % 2 = dim i % 2)
    (read : 4 ≤ dim n ∧ dim n ≤ 4 + 3)
    (protect : ∀ i, n ≤ i → 4 ≤ dim i) :
    (dim n = 5 ∨ dim n = 7) ∧
    (∀ m, n ≤ m → dim m = 5 ∨ dim m = 7) ∧
    (∀ k, n ≤ k → dim k = 5 → ∀ m, k ≤ m → dim m = 5) := by
  have inv := stream_invariants dim h0 step n
  have hd : dim n ∈ candidates 7 4 3 :=
    mem_candidates.mpr ⟨inv.1, read.1, read.2, inv.2⟩
  have hc := mem_candidates.mp hd
  refine ⟨by omega, ?_, ?_⟩
  · intro m hm
    have invm := stream_invariants dim h0 step m
    have lb := protect m hm
    omega
  · intro k hk h5 m hm
    have gap : dim k < 4 + 2 := by omega
    have bound : ∀ i, k ≤ i → 4 ≤ dim i :=
      fun i hi => protect i (Nat.le_trans hk hi)
    exact (stable step bound gap m hm).trans h5

def dropTomorrow (i : Nat) : Nat := if i ≤ 1 then 7 else 5
def neverDrop (_ : Nat) : Nat := 7

theorem loss_three_counterexample :
    dropTomorrow 0 = 7 ∧
    (∀ i, dropTomorrow (i+1) ≤ dropTomorrow i ∧
      dropTomorrow (i+1) % 2 = dropTomorrow i % 2) ∧
    (4 ≤ dropTomorrow 1 ∧ dropTomorrow 1 ≤ 4 + 3) ∧
    (∀ i, 1 ≤ i → 4 ≤ dropTomorrow i) ∧
    dropTomorrow 2 ≠ dropTomorrow 1 := by
  refine ⟨by decide, ?_, by decide, ?_, by decide⟩
  · intro i
    unfold dropTomorrow
    split <;> split <;> omega
  · intro i _
    unfold dropTomorrow
    split <;> omega

theorem loss_three_constant :
    neverDrop 0 = 7 ∧
    (∀ i, neverDrop (i+1) ≤ neverDrop i ∧
      neverDrop (i+1) % 2 = neverDrop i % 2) ∧
    (4 ≤ neverDrop 1 ∧ neverDrop 1 ≤ 4 + 3) ∧
    (∀ i, 1 ≤ i → 4 ≤ neverDrop i) ∧
    neverDrop 2 = neverDrop 1 := by
  simp [neverDrop]
