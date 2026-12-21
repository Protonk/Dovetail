import Dovetail.Promises
import Client.Interchange

/-! Curve inputs: K,T span modulo doubles. At a prime in row b the
odd multiple of T has order eight and the multiple of K is 2b times it. -/
namespace Client.Promises
open Dovetail.Promises

abbrev Row := Fin 4
def row (b : Row) : Record := some ⟨2,b.val⟩
def accepts (b c : Row) := (merge (row b) (row c)).isSome

theorem diagonal : ∀ b c, accepts b c = (b == c) := by decide

theorem needs_four {R : Type} (write : Row → R) (ask : R → Row → Bool)
    (correct : ∀ b c, ask (write b) c = accepts b c) :
    ∀ b c, write b = write c → b = c := by
  apply separate write ask accepts correct
  intro b c ne
  exact ⟨b, by simp [diagonal, Ne.symm ne]⟩

-- iK+jT modulo eighth multiples. Use the two comparisons already defined.
abbrev Z := Fin 8
def low (i : Z) : Row := ⟨i.val%4,Nat.mod_lt _ (by decide)⟩
abbrev exchange (i j : Z) := Interchange.flips (low i) (low j)
def entry (i j : Z) : Row := - (low i * low (j/2))
abbrev clears (b : Row) (i j : Z) := (2*b.val*i.val + j.val)%8 = 0

theorem read : ∀ i j, exchange i j → ∀ b, clears b i j ↔ entry i j = b := by
  decide

theorem odd_multiple : ∀ i j, exchange i j → ∀ u : Z, u.val%2 = 1 →
    exchange (u*i) (u*j) ∧ entry (u*i) (u*j) = entry i j := by decide

-- X'(45Q) at 2833. The four rows are for i=1,3,5,7,
-- columns for j=0,2,4,6. Values are supplied by the finite calculation.
def x (i j : Z) : Nat :=
  [724,2553,1767,2358, 1731,785,2361,338,
   1731,338,2361,785, 724,2358,1767,2553][4*(i.val/2)+j.val/2]?.getD 0

def fromX : Nat → Option Row
  | 724 | 1731 => some 0
  | 785 | 2358 => some 1
  | 1767 | 2361 => some 2
  | 338 | 2553 => some 3
  | _ => none

theorem abscissa : ∀ i j, exchange i j → fromX (x i j) = some (entry i j) := by
  decide

-- 2467 and 4253 ask for 2 modulo 4. 883 asks for 2 modulo 8.
-- The same z=2 works initially. 1877 asks for 6 modulo 16.
theorem same_point :
    let a := row 2
    let b : Record := some ⟨3,2⟩
    let c : Record := some ⟨4,6⟩
    keep [a,a] = a ∧ keep [a,b] = b ∧
    keep [a,a,c] = c ∧ keep [a,b,c] = none := by decide

-- Fix the multiplier before choosing z. At 47, K = 34T with T of order 56.
-- At 127, 13K = 0 and T has order 143. Both multipliers below are odd
-- multiples of 13 and 3, so the promises through 13² and at 19 already hold.
def fits47and127 (h z : Int) : Prop :=
  56 ∣ h*(34-2*z) ∧ 143 ∣ h*2*z

theorem keep273 (z : Int) : fits47and127 273 z ↔ 44 ∣ z+11 := by
  unfold fits47and127
  omega

theorem keep3003 (z : Int) : fits47and127 3003 z ↔ 4 ∣ z-1 := by
  unfold fits47and127
  omega

-- For iK + jT, the first coefficient at 13 and the order-13 component
-- at 127. The order-11 component at 127 is a separate condition.
theorem need13 (i j : Int) :
    (13 ∣ 3*i+9*j ∧ 13 ∣ 55*i+j) ↔ (13 ∣ i ∧ 13 ∣ j) := by
  omega

-- Ask K - 2zT to keep 19 and 47 already, and 13(K - 2zT) to keep 127.
theorem before13 (z : Int) :
    (3 ∣ z ∧ 28 ∣ z-17 ∧ 11 ∣ z) ↔ 924 ∣ z-297 := by
  omega

end Client.Promises
