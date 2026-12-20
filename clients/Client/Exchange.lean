import Dovetail.Exchange

namespace Client.Exchange
open Dovetail.Exchange

-- Label an offset by its four coefficients in the P₁,...,P₄ basis.
-- Toggling P₂ gives the difference after the two translations.
def flip (w : Fin 16) := w ^^^ 2

-- At 263 read the first row. The row is 1111. The choice of which
-- abscissa we saw at y changes every answer by the same bit.
def bit (atY : Bool) (w : Fin 16) : Bool :=
  atY ^^ w.val.testBit 0 ^^ w.val.testBit 1 ^^ w.val.testBit 2 ^^ w.val.testBit 3

theorem back : ∀ w, flip (flip w) = w := by decide

theorem apart : ∀ b w, bit b (flip w) ≠ bit b w := by decide

theorem replay {s : Nat → Fin 16} {n i j : Nat} (b : Bool)
    (walk : Walk flip s n) (hi : i ≤ n) (hj : j ≤ n) :
    recover flip (s i) (bit b (s i)) (bit b (s j)) = s j :=
  at_visit back (apart b) walk hi hj

-- No verdict if we keep only the second row's abscissa at departure.
theorem loses : ¬ ∃ judge, Correct flip (fun _ => 145 : Fin 16 → Nat) judge := by
  rintro ⟨_, ok⟩
  exact necessary ok 0 rfl

-- Distinct starting offsets give identical readings if both are kept.
theorem hidden : (0 : Fin 16) ≠ 3 ∧ ∀ b, bit b 0 = bit b 3 := by decide

end Client.Exchange
