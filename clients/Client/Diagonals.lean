import Dovetail.Diagonals
import Dovetail.GramTests

namespace Client.Diagonals
open Dovetail.Diagonals

-- The change in the doubled pair sum from GramTests. p, q are diagonal
-- squares, l the common horizontal square, a and b vertical lengths.
theorem rectangle {p q l a b : Int} (t : Int)
    (midpoint : a*a+b*b ≤ p+q-l-l) (cauchy : p+q-l-l ≤ 2*a*b) :
    a = b ∧
    Dovetail.GramTests.crossCost 2 t l p q l -
    Dovetail.GramTests.crossCost 2 0 l p q l = 4*t*a*a := by
  obtain ⟨eq, h⟩ := vertical midpoint cauchy
  rw [Dovetail.GramTests.contrast, h]
  grind

-- With lengths 4 and 3 at 60 degrees, the loss vanishes while the
-- two squared diagonals differ. They both equal 25 at a right angle.
example : gap 16 9 37 13 = 0 ∧ gap 16 9 25 25 = 0 ∧ 37 - (16+9 : Int) ≠ 0 :=
  by decide

-- The two tests at a fixed interaction of 1/32. Clear the divisor 32
-- in the cost per occupied coordinate at 2n occupied coordinates.
example : 32 + (2*32-1) ≤ 3*32 ∧ 32 + (2*33-1) > 3*32 := by decide

-- A common terminal lower bound applies in particular to the path we picked.
theorem terminal (cost : Dovetail.Signs.History → Int) (a : Nat) (d L : Int)
    (step : ∀ l : Dovetail.Signs.History, l.length < a →
      cost (true :: l) + cost (false :: l) ≤ 2 * (cost l + d))
    (all : ∀ l : Dovetail.Signs.History, l.length = a → L ≤ cost l) :
    L ≤ cost [] + (a:Int)*d := by
  obtain ⟨len, bound⟩ := path cost a d step
  exact Int.le_trans (all _ len) bound

-- The same consequence from the same hypotheses, with no choice of sign.
theorem fromLeaves (cost : Dovetail.Signs.History → Int) (a : Nat) (d L : Int)
    (step : ∀ l : Dovetail.Signs.History, l.length < a →
      cost (true :: l) + cost (false :: l) ≤ 2 * (cost l + d))
    (all : ∀ l : Dovetail.Signs.History, l.length = a → L ≤ cost l) :
    L ≤ cost [] + (a:Int)*d := by
  refine backwards cost a d L ?_ all
  intro h len k left right
  have bound := step h len
  omega

-- At cost 25 and increment 16 the local rule can hold even if
-- the sum exceeds 82. Only the two lower bounds enter the rule.
example : (∀ k : Int, k ≤ 9 → k ≤ 74 → k-16 ≤ 25) ∧
    9 + 74 > 2*(25+16) := by
  exact ⟨fun _ _ _ => by omega, by decide⟩

-- Swapping the two prices preserves both averages. No one branch works
-- for both price lists when the limit is one.
example : ¬ ∃ b : Bool, (if b then 0 else 2) ≤ 1 ∧ (if b then 2 else 0) ≤ 1 := by decide

end Client.Diagonals
