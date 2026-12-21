import Std

/-! Three operations from How Deep? Test integer reachability, measure
the effect of changing two vectors, and bound a search for numerators. -/
namespace Dovetail.Depth

/-- The two allowed columns are (a,b) and (c,d). Counts may be negative. -/
def Reaches (a b c d x y : Int) : Prop :=
  ∃ i j : Int, a*i + c*j = x ∧ b*i + d*j = y

theorem reaches (a b c d x y : Int) (h : a*d - b*c ≠ 0) :
    Reaches a b c d x y ↔
      (a*d - b*c) ∣ (d*x - c*y) ∧ (a*d - b*c) ∣ (a*y - b*x) := by
  constructor
  · rintro ⟨i, j, rfl, rfl⟩
    exact ⟨⟨i, by grind⟩, ⟨j, by grind⟩⟩
  · rintro ⟨⟨i, hi⟩, ⟨j, hj⟩⟩
    refine ⟨i, j, Int.eq_of_mul_eq_mul_left h ?_, Int.eq_of_mul_eq_mul_left h ?_⟩
    · calc
        _ = a*((a*d - b*c)*i) + c*((a*d - b*c)*j) := by grind
        _ = _ := by rw [← hi, ← hj]; grind
    · calc
        _ = b*((a*d - b*c)*i) + d*((a*d - b*c)*j) := by grind
        _ = _ := by rw [← hi, ← hj]; grind

section
variable {R : Type} [Lean.Grind.CommRing R]

/-- Evaluate a symmetric bilinear form on the columns (a,b) and (c,d). -/
def pair (p q r a b c d : R) := p*a*c + q*(a*d + b*c) + r*b*d

/-- No orthogonality or independence hypothesis is needed for this identity. -/
theorem area (p q r a b c d : R) :
    pair p q r a b a b * pair p q r c d c d - pair p q r a b c d ^ 2 =
      (a*d - b*c)^2 * (p*r - q^2) := by
  unfold pair
  grind

end

/-- Bound a search for m using only an upper ratio and an index ceiling. -/
theorem cutoff {m i cap upper stop : Nat}
    (hi : i ≤ cap) (ratio : m*m ≤ upper*(i*i))
    (outside : upper*(cap*cap) < stop*stop) : m < stop := by
  apply Nat.lt_of_not_le
  intro h
  exact Nat.not_le_of_lt outside (Nat.le_trans (Nat.mul_le_mul h h)
    (Nat.le_trans ratio (Nat.mul_le_mul_left _ (Nat.mul_le_mul hi hi))))

end Dovetail.Depth
