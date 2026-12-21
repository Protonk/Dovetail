import Dovetail.Interchange
import Client.JointMoves

namespace Client.Interchange
open Client.JointMoves Dovetail.Interchange

-- D at 1321 or 79. F at 809 or 379. Read in the basis P₁,...,P₄.
def D (w : W) := w.1 ^^ w.2.1 ^^ w.2.2.2
def F (w : W) := w.2.1 ^^ w.2.2.2

theorem replace (w : W) : D w = (left w ^^ F w) ∧ F w = (left w ^^ D w) := by
  rcases w with ⟨a,b,c,d⟩
  revert a b c d
  decide

-- On 118081 every rational point is iK+jT modulo four rational multiples.
-- The curve supplies the two marked reductions of each generator.
abbrev Z := Fin 4
def odd (i : Z) := i.val % 2 == 1
def label (i j : Z) : W := (odd j, false, false, odd i ^^ odd j)
def marks (i j : Z) : Z × Z := (2*i + j, j)
abbrev flips (i j : Z) := D (label i j) = true ∧ F (label i j) = true

theorem image : ∀ u v : Z, (∃ i, marks i v = (u,v)) ↔ odd u = odd v := by decide

/-- Use the same orientation at both places. Reversing just the
second orientation changes which of the two bits the difference gives. -/
theorem read_difference : ∀ i j : Z,
    let (u,v) := marks i j
    D (label i j) = (u != v) ∧ F (label i j) = (u != -v) := by decide

theorem exchange : ∀ i j : Z, flips i j ↔
    marks i j = (0,2) ∨ marks i j = (2,0) := by decide

theorem separately : flips 1 2 ∧ (marks 1 2).1 = 0 ∧
    flips 1 0 ∧ (marks 1 0).2 = 0 := by decide

theorem together : ∀ i j : Z, flips i j → marks i j ≠ (0,0) := by decide

-- K gives (2,0). Both entries can be halved, but no pair of halves occurs.
theorem no_halves :
    (∃ u v : Z, (2*u,2*v) = marks 1 0) ∧
    ¬ ∃ i j : Z, (2*(marks i j).1,2*(marks i j).2) = marks 1 0 := by decide

end Client.Interchange
