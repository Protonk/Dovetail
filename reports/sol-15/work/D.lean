import Dovetail.VanishingTests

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

theorem size_changes :
    (prune lights observations narrowFirst).length <
    (prune lights observations broadFirst).length := by
  rw [short_result, long_result]
  decide

theorem same_original (x : Colour) :
    detects lights broadFirst x ↔ detects lights narrowFirst x := by
  have first : detects lights broadFirst x := by
    refine ⟨.broad, ?_, ?_⟩
    · simp [broadFirst]
    · cases x <;> rfl
  have second : detects lights narrowFirst x := by
    refine ⟨.broad, ?_, ?_⟩
    · simp [narrowFirst]
    · cases x <;> rfl
  exact iff_of_true first second

theorem same_detection (x : Colour) (hx : x ∈ observations) :
    detects lights (prune lights observations broadFirst) x ↔
    detects lights (prune lights observations narrowFirst) x :=
  (detects_prune lights broadFirst hx).trans
    ((same_original x).trans (detects_prune lights narrowFirst hx).symm)

theorem same_detection_of_colours (x : Colour) :
    detects lights [.red, .blue] x ↔ detects lights [.broad] x := by
  have hx : x ∈ observations := by cases x <;> simp [observations]
  simpa only [long_result, short_result] using same_detection x hx
