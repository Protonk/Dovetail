import Dovetail.GramTests

namespace Client.GramTests
open Dovetail.GramError Dovetail.GramTests

-- With the diagonal fixed, the sum and difference give opposite tests.
theorem both {a b : Int} (sum : a + 2*b ≤ a) (diff : a - 2*b ≤ a) :
    b = 0 := by omega

-- Scale the Gram defect by 32. The only mixed entry is (2,3).
-- Dropping the sixth reading makes the other five indistinguishable from zero.
example :
    let q := form 0 0 0 0 1 0
    (q 1 0 0, q 0 1 0, q 0 0 1, q 1 1 0, q 1 0 1) = (0,0,0,0,0) ∧
    q 0 1 1 = 2 ∧ q 0 1 (-1) = -2 := by decide

-- 2|yz| ≤ y²+z². The relative defect is at most 1/32.
theorem defect (x y z : Int) :
    within (x*x+y*y+z*z) (form 0 0 0 0 1 0 x y z) := by
  have h := Int.sq_nonneg (y+z)
  have l := Int.sq_nonneg (y-z)
  have k := Int.sq_nonneg x
  unfold within form
  grind

-- Put the four flags on a line in the model calculation.
theorem onLine (a t x y z w : Int) :
    let bill := fun b => crossCost a b ((x-z)^2) ((x-w)^2) ((y-z)^2) ((y-w)^2)
    bill t - bill 0 = 4*t*(x-y)*(z-w) := by
  dsimp
  rw [contrast]
  grind

end Client.GramTests
