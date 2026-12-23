import Dovetail.Commission

/-! The only restriction on later estimates is their error around one
fixed compatible limit. Index 0 here is the next observation. -/
namespace Dovetail.Stopping
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

def Future (l u : R) (q : Nat → R) (v : Nat → R) : Prop :=
  ∃ s, l ≤ s ∧ s ≤ u ∧ ∀ n, s - q n ≤ v n ∧ v n ≤ s + q n

theorem extend {l u s y : R} {q : Nat → R} (ok : l ≤ s ∧ s ≤ u)
    (pos : ∀ n, 0 ≤ q n) (next : s - q 0 ≤ y ∧ y ≤ s + q 0) :
    ∃ v, Future l u q v ∧ v 0 = y := by
  refine ⟨fun n => if n = 0 then y else s, ⟨s, ok.1, ok.2, ?_⟩, rfl⟩
  intro n
  have := pos n
  dsimp only
  split <;> grind

theorem positive {l u : R} {q : Nat → R} (consistent : l ≤ u)
    (pos : ∀ n, 0 ≤ q n) (largest : ∀ n, q n ≤ q 0) :
    (∀ v, Future l u q v → ∀ n, 0 < v n) ↔ q 0 < l := by
  constructor
  · intro h
    have := pos 0
    obtain ⟨v,hv,at0⟩ := extend (l:=l) (u:=u) (s:=l) (y:=l-q 0)
      (by grind) pos (by grind)
    have := h v hv 0
    grind
  · rintro h v ⟨s,lo,hi,err⟩ n
    have := (err n).1
    have := largest n
    grind

theorem nonpositive {l u : R} {q : Nat → R} (consistent : l ≤ u)
    (pos : ∀ n, 0 ≤ q n) (largest : ∀ n, q n ≤ q 0) :
    (∀ v, Future l u q v → ∀ n, v n ≤ 0) ↔ u + q 0 ≤ 0 := by
  constructor
  · intro h
    have := pos 0
    obtain ⟨v,hv,at0⟩ := extend (l:=l) (u:=u) (s:=u) (y:=u+q 0)
      (by grind) pos (by grind)
    have := h v hv 0
    grind
  · rintro h v ⟨s,lo,hi,err⟩ n
    have := (err n).2
    have := largest n
    grind

theorem radius (l u m r : R) (consistent : l ≤ u)
    (mid : 2*m = l+u) (width : 2*r = u-l) :
    (∀ s, l ≤ s → s ≤ u → s-m ≤ r ∧ m-s ≤ r) ∧
    ∀ x e, (∀ s, l ≤ s → s ≤ u → s-x ≤ e ∧ x-s ≤ e) → r ≤ e := by
  constructor
  · intros; grind
  · intro x e good
    have := (good l (by grind) consistent).2
    have := (good u consistent (by grind)).1
    grind

end Dovetail.Stopping
