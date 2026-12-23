import Dovetail.Commission

namespace Client.AgainDesk
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

theorem previous (d m t : Int) (h : d+1=m) : (t ≤ d ↔ t<m) := by omega

theorem first (a b c d : Int)
    (h : (a=1 ∧ d=39) ∨ (a=0 ∧ b=1 ∧ d=40) ∨
         (a=0 ∧ b=0 ∧ c=1 ∧ d=41) ∨ (a=0 ∧ b=0 ∧ c=0 ∧ 42 ≤ d)) :
    (d=41 ↔ a=0 ∧ b=0 ∧ c=1) := by omega

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem blind (u v : R) (h : 2*u+v=1 ∧ u+2*v=1) : 3*u=1 ∧ 3*v=1 := by grind

theorem pooled (a b c x y z : R)
    (h : 0 ≤ x ∧ 0 ≤ c ∧ 3*(a+x)=2 ∧ 3*(b+y)=2 ∧ 3*(c+z)=2) :
    3*(2*a+b+y+2*z) ≤ 10 ∧ (3*(2*a+b+y+2*z)=10 ↔ x=0 ∧ c=0) := by grind

end Client.AgainDesk
