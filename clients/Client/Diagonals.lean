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

end Client.Diagonals
