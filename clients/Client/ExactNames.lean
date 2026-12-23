import Dovetail.Commission

namespace Client.ExactNames
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem nine (a b c l : Int)
    (h : a=73123755503 ∧ b=55788433282 ∧ c=6396526521 ∧ l=224959978394) :
    3*l - 2*(a+b+c)=404262504570 := by omega

theorem pair (d e x y : R)
    (h : -d≤e ∧ e≤d) :
    -d*(x^2+y^2)≤2*e*x*y := by
  have p := OrderedRing.mul_nonneg (show 0 ≤ d+e by grind) (OrderedRing.sq_nonneg (a:=x+y))
  have q := OrderedRing.mul_nonneg (show 0 ≤ d-e by grind) (OrderedRing.sq_nonneg (a:=x-y))
  grind

theorem gap (u v x e : R)
    (h : 7*u≤8 ∧ 2≤v ∧ x - u≤e ∧ v - x≤e) :
    3≤7*e := by grind

theorem errors (a b s t : Int)
    (h : s=b - a ∧ t=2*b - a) :
    a+b=2*t - 3*s := by omega

end Client.ExactNames
