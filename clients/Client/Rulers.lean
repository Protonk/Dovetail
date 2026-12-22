import Dovetail.TwoReadings

namespace Client.Rulers
open Lean.Grind Dovetail.TwoReadings

variable {R : Type} [CommRing R]

theorem determinant (a b c : R) :
    (2*(a+2*b+c))*(2*(a-2*b+c))-(2*(a-c))^2 = 16*(a*c-b^2) := by
  rw [← expand]
  have h := Dovetail.Depth.area a b c 1 1 1 (-1)
  unfold full
  grind

theorem shear (a b c n : R) : a*(c+2*n*b+n^2*a)-(b+n*a)^2 = a*c-b^2 := by
  have h := Dovetail.Depth.area a b c 1 0 n 1
  unfold Dovetail.Depth.pair at h
  grind

-- Either single change gives four. A successful comparison of those
-- readings would miss both omissions.
theorem counterfeit (a b c : R) :
    (a+2*b+c)*(a-2*b+c)-(a-c)^2 = (2*a)*(2*c)-(2*b)^2 := by grind

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

theorem factor (A B : R) (h : 0 ≤ A ∧ 0 ≤ B ∧ B^2 = 16*A^2) : B = 4*A := by
  have pos := OrderedRing.mul_pos_iff (a := B-4*A) (b := B+4*A)
  have neg := OrderedRing.mul_pos_iff (a := 4*A-B) (b := B+4*A)
  have e : (B-4*A)*(B+4*A)=0 := by grind
  have f : (4*A-B)*(B+4*A)=0 := by grind
  grind

theorem price (A B y : R) (h : 0 ≤ A ∧ 0 ≤ B ∧ B^2 = 16*A^2) :
    2*A ≤ y ↔ B ≤ 2*y := by
  rw [factor A B h]
  grind

theorem allowance (W : R) (h : 526 < 1000*W ∧ 1000*W < 527) :
    4*W < 3 ∧ 3 < 8*W := by grind

end Client.Rulers
