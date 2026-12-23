import Dovetail.Commission

namespace Client.AgainTen
open Lean.Grind
variable {R : Type} [CommRing R]

theorem path (a b c d e f g h i j : Int)
    (edges : a+b=1 ∧ b+j=1 ∧ j+c=1 ∧ c+i=1 ∧ i+d=1 ∧ d+h=1 ∧ h+e=1 ∧ e+g=1 ∧ g+f=1) :
    b=1-a ∧ c=b ∧ d=b ∧ e=b ∧ f=b ∧ g=a ∧ h=a ∧ i=a ∧ j=a := by omega

theorem side (j k t : Int) (h : (t=0 ∨ t=1) ∧ (j=k ∨ j+k=t) ∧ (1 ≤ j ↔ 1 ≤ k)) :
    j=k := by omega

theorem rate (s p : R) (h : 2*p=2*s+1-s) : s=2*p-1 := by grind

theorem twice [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] (a b c p q : R)
    (h : a+b+c=1 ∧ 10*p=10*a+5*b+c ∧ 100*q=100*a+25*b+c) :
    9*a=20*q-12*p+1 := by grind

end Client.AgainTen
