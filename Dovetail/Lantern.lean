import Dovetail.TwoReadings

/-! Work with Gram entries, before choosing a surface or a frame. -/
namespace Dovetail.Lantern
open Lean.Grind
variable {R : Type} [CommRing R]

def chord (p c q t : R) := p + 2*c*t + q*t^2

theorem remainder (p c q t : R) :
    (1+t)^2*p - chord p c q t - t*(p-2*c+q) = t*(1+t)*(p-q) := by
  unfold chord
  grind

theorem equalSteps (p c t : R) :
    (1+t)^2*p - chord p c p t = t*(p-2*c+p) := by
  have := remainder p c p t
  grind

theorem actualLength (u v c t : R) :
    (u+t*v)^2 - chord (u^2) c (v^2) t = t*((u^2-2*c+v^2)-(u-v)^2) := by
  unfold chord
  grind

theorem endpoint (p c t : R) :
    chord p c p t = (1-t)^2*p + t*(2*p+2*c) := by
  unfold chord
  grind

theorem whole (m a h : R) :
    m^2*(a^2+h^2) - (m*h)^2 = (m*a)^2 := by grind

theorem clearance (r : R) : (8+r)^2-64 = r*(16+r) := by grind

/-- An event at k buys an agreement exactly two visits later. -/
def agrees (event : Nat → Prop) (j : Nat) :=
  j = 1 ∨ ∃ k, event k ∧ j = k+2

def last (event : Nat → Prop) (j : Nat) :=
  agrees event j ∧ ∀ i, agrees event i → i ≤ j

theorem atOne (event : Nat → Prop) :
    last event 1 ↔ ¬ ∃ k, event k := by
  constructor
  · rintro ⟨_,stop⟩ ⟨k,h⟩
    have := stop (k+2) (.inr ⟨k,h,rfl⟩)
    omega
  · exact fun never => ⟨.inl rfl, fun i h => by
      rcases h with rfl | ⟨k,h,_⟩
      · exact Nat.le_refl _
      · exact False.elim (never ⟨k,h⟩)⟩

theorem atEvent (event : Nat → Prop) (k : Nat) (hit : event k)
    (only : ∀ n, event n → n=k) : last event (k+2) := by
  refine ⟨.inr ⟨k,hit,rfl⟩, ?_⟩
  rintro i (rfl | ⟨n,h,rfl⟩)
  · omega
  · rw [only n h]
    exact Nat.le_refl _

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

theorem productSign (a b : R) (pos : 0 < b) : 0 ≤ a*b ↔ 0 ≤ a := by
  constructor
  · intro h
    by_cases neg : a < 0
    · have := OrderedRing.mul_neg_of_neg_of_pos neg pos
      grind
    · grind
  · intro h
    exact OrderedRing.mul_nonneg h (by grind)

theorem squareOrder (a b : R) (pos : 0 < a+b) : a^2 ≤ b^2 ↔ a ≤ b := by
  have := productSign (b-a) (a+b) pos
  have : (b-a)*(a+b) = b^2-a^2 := by grind
  grind

/-- z is the ratio of intrinsic heights, p the ratio of perimeters.
The hypotheses on the two factors must be supplied for this mesh. -/
theorem bounds (p z w e : R)
    (h : 0 ≤ e ∧ e ≤ 1 ∧ 1-e ≤ p ∧ p ≤ 1 ∧ 0 ≤ z ∧ z^2=1+w^2 ∧ w^2 ≤ 2*e+e^2) :
    1 ≤ z ∧ z ≤ 1+e ∧ 1-e ≤ p*z ∧ p*z ≤ 1+e := by
  have sn : 0 ≤ w^2 := OrderedRing.sq_nonneg
  have lo := (squareOrder 1 z (by grind)).mp (by grind)
  have hi := (squareOrder z (1+e) (by grind)).mp (by grind)
  have l := OrderedRing.mul_le_mul_of_nonneg_left lo (show 0 ≤ p by grind)
  have u := OrderedRing.mul_le_mul_of_nonneg_right h.2.2.2.1 (show 0 ≤ z by grind)
  grind

end Dovetail.Lantern
