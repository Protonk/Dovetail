import Client.Join
import Dovetail.Lantern

namespace Client.Lantern
open Dovetail.TwoReadings Dovetail.Lantern Lean.Grind

-- Order is radial, vertical. These are signed ambient coordinates.
def P : Vector Bool := fun i => if i then 4 else -3
def Q : Vector Bool := fun i => if i then 4 else 3
def S : Vector Bool := fun i => if i then 8 else 0
def T : Vector Bool := fun i => if i then 0 else -6
def dot (p q : Vector Bool) := p false * q false + p true * q true

theorem replies : Recovers S T P Q := by intro i; cases i <;> decide

theorem slips (i j k l : Int) (h : i+k=0 ∧ j+l=8 ∧ i-k= -6 ∧ j-l=0) :
    i= -3 ∧ j=4 ∧ k=3 ∧ l=4 := by omega

-- Instantiate the joint result, identify its recovered witnesses, and
-- actually send the two Gram determinants through its price comparison.
theorem account :
    Independent P Q ∧
    ((24:Int) ≤ 8*magnitude 3 ↔ (96:Int) ≤ 2*8*magnitude (6-2*3+6)) ∧
    (24:Int) = 8*magnitude 3 ∧ (96:Int) = 2*8*magnitude (6-2*3+6) := by
  have same : ∀ i, 2 ∣ S i - T i := by intro i; cases i <;> decide
  have minor : ∃ i j, S i*T j-S j*T i ≠ 0 := ⟨false,true,by decide⟩
  obtain ⟨p,q,h,ind,bill⟩ := Join.price S T same minor dot 3 3 6 3 6 8 (by decide)
  obtain ⟨rfl,rfl⟩ := Dovetail.TwoReadings.unique replies h
  exact ⟨ind, bill 24 96 (by decide) (by decide) (by decide) (by decide), by decide⟩

variable {R : Type} [CommRing R]

theorem correction (p c q t : R) :
    (1+t)^2*p - (p+2*c*t+q*t^2) - t*(p-2*c+q) = t*(1+t)*(p-q) :=
  remainder p c q t

theorem mirror (a h t : R) :
    (1+t)^2*(a^2+h^2) - ((t-1)^2*a^2+(1+t)^2*h^2) = t*(2*a)^2 := by grind

theorem accumulated (m a h : R) : m^2*(a^2+h^2)-(m*h)^2=(m*a)^2 :=
  whole m a h

theorem string (r : R) : (8+r)^2-64=r*(16+r) := clearance r

theorem witch (a h u v : R) (data : a=u*h ∧ (1+u^2)*v=1) :
    v*(a^2+h^2)=h^2 := by
  obtain ⟨rfl, curve⟩ := data
  rw [show v*((u*h)^2+h^2)=((1+u^2)*v)*h^2 by grind, curve]
  grind

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

theorem rate (a h C : R) (ha : 0 < a) :
    2*a*h ≤ C*a ↔ 2*h ≤ C := by
  have := productSign (C-2*h) a ha
  grind

theorem nine (t : R) (h : 0 ≤ t ∧ t ≤ 1) :
    25+14*t+25*t^2 ≤ 81 ∧ (25*(1+t)^2 ≤ 81 ↔ 5*t ≤ 4) := by
  have := OrderedRing.mul_nonneg (show 0 ≤ t by grind) (show 0 ≤ 1-t by grind)
  have e := squareOrder (5*(1+t)) 9 (by grind)
  rw [show 25*(1+t)^2=(5*(1+t))^2 by grind, show (81:R) = 9^2 by grind, e]
  grind

theorem ticket (p z w e : R)
    (h : 0 ≤ e ∧ e ≤ 1 ∧ 1-e ≤ p ∧ p ≤ 1 ∧ 0 ≤ z ∧ z^2=1+w^2 ∧ w^2 ≤ 2*e+e^2) :
    1 ≤ z ∧ z ≤ 1+e ∧ 1-e ≤ p*z ∧ p*z ≤ 1+e := bounds p z w e h

theorem writeBit (u r : R) (e : 0 ≤ r ∧ r ≤ 1) :
    ((0 ≤ u ∧ 3*u ≤ 10) → u^2 ≤ 16+r) ∧ (6 ≤ u → 16+r < u^2) := by
  constructor
  · intro small
    have bound := (squareOrder u 4 (by grind)).mpr (by grind)
    grind
  · intro large
    have bound := (squareOrder 6 u (by grind)).mpr large
    grind

end Client.Lantern
