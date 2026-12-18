import Dovetail.Chase

/-!
What is dated here is the pair of best reports. The evidence log can keep growing.
The truth of a statement about all later dates is separate from its recognition.
-/
namespace Dovetail.Reports
open Bound
variable (s : Reports) {a b : Nat}

def FixedFrom (t : Nat) : Prop :=
  ∀ u, t ≤ u → s.A u = s.A t ∧ s.B u = s.B t

def Agrees (t : Nat) : Prop := s.B t = finite (s.A t)

theorem fixed_iff (sound : s.Sound a b) (acc : s.Accumulates) (hit : s.Attains a b)
    (t : Nat) : s.FixedFrom t ↔ s.A t = a ∧ s.B t = finite b := by
  have stays : ∀ i, s.A i = a → s.B i = finite b → s.FixedFrom i := by
    intro i ha hb u iu
    obtain ⟨up, down⟩ := acc i u iu
    rw [ha] at up
    rw [hb] at down
    rw [ha, hb]
    refine ⟨Nat.le_antisymm (sound u).1 up, ?_⟩
    have lb := (sound u).2
    cases e : s.B u <;> rw [e] at down lb
    · exact congrArg finite (Nat.le_antisymm down lb)
    · exact False.elim down
  constructor
  · intro fix
    obtain ⟨j, ha, hb⟩ := s.synchronize sound acc hit
    obtain ⟨l, r⟩ := fix (max j t) (Nat.le_max_right _ _)
    obtain ⟨p, q⟩ := stays j ha hb (max j t) (Nat.le_max_left _ _)
    exact ⟨l.symm.trans (p.trans ha), r.symm.trans (q.trans hb)⟩
  · exact fun h => stays t h.1 h.2

-- At an agreement the two missing bounds protect the two entries separately.
theorem protect (sound : s.Sound a b) (acc : s.Accumulates) (hit : s.Attains a b)
    {t : Nat} (meet : s.Agrees t) :
    s.FixedFrom t ↔ a ≤ s.A t ∧ s.A t ≤ b := by
  obtain ⟨lo, hi⟩ := s.meeting sound t meet
  rw [s.fixed_iff sound acc hit, show s.B t = finite (s.A t) from meet]
  constructor
  · rintro ⟨h, u⟩
    exact ⟨Nat.le_of_eq h.symm, Nat.le_of_eq (Bound.finite.inj u)⟩
  · rintro ⟨h, u⟩
    exact ⟨Nat.le_antisymm hi h, congrArg finite (Nat.le_antisymm u lo)⟩

-- Contact alone also allows jumping straight to a strict crossing.
theorem equal_iff (sound : s.Sound a b) (acc : s.Accumulates) (hit : s.Attains a b) :
    a = b ↔ ∃ t, s.Agrees t ∧ s.FixedFrom t := by
  constructor
  · intro eq
    obtain ⟨t, l, u⟩ := s.synchronize sound acc hit
    exact ⟨t, u.trans (congrArg finite (eq.symm.trans l.symm)),
      (s.fixed_iff sound acc hit t).mpr ⟨l, u⟩⟩
  · rintro ⟨t, meet, fix⟩
    obtain ⟨l, u⟩ := (s.fixed_iff sound acc hit t).mp fix
    exact l.symm.trans (Bound.finite.inj (Eq.trans (Eq.symm meet) u))

variable {t u j k : Nat}

-- Bob must have a finite report. Use integers so a negative gap is visible.
theorem signed_slack (sound : s.Sound a b) (atT : s.B t = finite j) :
    ((a : Int) - b) - ((s.A t : Int) - j) =
      ((a - s.A t : Nat) : Int) + ((j - b : Nat) : Int) := by
  obtain ⟨l, r⟩ := sound t
  rw [atT] at r
  change b ≤ j at r
  omega

theorem signed_progress (acc : s.Accumulates) (tu : t ≤ u)
    (atT : s.B t = finite j) (atU : s.B u = finite k) :
    (s.A t : Int) - j ≤ (s.A u : Int) - k := by
  obtain ⟨l, r⟩ := acc t u tu
  rw [atT, atU] at r
  change k ≤ j at r
  omega

-- An independent upper bound matching today's signed lower bound closes the pair.
theorem signed_close (sound : s.Sound a b) (acc : s.Accumulates) (hit : s.Attains a b)
    (atT : s.B t = finite j) :
    s.FixedFrom t ↔ (a : Int) - b ≤ (s.A t : Int) - j := by
  rw [s.fixed_iff sound acc hit, atT, Bound.finite.injEq]
  obtain ⟨l, r⟩ := sound t
  rw [atT] at r
  change b ≤ j at r
  omega

end Dovetail.Reports
