import Std

/-! Bound a symmetric quadratic form on every integer vector using row
sums. The six bounds may be scaled integers from rational enclosures. -/
namespace Dovetail.GramError

def form (a b c d e f x y z : Int) :=
  a*x*x + 2*b*x*y + 2*c*x*z + d*y*y + 2*e*y*z + f*z*z

theorem pair {b B : Int} (lo : -B ≤ b) (hi : b ≤ B) (x y : Int) :
    2*b*x*y ≤ B*(x*x + y*y) := by
  have h₁ := Int.mul_nonneg (show 0 ≤ B+b by omega) (Int.sq_nonneg (x-y))
  have h₂ := Int.mul_nonneg (show 0 ≤ B-b by omega) (Int.sq_nonneg (x+y))
  grind

/-- Apply also to the negative form to bound the error on both sides. -/
theorem upper {a b c d e f B C E R : Int}
    (hb : -B ≤ b ∧ b ≤ B) (hc : -C ≤ c ∧ c ≤ C) (he : -E ≤ e ∧ e ≤ E)
    (one : a+B+C ≤ R) (two : d+B+E ≤ R) (three : f+C+E ≤ R)
    (x y z : Int) : form a b c d e f x y z ≤ R*(x*x+y*y+z*z) := by
  have h₁ := pair hb.1 hb.2 x y
  have h₂ := pair hc.1 hc.2 x z
  have h₃ := pair he.1 he.2 y z
  have hx := Int.mul_le_mul_of_nonneg_right one (Int.sq_nonneg x)
  have hy := Int.mul_le_mul_of_nonneg_right two (Int.sq_nonneg y)
  have hz := Int.mul_le_mul_of_nonneg_right three (Int.sq_nonneg z)
  unfold form
  grind

end Dovetail.GramError
