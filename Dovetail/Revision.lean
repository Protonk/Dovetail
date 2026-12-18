import Dovetail.Chase

/-!
A display gives a provisional yes or no at every date. A yes means equality
of the two true values. It sees only reports through that date.
-/
namespace Dovetail.Revision

open Bound

abbrev Display := Reports → Nat → Prop

def Online (p : Display) : Prop :=
  ∀ s r t, (∀ i, i ≤ t → s.A i = r.A i ∧ s.B i = r.B i) → (p s t ↔ p r t)

def Learns (p : Display) : Prop :=
  ∀ (s : Reports) a b, s.Sound a b → s.Accumulates → s.Attains a b →
    ∃ n, ∀ t, n ≤ t → (p s t ↔ a = b)

def equalNow : Display := fun s t => s.B t = finite (s.A t)

theorem online : Online equalNow := by
  intro s r t same
  obtain ⟨l, u⟩ := same t (Nat.le_refl _)
  unfold equalNow
  rw [l, u]

theorem learns : Learns equalNow := by
  intro s a b sound acc hit
  obtain ⟨n, l, u⟩ := s.synchronize sound acc hit
  refine ⟨n, fun t h => ?_⟩
  obtain ⟨up, down⟩ := acc n t h
  rw [l] at up
  rw [u] at down
  have la : s.A t = a := Nat.le_antisymm (sound t).1 up
  have ub : s.B t = finite b := by
    have lb := (sound t).2
    cases e : s.B t <;> rw [e] at lb down
    · exact congrArg finite (Nat.le_antisymm down lb)
    · exact False.elim down
  unfold equalNow
  rw [la, ub]
  exact ⟨fun e => (Bound.finite.inj e).symm, fun e => congrArg finite e.symm⟩

-- A single interval of yes answers allows at most two changes, even with missing reports.
theorem interval (s : Reports) (acc : s.Accumulates) {i j k : Nat}
    (ij : i ≤ j) (jk : j ≤ k) (left : equalNow s i) (right : equalNow s k) :
    equalNow s j := by
  obtain ⟨a, b⟩ := acc i j ij
  obtain ⟨c, d⟩ := acc j k jk
  unfold equalNow at *
  rw [left] at b
  rw [right] at d
  cases e : s.B j <;> rw [e] at b d
  · exact congrArg finite (Nat.le_antisymm (Nat.le_trans b a) (Nat.le_trans c d))
  · exact False.elim b

-- The three continuations have constant upper report 1.
private def row (f : Nat → Nat) : Reports := ⟨f, fun _ => finite 1⟩

private theorem finish {p : Display} (ok : Learns p) (f : Nat → Nat) (a k : Nat)
    (inc : ∀ i j, i ≤ j → f i ≤ f j) (cap : ∀ i, f i ≤ a) (hit : f k = a) :
    ∃ t, k ≤ t ∧ (p (row f) t ↔ a = 1) := by
  obtain ⟨n, endAt⟩ := ok (row f) a 1
    (fun i => ⟨cap i, Nat.le_refl 1⟩)
    (fun i j e => ⟨inc i j e, Nat.le_refl 1⟩) ⟨⟨k, hit⟩, 0, rfl⟩
  exact ⟨max k n, Nat.le_max_left _ _, endAt _ (Nat.le_max_right _ _)⟩

-- Every learner has to change twice on some one legal input.
theorem forced (p : Display) (early : Online p) (ok : Learns p) :
    ∃ s : Reports, s.Sound 2 1 ∧ s.Accumulates ∧ s.Attains 2 1 ∧
      ∃ i j k, i < j ∧ j < k ∧ ¬ p s i ∧ p s j ∧ ¬ p s k := by
  obtain ⟨i, _, no⟩ := finish ok (fun _ => 0) 0 0 (by intros; omega) (by intros; omega) rfl
  let f := fun t => if t ≤ i then 0 else 1
  obtain ⟨j, ij, yes⟩ := finish ok f 1 (i+1)
    (by unfold f; intros; split <;> split <;> omega)
    (by unfold f; intro; split <;> omega) (by simp [f])
  let g := fun t => if t ≤ j then f t else 2
  have inc : ∀ a b, a ≤ b → g a ≤ g b := by
    unfold g f
    intros
    repeat' split
    all_goals omega
  have cap : ∀ a, g a ≤ 2 := by
    unfold g f
    intro
    repeat' split
    all_goals omega
  have hit : g (j+1) = 2 := if_neg (by omega)
  obtain ⟨k, jk, last⟩ := finish ok g 2 (j+1) inc cap hit
  refine ⟨row g, fun t => ⟨cap t, Nat.le_refl 1⟩,
    fun a b ab => ⟨inc a b ab, Nat.le_refl 1⟩, ⟨⟨j+1, hit⟩, 0, rfl⟩,
    i, j, k, ij, jk, ?_, ?_, fun h => absurd (last.mp h) (by decide)⟩
  · have agree := early (row g) (row (fun _ => 0)) i
      (fun t ht => ⟨by simp [row, g, f, ht, show t ≤ j by omega], rfl⟩)
    exact fun h => absurd (no.mp (agree.mp h)) (by decide)
  · have agree := early (row g) (row f) j
      (fun t ht => ⟨by simp [row, g, ht], rfl⟩)
    exact agree.mpr (yes.mpr rfl)

end Dovetail.Revision
