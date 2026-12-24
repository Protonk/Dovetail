import Dovetail.Stopping
import Dovetail.Finality

namespace Client.Stop

theorem gaps :
    (7: Int)*16 = 2*55+2 ∧ (-24: Int)*16 = -7*55+1 := by decide

theorem splitGap : (31: Int)*16 = 9*55+1 := by decide

theorem copy (x y : Int) : y^2-x^2-2*x*(y-x)=(x-y)^2 := by grind

theorem account (a b A B : Int) :
    (a-b) - (A-B) = (a-A) + (B-b) := by omega

theorem friday (a b : Int) :
    (4 ≤ a ∧ b ≤ 4 ∧ a ≤ 4 ∧ b ≥ 4) → (a = 4 ∧ b = 4) := by omega

open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

-- In units of 1/16, the first three error bars allow s = 1.
theorem limits (s : R) :
    ((-4-16 ≤ s ∧ s ≤ -4+16) ∧ (6-8 ≤ s ∧ s ≤ 6+8) ∧
      (5-4 ≤ s ∧ s ≤ 5+4) ↔ 1 ≤ s ∧ s ≤ 9) := by grind

theorem reversal {q : Nat → R} (pos : ∀ n, 0 ≤ q n) (next : q 0 = 2) :
    ∃ v, Dovetail.Stopping.Future 1 9 q v ∧ v 0 = -1 := by
  exact Dovetail.Stopping.extend (s:=1) (by grind) pos (by grind)

theorem noReversal {q : Nat → R} (pos : ∀ n, 0 ≤ q n)
    (largest : ∀ n, q n ≤ q 0) (next : q 0 = 1) :
    ∀ v, Dovetail.Stopping.Future 2 6 q v → ∀ n, 0 < v n := by
  exact (Dovetail.Stopping.positive (by grind) pos largest).mpr (by grind)

end Client.Stop
