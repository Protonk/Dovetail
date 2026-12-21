import Dovetail.Depth

namespace Client.Depth
open Dovetail.Depth

theorem east (x : Int) :
    (Reaches 5 0 0 5 x 0 ↔ 5 ∣ x) ∧
    (Reaches 3 4 (-4) 3 x 0 ↔ 25 ∣ x) := by
  constructor
  · constructor
    · rintro ⟨i, j, hx, _⟩
      exact ⟨i, by omega⟩
    · rintro ⟨i, rfl⟩
      exact ⟨i, 0, by omega, by omega⟩
  · constructor
    · rintro ⟨i, j, hx, hy⟩
      exact ⟨-j-i, by omega⟩
    · rintro ⟨i, rfl⟩
      exact ⟨3*i, -4*i, by omega, by omega⟩

theorem same (i j : Int) :
    (3*i-4*j)^2 + (4*i+3*j)^2 = (5*i)^2 + (5*j)^2 := by grind

/-- A crossing of signed counter six is impossible in Rowan's strip. -/
theorem blocked (i j : Int) (six : i-j = 6) (lo : -3 ≤ 4*i+3*j) :
    2 < 4*i+3*j := by omega

/-- Two receipts and an inclusive closed interval. The input m is 2^k s.
The conclusion gives k = 2 because i is odd. -/
theorem receipts (i m : Nat) (hi : i < 8) (odd : i % 2 = 1) (seven : i % 7 ≠ 0)
    (even : m % 2 = 0) (low : 13*(i*i) ≤ m*m) (high : m*m ≤ 19*(i*i)) :
    m = 4*i := by
  have small : m < 31 := cutoff (cap := 7) (by omega) high (by decide)
  have table : ∀ a : Fin 8, ∀ b : Fin 31,
      a.val % 2 = 1 → a.val % 7 ≠ 0 → b.val % 2 = 0 →
      13*(a.val*a.val) ≤ b.val*b.val → b.val*b.val ≤ 19*(a.val*a.val) →
      b.val = 4*a.val := by decide
  exact table ⟨i, hi⟩ ⟨m, small⟩ odd seven even low high

end Client.Depth
