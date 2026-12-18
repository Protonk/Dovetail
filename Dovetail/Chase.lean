import Std

/-!
External obligations for the intended interpretation (notes/arithmetic.md):
MW and Height give sound, attainable tuple bounds. Modularity, LocalData
and Tail give sound, attainable derivative bounds. The timetable covers each job.
None is asserted here. The streams need no hypothesis relating a to b.
-/
namespace Dovetail

inductive Bound where
  | finite (n : Nat)
  | missing
  deriving DecidableEq

open Bound
instance : LE Bound where
  le x y := match x, y with
    | _, missing => True
    | missing, finite _ => False
    | finite n, finite m => n ≤ m

theorem above (n : Nat) : finite n ≤ missing ∧ ¬ missing ≤ finite n :=
  ⟨True.intro, id⟩

theorem chain {x y z : Bound} (p : x ≤ y) (q : y ≤ z) : x ≤ z := by
  cases x <;> cases y <;> cases z <;> first
    | exact True.intro
    | exact False.elim p
    | exact False.elim q
    | exact Nat.le_trans p q

structure Reports where
  A : Nat → Nat
  B : Nat → Bound

namespace Reports
variable (s : Reports) {a b : Nat}

def Sound (a b : Nat) := ∀ t, s.A t ≤ a ∧ finite b ≤ s.B t
def Accumulates := ∀ i j : Nat, i ≤ j → s.A i ≤ s.A j ∧ s.B j ≤ s.B i
def Attains (a b : Nat) := (∃ i, s.A i = a) ∧ ∃ j, s.B j = finite b
def Joint (a b : Nat) := ∃ t, s.A t = a ∧ s.B t = finite b
def Safe := ∀ t, finite (s.A t) ≤ s.B t
def Contact := ∃ t, s.B t ≤ finite (s.A t)

theorem noCross (h : s.Sound a b) (e : a ≤ b) : s.Safe :=
  fun t => chain (x := finite (s.A t)) (y := finite b)
    (Nat.le_trans (h t).1 e) (h t).2

theorem fromContact (h : s.Sound a b) (e : s.Contact) : b ≤ a := by
  obtain ⟨t, ht⟩ := e
  exact Nat.le_trans (chain (h t).2 ht) (h t).1

theorem meeting (h : s.Sound a b) (t : Nat) (e : s.B t = finite (s.A t)) :
    b ≤ s.A t ∧ s.A t ≤ a := by
  have u := (h t).2
  rw [e] at u
  exact ⟨u, (h t).1⟩

theorem crossing (h : s.Sound a b) (t k : Nat)
    (e : s.B t = finite k) (p : k < s.A t) : b < a := by
  have u := (h t).2
  rw [e] at u
  exact Nat.lt_of_le_of_lt u (Nat.lt_of_lt_of_le p (h t).1)

-- Separate attainment dates suffice if both records retain their best evidence.
theorem synchronize (h : s.Sound a b) (m : s.Accumulates)
    (r : s.Attains a b) : s.Joint a b := by
  obtain ⟨⟨i, hi⟩, ⟨j, hj⟩⟩ := r
  let t := max i j
  have l := (m i t (Nat.le_max_left i j)).1
  have u := (m j t (Nat.le_max_right i j)).2
  rw [hi] at l
  rw [hj] at u
  refine ⟨t, Nat.le_antisymm (h t).1 l, ?_⟩
  have v := (h t).2
  cases e : s.B t <;> rw [e] at u v
  · exact congrArg finite (Nat.le_antisymm u v)
  · exact False.elim u

-- These are the expensive directions. Just one common date is sufficient.
theorem fromSafe (r : s.Joint a b) (e : s.Safe) : a ≤ b := by
  obtain ⟨t, l, u⟩ := r
  have p := e t
  rw [l, u] at p
  exact p

theorem toContact (r : s.Joint a b) (e : b ≤ a) : s.Contact := by
  obtain ⟨t, l, u⟩ := r
  exact ⟨t, by rw [l, u]; exact e⟩

theorem chase (h : s.Sound a b) (m : s.Accumulates) (r : s.Attains a b) :
    (a ≤ b ↔ s.Safe) ∧ (b ≤ a ↔ s.Contact) :=
  let j := s.synchronize h m r
  ⟨⟨s.noCross h, s.fromSafe j⟩, ⟨s.toContact j, s.fromContact h⟩⟩

-- An error budget can replace exact hits and monotonicity.
-- At a tie it must vanish. Otherwise stay strictly inside the true gap.
def Close (a b : Nat) := ∃ t k x y : Nat,
  s.B t = finite k ∧ a ≤ s.A t + x ∧ k ≤ b + y ∧
  (x + y = 0 ∨ x + y < a - b ∨ x + y < b - a)

theorem approximate (h : s.Sound a b) (r : s.Close a b) :
    (a ≤ b ↔ s.Safe) ∧ (b ≤ a ↔ s.Contact) := by
  obtain ⟨t, k, x, y, ht, l, u, gap⟩ := r
  refine ⟨⟨s.noCross h, ?_⟩, ⟨?_, s.fromContact h⟩⟩
  · intro safe
    have p := safe t
    rw [ht] at p
    change s.A t ≤ k at p
    omega
  · intro le
    refine ⟨t, ?_⟩
    rw [ht]
    change k ≤ s.A t
    omega

end Reports
end Dovetail
