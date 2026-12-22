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

theorem column (a b c d n : Int) :
    a*(b-n*d)-b*(a-n*c) = -n*(a*d-b*c) := by grind

-- d is four times the reduced squared area. z is the paid squared area.
theorem receipt (a b d z : R)
    (test : 47 < 100*a ∧ a ≤ b ∧ 3*a*b ≤ d ∧
        (100*b < 77 → 1088639 ≤ 1000000*d) ∧ 1000000*z ≤ 1082768) : z < d := by
  by_cases small : 100*b < 77
  · grind
  · have := OrderedRing.mul_lt_mul_of_pos_left test.1 (show 0 < b by grind)
    grind

end Client.Rulers
