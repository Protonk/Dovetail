import Dovetail.Commission

namespace Client.ExactPrice
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem desk (M V l b : R)
    (h : l≤M ∧ V≤b ∧ 3*M≤2*V) :
    3*l≤2*b := by grind

theorem index (I : Int)
    (h : 1≤I ∧ 3*45^2*I^2<64*619) :
    I=1 ∨ I=2 := by
  by_cases k : 3 ≤ I
  · have := Int.mul_nonneg (show 0 ≤ I-3 by omega) (show 0 ≤ I+3 by omega)
    grind
  · omega

theorem turn (x d b : R)
    (h : 0<x ∧ x<d ∧ d≤b) :
    0<d - x ∧ d - x<b := by grind

theorem strict (x b c y : R)
    (h : x<b ∧ b≤c ∧ c≤y) :
    x<y := by grind

theorem clock (m e r : R)
    (h : 0≤m ∧ 0≤e ∧ 0≤r ∧ 256*e^2≤6561*m ∧ 26*r^2≤m) :
    r*e≤m := by
  have := OrderedRing.mul_nonneg (show 0 ≤ 6561*m-256*e^2 by grind) (OrderedRing.sq_nonneg (a:=r))
  have := OrderedRing.mul_nonneg (show 0 ≤ m-26*r^2 by grind) (show 0 ≤ m by grind)
  have := OrderedRing.sq_nonneg (a:=m)
  by_cases h : m < r*e
  · have := OrderedRing.mul_pos (show 0 < r*e-m by grind) (show 0 < r*e+m by grind)
    grind
  · grind

theorem mixture (p q u v : R)
    (h : p≠q ∧ (1+p)*u+(2-p)*v=1 ∧ (1+q)*u+(2-q)*v=1) :
    3*u=1 ∧ 3*v=1 := by
  have pos := OrderedRing.mul_pos_iff (a:=p-q) (b:=u-v)
  have neg := OrderedRing.mul_pos_iff (a:=q-p) (b:=u-v)
  have z : (p-q)*(u-v)=0 := by grind
  have w : (q-p)*(u-v)=0 := by grind
  grind

end Client.ExactPrice
