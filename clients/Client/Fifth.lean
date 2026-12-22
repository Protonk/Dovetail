import Dovetail.TwoReadings

namespace Client.Fifth
open Lean.Grind Dovetail.TwoReadings

variable {R : Type} [CommRing R]

theorem readings (K x l m r : R) (h : l=K+x ∧ m=K ∧ r=K+x) :
    r-l=0 ∧ l-2*m+r=2*x := by grind

theorem reprice (a c u w t : R) :
    (2*a)*(2*u)+c*(4*w)+4*t = 4*(a*u+c*w+t) := by grind

def triple (a b c t h : R) :=
  let f := fun u => a + b*u + c*u^2
  f (t-h) - 2*f t + f (t+h)

theorem bend (a b c t h : R) : triple a b c t h = 2*h^2*c := by
  unfold triple
  grind

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

theorem nearest (a b u : R) (h : a < b) :
    2*u ≤ a+b ↔ (u-a)^2 ≤ (u-b)^2 := by
  have pos : 0 < b-a := by grind
  have e : (u-b)^2 - (u-a)^2 = (b-a)*(a+b-2*u) := by grind
  constructor
  · intro hu
    have := OrderedRing.mul_nonneg (a := b-a) (b := a+b-2*u) (by grind) (by grind)
    grind
  · intro he
    by_cases hu : a+b-2*u < 0
    · have := OrderedRing.mul_neg_of_pos_of_neg pos hu
      grind
    · grind

private theorem scale [DecidableLT R] (s x : R) (pos : 0 < s) :
    magnitude (s*x) = s*magnitude x := by
  unfold magnitude
  by_cases neg : x < 0
  · have := OrderedRing.mul_neg_of_pos_of_neg pos neg
    grind
  · have := OrderedRing.mul_nonneg (a := s) (b := x) (by grind) (by grind)
    grind

private theorem cancel (s a b : R) (pos : 0 < s) : a ≤ b ↔ s*a ≤ s*b := by
  constructor
  · exact fun cmp => OrderedRing.mul_le_mul_of_nonneg_left cmp (by grind)
  · intro scaled
    by_cases lt : b < a
    · have := OrderedRing.mul_lt_mul_of_pos_left lt pos
      grind
    · grind

theorem shared [DecidableLT R] (A C x b d h k : R)
    (data : h ≠ 0 ∧ h^2=k^2 ∧ b=2*h^2*x ∧ d=2*k^2*A) :
    A ≤ C*magnitude x ↔ d ≤ C*magnitude b := by
  obtain ⟨hne, eq, rfl, rfl⟩ := data
  have pos := OrderedRing.mul_pos (show (0:R)<2 by grind) (OrderedRing.sq_pos hne)
  rw [← eq, scale _ x pos, cancel _ A (C*magnitude x) pos]
  grind

theorem ratio [DecidableLT R] (A C x b d h k : R)
    (data : h ≠ 0 ∧ k ≠ 0 ∧ b=2*h^2*x ∧ d=2*k^2*A) :
    A ≤ C*magnitude x ↔ h^2*d ≤ C*k^2*magnitude b := by
  obtain ⟨hne, kne, rfl, rfl⟩ := data
  have pos := OrderedRing.mul_pos (show (0:R)<2 by grind) (OrderedRing.sq_pos hne)
  have both := OrderedRing.mul_pos pos (OrderedRing.sq_pos kne)
  rw [scale _ x pos, cancel _ A (C*magnitude x) both]
  grind

theorem price [DecidableLT R] (A C b x : R) (h : b = 2*x) :
    A ≤ C*magnitude x ↔ 2*A ≤ C*magnitude b := by
  have pos : (0:R) < 2 := by grind
  rw [h, scale _ x pos, cancel _ A (C*magnitude x) pos]
  grind

end Client.Fifth
