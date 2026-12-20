import Dovetail.VisibleDimension

namespace Client.Visibility
open Dovetail.VisibleDimension

-- The list is indexed by the log base two of the number of triples.
example : (List.range 4).map (fun d => candidates 4 d 1) =
    [[0], [2], [2], [4]] := by decide

-- Losing a second dimension defeats the inference.
example : candidates 4 2 2 = [2,4] := by decide

-- One witnessed nonzero class survives every step, even if we do not have two.
theorem noLaterDrop (dim : Nat → Nat) (n : Nat)
    (paired : ∀ i, dim (i+1) ≤ dim i ∧ dim (i+1) % 2 = dim i % 2)
    (witness : ∀ i, 1 ≤ dim i) (now : dim n = 2) (m : Nat) (h : n ≤ m) :
    dim m = 2 := by
  exact (stable (n := n) (lower := 1) paired
    (fun i _ => witness i) (by omega) m h).trans now

-- Without a permanent witness a drop from two to zero is possible.
def disappears (i : Nat) := if i = 0 then 2 else 0
example : (∀ i, disappears (i+1) ≤ disappears i ∧
    disappears (i+1) % 2 = disappears i % 2) ∧ disappears 1 ≠ disappears 0 := by
  constructor
  · intro i; cases i <;> simp [disappears]
  · decide

-- A different problem. Starting from seven, see four, and lose at most one.
example (d : Nat → Nat) (start : d 0 = 7)
    (step : ∀ i, d (i+1) ≤ d i ∧ d (i+1) % 2 = d i % 2) (n : Nat)
    (h : 4 ≤ d n ∧ d n ≤ 4 + 1) : d n = 5 := by
  have hc := of_reading step h
  rw [start] at hc
  exact unique_of_loss_one hc (by decide)

end Client.Visibility
