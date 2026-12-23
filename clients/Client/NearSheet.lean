import Dovetail.Commission

namespace Client.NearSheet
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem ruler (m j x s : R) (h : m*x=j ∧ s=1-2*x^2) : m^2*(1-s)=2*j^2 := by
  rcases h with ⟨rfl, rfl⟩
  grind

theorem rank (a b c d : R) :
    (192*a+144*b+124*c+108*d=0 ∧ 192*a+208*b+184*c+162*d=0 ∧
      64*a+32*b+32*c+35*d=0) ↔ 61*b = -1332*a ∧ 61*c=2400*a ∧ 61*d = -1088*a := by
  grind

theorem drop (z e B x : R) (h : 0 ≤ z ∧ 0 < e ∧ e*B ≤ 1 ∧ -B*z ≤ x) :
    z+e ≤ 2*z+e*(1+x) := by
  have := OrderedRing.mul_nonneg (show 0 ≤ 1-e*B by grind) h.1
  have := OrderedRing.mul_nonneg (show 0 ≤ e by grind) (show 0 ≤ x+B*z by grind)
  grind

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem localStep (v w s t d : R) (h : w=(s+t)*d-v) : w-t=(s+t)*(d-1)-(v-s) := by grind

theorem tail (a b x : R) (h : 0 ≤ x ∧ x ≤ b ∧ b ≤ a) : 0 ≤ a-x ∧ a-x ≤ a := by grind

theorem quote (x e : R) (h : x-1 ≤ e ∧ 3-x ≤ e) : 1 ≤ e := by grind

theorem mask (N L d k : Int) (h : 0 ≤ k ∧ k ≤ d ∧ N+d < 2*L) :
    N < 2*L-k ∧ N < 2*L+k := by omega

end Client.NearSheet
