import Std

/-! Which Ten? §13. Recover a sequence of offsets, given one offset and a
reading at each visit. Each step may keep the offset or change it by the
same involution. Nothing specifies which instruction produced a visit. -/
namespace Dovetail.Exchange

variable {X V : Type} {flip : X → X} {read : X → V}

/-- A verdict from the departure reading and the full destination.
True means the entry was kept. -/
def Correct (flip : X → X) (read : X → V) (judge : V → X → Bool) : Prop :=
  ∀ k, judge (read k) k = true ∧ judge (read k) (flip k) = false

theorem necessary {judge : V → X → Bool} (ok : Correct flip read judge) (k : X) :
    read (flip k) ≠ read k := by
  intro same
  have h := (ok (flip k)).1
  rw [same, (ok k).2] at h
  contradiction

theorem criterion [DecidableEq V] :
    (∃ judge, Correct flip read judge) ↔ ∀ k, read (flip k) ≠ read k := by
  constructor
  · rintro ⟨judge, ok⟩
    exact necessary ok
  · intro apart
    exact ⟨fun v w => decide (read w = v), fun k => by simp [apart k]⟩

/-- There are n steps and n + 1 visits. No restrictions after visit n. -/
def Walk (flip : X → X) (s : Nat → X) (n : Nat) : Prop :=
  ∀ j, j < n → s (j + 1) = s j ∨ s (j + 1) = flip (s j)

theorem pair {s : Nat → X} {n : Nat} (back : ∀ k, flip (flip k) = k)
    (walk : Walk flip s n) {i j : Nat} (hi : i ≤ n) (hj : j ≤ n) :
    s j = s i ∨ s j = flip (s i) := by
  have fromStart (m : Nat) (hm : m ≤ n) : s m = s 0 ∨ s m = flip (s 0) := by
    induction m with
    | zero => exact .inl rfl
    | succ m ih =>
      rcases walk m hm with stay | move
      · rw [stay]
        exact ih (by omega)
      · rw [move]
        rcases ih (by omega) with before | before
        · exact .inr (congrArg flip before)
        · exact .inl (by rw [before, back])
  rcases fromStart i hi with base | base
  · rw [base]
    exact fromStart j hj
  · rw [base, back]
    exact (fromStart j hj).symm

/-- Supply the reading attached to the known visit, then any other reading.
No calibration of the two possible answers is needed. -/
def recover [DecidableEq V] (flip : X → X) (known : X) (here there : V) : X :=
  if here = there then known else flip known

theorem at_visit [DecidableEq V] {s : Nat → X} {n : Nat}
    (back : ∀ k, flip (flip k) = k) (apart : ∀ k, read (flip k) ≠ read k)
    (walk : Walk flip s n) {i j : Nat} (hi : i ≤ n) (hj : j ≤ n) :
    recover flip (s i) (read (s i)) (read (s j)) = s j := by
  rcases pair back walk hi hj with same | other
  · simp [recover, same]
  · simp [recover, other, (apart (s i)).symm]

end Dovetail.Exchange
