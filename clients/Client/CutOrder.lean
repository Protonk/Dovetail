import Dovetail.Commission

namespace Client.CutOrder
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem cubic (a b c d : Int) :
    5*d+15*(a+b+c+d)-5*(8*a+4*b+2*c+d)+(27*a+9*b+3*c+d)
      = 2*a+4*b+8*c+16*d := by grind

theorem receipts (a b c : Int)
    (bag : (a=5 ∨ a=25 ∨ a=35) ∧ (b=5 ∨ b=25 ∨ b=35) ∧
      (c=5 ∨ c=25 ∨ c=35) ∧ a+b+c=65) :
    -290+11*a-4*b+c=0 ↔ ((a=35 ∧ b=25 ∧ c=5) ∨ (a=25 ∧ b=5 ∧ c=35)) := by omega

theorem late (x e : R) (h : 93-x ≤ e ∧ x-83 ≤ e) : 10 ≤ 2*e := by grind

theorem fee (r w z e : R)
    (h : r-z ≤ e ∧ z-r ≤ e ∧ r+w-z ≤ e ∧ z-(r+w) ≤ e) :
    -2*e ≤ w ∧ w ≤ 2*e := by grind

end Client.CutOrder
