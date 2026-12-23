import Dovetail.Commission

namespace Client.CutSum
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem account (a b c d : Int) :
    -16*a+15*(a+b)-5*(a+b+c)+(a+b+c+d) = -5*a+11*b-4*c+d := by grind

theorem three (a b c : R) (h : 0<a ∧ 0<b ∧ a+b+c=0) :
    a < -c ∧ b < -c := by grind

theorem frequency (n k : Int) (h : 0 < n ∧ 0 ≤ k ∧ k < n) :
    0 < n-k ∧ n-k ≤ n := by omega

end Client.CutSum
