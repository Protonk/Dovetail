import Std

/-!
The observer receives the magnitudes of later entries in an integer
recurrence. Which earlier entry was zero? The inputs from modular symbols
and the identities of weighted integrals are separate mathematical claims.
-/
namespace Dovetail.Unsigned

def next (a b : Int) : Int := -4*b - 5*a

def recover (u v w : Nat) : Int :=
  (↑(w*w) : Int) - 11*↑(v*v) + 55*↑(u*u)

theorem square (a b c d : Int) (h : c = next a b) (k : d = next b c) :
    recover b.natAbs c.natAbs d.natAbs = 125*a*a := by
  simp only [recover, Int.natAbs_mul_self]
  subst d
  subst c
  unfold next
  grind

theorem zero_iff (a b c d : Int) (h : c = next a b) (k : d = next b c) :
    recover b.natAbs c.natAbs d.natAbs = 0 ↔ a = 0 := by
  rw [square a b c d h k]
  simp [Int.mul_eq_zero]

-- Can two absolute reports hide a zero? The receiver has no upper
-- bound on earlier integers and sees neither of the two signs.
def possible (u v : Nat) (a : Int) : Prop :=
  ∃ b : Int, b.natAbs = u ∧ (next a b).natAbs = v

theorem ambiguous (u v : Nat) :
    (possible u v 0 ∧ ∃ a, a ≠ 0 ∧ possible u v a) ↔
      0 < u ∧ 5 ∣ u ∧ v = 4*u := by
  constructor
  · rintro ⟨⟨b, hb, hc⟩, a, ne, t, ht, hd⟩
    unfold next at hc hd
    omega
  · rintro ⟨pos, ⟨k, rfl⟩, rfl⟩
    refine ⟨⟨5*(k : Int), ?_, ?_⟩, 8*(k : Int), ?_, -5*(k : Int), ?_, ?_⟩ <;>
      (try unfold next) <;> omega

end Dovetail.Unsigned
