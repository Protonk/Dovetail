import Dovetail.Commission

namespace Client.SeamGaps
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem least (u v g : R) (h : 0<g ∧ 0 ≤ u ∧ u ≤ v ∧ (v=u-g ∨ v=u-g+1)) :
    1-g ≤ v ∧ (v=1-g ↔ u=0) := by grind

theorem earlier (d e x : R) (p : 0<d ∧ d<e ∧ 2*x=d) :
    0<x ∧ x<e ∧ e<e+d-x := by grind

theorem splitGap (e d : R) (p : 0<d ∧ d<e) :
    0<e-d ∧ e-d<e ∧ (e-d)+d=e := by grind

theorem shelf (n i : Int) (p : 31 ≤ n ∧ n ≤ 55 ∧ 7 ≤ i ∧ i<31) :
    7 ≤ n-24 ∧ n-24 ≤ 31 ∧ (n ≤ i+24 ↔ n-24 ≤ i) ∧ 31-(n-24)=55-n := by omega

end Client.SeamGaps
