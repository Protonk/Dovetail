import Dovetail.GramTests
import Dovetail.SignRows

namespace Client.SignRows
open Dovetail.SignRows

-- The same word + - + for both choices. Clear the input denominator
-- with d > 0. The endpoints are in units of 10^-12.
theorem instruction {u v w uv uw vw d : Int} (hd : 0 < d)
    (hu : u ≤ 1194435003780*d) (hv : v ≤ 1345716324516*d)
    (hw : 1295804248230*d ≤ w) (huv : 2410500437080*d ≤ uv)
    (huw : uw ≤ 1872304552541*d) (hvw : 1673518707061*d ≤ vw) :
    let q := Dovetail.GramTests.extend u v w uv uw vw
    let first := q 59 0 0 + q 3 55 0
    q 73 (-32) 62 - first - q 17 23 62 ≤ -22920582340326*d ∧
    q 74 (-31) 64 - first - q 18 24 64 ≤ -30789620120*d ∧
    -30789620120*d < 0 := by
  dsimp [Dovetail.GramTests.extend]
  omega

-- Read the four rows with the fourth slot unused.
theorem three : (rows 2).map (List.take 3) =
    [[true,true,true], [true,true,false], [true,false,true], [true,false,false]] := by
  decide

-- Suppose permuting whole copies preserves the costs. p k is the price
-- of all pluses on 2^k copies, b k that of a balanced word (k > 0).
-- An error e is allowed in each of the two comparisons.
theorem repeated (p b : Nat → Int) (e : Int)
    (pureStep : ∀ k, p (k+1) + b (k+1) ≤ 4*p k + e)
    (balancedStep : ∀ k, 0 < k → 2*b (k+1) ≤ 4*b k + e) (k : Nat) :
    let a := (2:Int)^k
    2*(p k + (a-1)*b k) ≤ a*(2*a*p 0 + (a-1)*e) := by
  dsimp
  induction k with
  | zero => simp
  | succ k ih =>
    have step := pureStep k
    have middle : ((2:Int)^k-1)*(2*b (k+1)) ≤ ((2:Int)^k-1)*(4*b k + e) := by
      by_cases hk : k = 0
      · simp [hk]
      · have pos : (0:Int) < 2^k := Int.pow_pos (by decide)
        exact Int.mul_le_mul_of_nonneg_left (balancedStep k (by omega)) (by omega)
    rw [Int.pow_succ]
    grind

end Client.SignRows
