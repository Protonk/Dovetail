import Dovetail.ThirdDirection
open Dovetail.ThirdDirection

-- The model displacement is 2^n times a point with no half.
example (k n : Nat) :
    (∃ y, step (fun t : Int => 2*t) k y = step (fun t => 2*t) n 1) ↔ k ≤ n :=
  depth _ (by intros; omega) 1 (by intros; omega) k n

-- Passing to a quotient can destroy cancellation. Doubling on Z/2
-- kills 1, so its first double can be divided any further number of times.
example : (∀ y : Fin 2, y + y ≠ 1) ∧
    (∃ y, step (fun z : Fin 2 => z + z) 2 y = step (fun z => z + z) 1 1) := by
  exact ⟨by decide, 0, rfl⟩

-- The last vector is now u + v. A spurious third direction contributes zero.
example (a b c d e f : Int) :
    gram3 a b (a+b) d (b+d) (a+2*b+d) = 0 := by
  simpa using shift a b c d e f 0

-- Take the first two coordinate vectors and their sum plus 2^n times
-- the third coordinate vector. The squared volume is (2^n)^2.
example (n : Nat) :
    gram3 (1 : Int) 0 1 1 1 (2+(2^n)^2) = (2^n)^2 := by
  have h := shift (1 : Int) 0 0 1 0 1 (2^n)
  unfold gram3 at *
  grind

-- Clear denominators in the ONE comparison for lambda = 50. Units 1/200.
-- The row lower bound pays 1128 N/(N+5). The column cost is at most
-- 625, the combined error at most 1, and the target is 500.
-- This checks the budget, leaving both estimates as mathematical inputs.
theorem ThirdDirection.margin (N : Nat) :
    (500 + 625 + 1) * (N+5) < 1128 * N ↔ 2815 < N := by
  omega
