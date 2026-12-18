import Dovetail.Chase
open Dovetail Bound

theorem atStop (s : Reports) (a b t : Nat) (h : s.Sound a b)
    (e : s.B t = finite (s.A t)) (guard : a ≤ b) :
    a = s.A t ∧ b = s.A t := by
  obtain ⟨l, u⟩ := s.meeting h t e
  exact ⟨Nat.le_antisymm (Nat.le_trans guard l) u,
    Nat.le_antisymm l (Nat.le_trans u guard)⟩

-- A single early equality can hide a strict gap in the true values.
def late : Reports := ⟨fun t => if t = 0 then 0 else 1, fun _ => finite 0⟩
theorem hidden : late.B 0 = finite (late.A 0) ∧ late.A 1 > 0 ∧ late.Sound 1 0 := by
  refine ⟨rfl, by decide, fun t => ⟨?_, Nat.le_refl 0⟩⟩
  change (if t = 0 then 0 else 1) ≤ 1
  split <;> decide

def short : Reports := ⟨fun _ => 2, fun _ => finite 1⟩

theorem bothShort : short.Sound 3 0 ∧ short.Close 3 0 ∧ ¬ short.Attains 3 0 := by
  refine ⟨fun _ => ⟨Nat.le_succ 2, Nat.zero_le 1⟩, ?_, ?_⟩
  · exact ⟨0, 1, 1, 1, rfl, by decide, by decide, Or.inr (Or.inl (by decide))⟩
  · rintro ⟨⟨t, e⟩, _⟩
    exact absurd (show 2 = 3 from e) (by decide)
