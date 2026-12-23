import Dovetail.Commission
import Client.Runge
import Client.Packet

namespace Client.NearScale
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem slope (m j a b : R) (h : (m+j)*b=(m-j)*a) :
    (m+j)*((2*j+1)*b-(2*j-1)*a)=2*(m-2*j^2)*a := by
  have := congrArg (fun x => (2*j+1)*x) h
  grind

theorem fourth (j : R) (h : 1 ≤ j) : j^4-(j-1)^4 ≤ 4*j^3 := by
  have := OrderedRing.mul_nonneg (show 0 ≤ j by grind) (show 0 ≤ j-1 by grind)
  grind

theorem date (m j r : Nat) (h : 1 ≤ r ∧ (11500000*r)^2 ≤ m ∧
    Dovetail.CutPeak.Wins m (Client.Runge.score m) j) :
    r < j ∧ r*j < m ∧ 2*r*j^2 ≤ (r+1)*m ∧ r*m ≤ 2*r*j^2+m := by
  obtain ⟨a,b,c,d⟩ := Client.Runge.location h.1 h.2.1 h.2.2
  refine ⟨a,b, Rat.natCast_le_natCast.mp ?_, Rat.natCast_le_natCast.mp ?_⟩ <;>
    simp only [Rat.natCast_add, Rat.natCast_mul, Rat.natCast_pow, Rat.natCast_ofNat] <;> grind

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem peak (p x y : R) (h : 2*x^2=p-1) :
    p-1-2*y^2=2*(x-y)*(x+y) := by grind

theorem scale (m j p u : R) (h : 0 < m ∧ m*u=2*j^2 ∧
    12*(2*j^2-m*(p-1)) ≤ m ∧ 12*(m*(p-1)-2*j^2) ≤ m) :
    12*(u-(p-1)) ≤ 1 ∧ 12*((p-1)-u) ≤ 1 := by
  constructor
  · by_cases high : 1 < 12*(u-(p-1))
    · have := OrderedRing.mul_pos h.1 (show 0 < 12*(u-(p-1))-1 by grind)
      grind
    · grind
  · by_cases high : 1 < 12*((p-1)-u)
    · have := OrderedRing.mul_pos h.1 (show 0 < 12*((p-1)-u)-1 by grind)
      grind
    · grind

theorem retreat : Client.Packet.check 63 13 9 = true ∧ Client.Packet.check 64 3 9 = true :=
  Client.Packet.retreat

end Client.NearScale
