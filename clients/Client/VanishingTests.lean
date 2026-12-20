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

-- One broad lamp sees both colours. Either pair of narrow lamps or one
-- broad lamp suffices. Starting with the broad lamp loses the shorter list.
namespace Client.Lamps
open Dovetail.VanishingTests

inductive Colour where
  | red | blue
  deriving DecidableEq

inductive Lamp where
  | red | blue | broad
  deriving DecidableEq

def lights : Lamp → Colour → Bool
  | .red, .red => true
  | .blue, .blue => true
  | .broad, _ => true
  | _, _ => false

def observations : List Colour := [.red, .blue]
def narrowFirst : List Lamp := [.red, .blue, .broad]
def broadFirst : List Lamp := [.broad, .red, .blue]

theorem short_result : prune lights observations narrowFirst = [.broad] := by decide

theorem long_result : prune lights observations broadFirst = [.red, .blue] := by decide

theorem same (x : Colour) (hx : x ∈ observations) :
    detects lights [.red, .blue] x ↔ detects lights [.broad] x := by
  have h : broadFirst.Perm narrowFirst :=
    (@List.perm_middle Lamp .broad [.red, .blue] []).symm
  rw [← long_result, ← short_result, detects_prune lights _ hx, detects_prune lights _ hx]
  exact detects_perm lights h x

end Client.Lamps
