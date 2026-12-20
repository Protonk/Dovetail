import Dovetail.LocalCosets
open Dovetail.LocalCosets
#synth Lean.Grind.AddCommMonoid (Fin 12)
example : Allows 2 (0 : Fin 12) 4 := ⟨1, by decide⟩
example : Allows 3 (0 : Fin 12) 4 := ⟨2, by decide⟩
example : Allows 3 ((0 : Fin 12) + 0) 8 :=
  double_iff.mpr ⟨4, ⟨1, by decide⟩, by decide⟩
example : Allows 3 ((0 : Fin 12) + 0) 4 :=
  double_iff.mpr ⟨8, ⟨2, by decide⟩, by decide⟩
example : Allows 2 (0 : Fin 12) 4 :=
  forget (n := 2) (show Allows 3 (0 : Fin 12) 4 from ⟨2, by decide⟩)
example : ¬ Allows 3 (0 : Fin 16) 4 := by
  intro ⟨z, hz⟩
  have h : ∀ z : Fin 16, (0 : Fin 16) + times 3 z ≠ 4 := by decide
  exact h z hz
example : ∀ y : Fin 12, Allows 2 0 y ↔ Allows 3 0 y := by
  intro y
  constructor
  · rintro ⟨z, hz⟩
    have h : ∀ z : Fin 12, times 3 (z+z) = times 2 z := by decide
    exact ⟨z+z, by rw [h, hz]⟩
  · exact forget
