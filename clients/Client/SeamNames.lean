import Dovetail.Commission

namespace Client.SeamNames
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem basis (a b p r h l : Int) (det : a*r-b*p=1) :
    a*(r*h-b*l)+b*(a*l-p*h)=h ∧ p*(r*h-b*l)+r*(a*l-p*h)=l := by
  have := congrArg (fun t : Int => t*h) det
  have := congrArg (fun t : Int => t*l) det
  grind

theorem bounds (u v : Int) (g : -31<7*u+24*v ∧ 7*u+24*v<24) :
    (u<0 → 0 ≤ v) ∧ (0 ≤ u → v ≤ 0) := by omega

theorem dates (i n : Int) (g : 7 ≤ i ∧ i<31) :
    1 ≤ i-6 ∧ i+25 ≤ 55 ∧ (i-6 ≤ n ∧ n<i+25 ↔ i-7<n ∧ n ≤ i+24) := by omega

theorem witness (k : Int) (g : 1 ≤ k ∧ k ≤ 55) :
    (55 ∣ 16*(k+30) ↔ k=25) := by omega

end Client.SeamNames
