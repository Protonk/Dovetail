import Dovetail.JointImage

/- Two clocks started together. Given both readings, produce one time. -/
namespace Clocks
open Dovetail.JointImage

def six (t : Nat) : Fin 6 := ⟨t % 6, by omega⟩
def four (t : Nat) : Fin 4 := ⟨t % 4, by omega⟩

def first : Decoder six := .full Fin.val (by intro a; apply Fin.ext; unfold six; simp)

-- Six more ticks preserve the first reading and toggle the two possibilities
-- for the second. Separate times for the two clocks would lose this condition.
def both : Decoder (joint six four) :=
  first.extend four (fun a b => a.val % 2 = b.val % 2)
    (fun t b => if four t = b then t else t + 6)
    (by intro t; unfold six four; simp)
    (by
      intro a b _ h
      change six (if four a.val = b then a.val else a.val + 6) = six a.val ∧
        four (if four a.val = b then a.val else a.val + 6) = b
      split
      · exact ⟨rfl, by assumption⟩
      · rename_i ne
        have hn : a.val % 4 ≠ b.val := fun e => ne (Fin.ext e)
        constructor <;> apply Fin.ext <;> simp [six, four] <;> omega)

example (a : Fin 6) (b : Fin 4) :
    Attains (joint six four) (a, b) ↔ a.val % 2 = b.val % 2 :=
  (both.correct (a, b)).trans (and_iff_right trivial)

example : both.build (5, 3) = 11 := rfl

-- Each reading occurs. Keeping just the parities loses
-- information about the readings, but it suffices to decide attainability.
example : Attains six 0 ∧ Attains four 1 ∧ ¬ Attains (joint six four) (0, 1) :=
  ⟨⟨0, rfl⟩, ⟨1, rfl⟩, fun h => by
    have bad : (0 : Nat) = 1 := ((both.correct _).mp h).2
    contradiction⟩

def parity (r : Fin 6 × Fin 4) := (r.1.val % 2, r.2.val % 2)

example (r : Fin 6 × Fin 4) :
    Attains (joint six four) r ↔ Attains (parity ∘ joint six four) (parity r) := by
  apply (exact_iff _ _).mpr _ r
  intro t a e
  apply (both.correct _).mpr
  have h := (both.necessary t).2
  exact ⟨trivial, (congrArg Prod.fst e).symm.trans (h.trans (congrArg Prod.snd e))⟩

end Clocks
