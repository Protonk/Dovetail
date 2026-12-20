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

-- Compare three marks with x at visit zero and one mark with y at visit one.
def marks (w : Fin 16) : Bool × Bool × Bool × Bool :=
  let a := w.val.testBit 0
  let b := w.val.testBit 1
  let c := w.val.testBit 2
  let d := w.val.testBit 3
  (a ^^ d, c ^^ d, a ^^ b ^^ d, a ^^ b ^^ c ^^ d)

def decode : Bool × Bool × Bool × Bool → Fin 16
  | (u,v,w,t) =>
    let b := w ^^ u
    let c := t ^^ w
    let d := v ^^ c
    let a := u ^^ d
    ⟨(a.toNat + 2*b.toNat + 4*c.toNat + 8*d.toNat) % 16, by omega⟩

theorem two_visits : ∀ k, decode (marks k) = k := by decide

-- Negating a class over b changes its offset by L (label 13).
theorem first_three : ∀ k : Fin 16,
    let (u,v,w,t) := marks k
    marks (k ^^^ 13) = (u,v,w,!t) := by decide

end Client.Exchange
