import Dovetail.Commission

namespace Client.AgainPins
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem pins (L : R) (bounds : 729 ≤ L ∧ L ≤ 904) :
    76^2*L<81*256^2 ∧ 81*256^2<88^2*L := by grind

theorem station (j k t : Int) :
    (88-12*j=88-12*k ∨ (88-12*j)+(88-12*k)=2*(88-6*t)) ↔ (j=k ∨ j+k=t) := by omega

theorem separate (d h e : Int) (scale : h=3*(2*d+1)*(d+8) ∧ e=12*(d+1)^2) :
    (h ≤ e ↔ (2*d+1)*(d+8) ≤ 4*(d+1)^2) := by grind

theorem rival (t k : Int) (h : (t=0 ∨ t=1) ∧ k=t-1) :
    k ≤ 0 ∧ 76+(88-12*k)=2*(88-6*t) := by omega

end Client.AgainPins
