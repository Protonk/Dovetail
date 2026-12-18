import Dovetail.Reader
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

namespace Mixed
open Dovetail.Reader

-- The two choices ask for the coefficient tuple modulo n+1 or cap at depth n+1.
-- Replies can be encoded as lists of naturals. See notes/delay.md for the input.
abbrev Query := Bool × Nat

private theorem ceiling (qs : List Query) : ∃ n, ∀ q ∈ qs, q.2 ≤ n := by
  induction qs with
  | nil => exact ⟨0, by simp⟩
  | cons x xs ih =>
    obtain ⟨n, bound⟩ := ih
    refine ⟨max x.2 n, fun q h => ?_⟩
    rcases List.mem_cons.mp h with rfl | hm
    · exact Nat.le_max_left _ _
    · exact Nat.le_trans (bound _ hm) (Nat.le_max_right _ _)

theorem oneFoil {X : Type} (rank : X → Nat)
    (see : X → Query → List Nat) (target : X)
    (foils : ∀ n, ∃ x, rank x = 0 ∧ ∀ q : Query, q.2 ≤ n → see x q = see target q)
    (rules : List (Rule Query (List Nat)))
    (runs : ∀ next ∈ rules, Ends next (see target) [] true) :
    ∃ x, rank x = 0 ∧ ∀ next ∈ rules, Ends next (see x) [] true := by
  obtain ⟨qs, replay⟩ := jointUse rules runs
  obtain ⟨n, bound⟩ := ceiling qs
  obtain ⟨x, zero, agree⟩ := foils n
  exact ⟨x, zero, replay _ (fun q h => agree q (bound q h))⟩

theorem obstruction {X : Type} (rank : X → Nat)
    (see : X → Query → List Nat) (target : X)
    (foils : ∀ n, ∃ x, rank x = 0 ∧ ∀ q : Query, q.2 ≤ n → see x q = see target q)
    (next : Rule Query (List Nat))
    (sound : ∀ x, Ends next (see x) [] true → rank x > 0) :
    ¬ Ends next (see target) [] true := by
  intro run
  obtain ⟨x, zero, accept⟩ := oneFoil rank see target foils [next] (by simpa using run)
  exact Nat.ne_of_gt (sound x (accept next List.mem_cons_self)) zero

end Mixed
