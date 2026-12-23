import Dovetail.Commission

namespace Client.CutString
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem difference (a b c j : Int) :
    (a*j^2+b*j+c)-(a*(j-1)^2+b*(j-1)+c) = a*(2*j-1)+b := by grind

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem balance (a b c d e f g h : R)
    (both : a+2*b+c+d+5*e+2*f+2*g+3*h=0 ∧ a+2*b+5*c+2*d+2*e+f+g+3*h=0) :
    4*c+d=3*e+f+g := by grind

theorem bound (b d e g h m : R)
    (row : 33*e = -9*b+5*d+2*g-8*h ∧ -m ≤ b ∧ d ≤ m ∧ g ≤ m ∧ -m ≤ h) :
    11*e ≤ 8*m := by grind

end Client.CutString
