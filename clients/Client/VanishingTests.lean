import Dovetail.VanishingTests

/-! Testing spans in a binary plane. A check vanishes on the span iff
it vanishes on each listed generator. The fourth label repeats the first. -/
namespace Client.Plane

open Dovetail.VanishingTests

abbrev Vector := Bool × Bool
inductive Check where
  | left | right | parity | duplicate
  deriving DecidableEq
open Check

def bit : Check → Vector → Bool
  | left, v | duplicate, v => v.1
  | right, v => v.2
  | parity, v => v.1 ^^ v.2

def vanishes (c : Check) (basis : List Vector) := basis.all fun v => !(bit c v)

def tests := [left, right, parity, duplicate]
def diagonal : List Vector := [(true, true)]
def casesToCheck : List (List Vector) :=
  [[], [(true, false)], [(false, true)], diagonal, [(true, false), (false, true)]]

example : survivors vanishes tests diagonal = [parity] := by decide
example : survivors vanishes tests [(true, false), (false, true)] = [] := by decide

example : ∃ x ∈ casesToCheck, detects vanishes tests x ∧
    ¬ detects vanishes (omitTest parity tests) x := by
  apply (sole_iff_indispensable vanishes (· ∈ casesToCheck) tests parity).mp
  exact ⟨diagonal, by decide, by decide, by decide⟩

-- Deleting both repeated labels would lose the vertical line.
example : survivors vanishes [right, parity] [(false, true)] = [] := by decide

theorem reduced : prune vanishes casesToCheck tests = [right, parity, duplicate] := by decide

example {basis : List Vector} (h : basis ∈ casesToCheck) :
    detects vanishes [right, parity, duplicate] basis ↔ detects vanishes tests basis := by
  rw [← reduced]
  exact detects_prune vanishes tests h

end Client.Plane
