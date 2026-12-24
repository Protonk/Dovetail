import Dovetail.Recovery
import Client.UsingJointImage

/-! The same question as the two OCaml clients, stated on the listed histories. -/
namespace Client.Recovery
open Dovetail.Recovery

private theorem equality {A : Type} : Equivalence (@Eq A) :=
  ⟨fun _ => rfl, Eq.symm, Eq.trans⟩

def starts : List Nat := [0, 1, 53, 54]
def visited (x : Nat) := decide (53 ≤ x ∧ x < 55)
def marked (x : Nat) := (visited x, x % 2)

theorem first : Conflict visited id Eq Eq starts 0 1 := by
  unfold Conflict starts visited
  decide

theorem parity : ∃ table, Valid marked id Eq Eq starts table := by
  rw [decoder_iff _ _ _ _ _ equality equality]
  simp [Agrees, starts, marked, visited]

def clocks := Dovetail.JointImage.joint Clocks.six Clocks.four

theorem period : ∃ table, Valid clocks id Eq Eq (List.range 12) table := by
  rw [decoder_iff _ _ _ _ _ equality equality]
  intro x hx y hy e
  have a := congrArg (fun p => p.1.val) e
  have b := congrArg (fun p => p.2.val) e
  change x % 6 = y % 6 at a
  change x % 4 = y % 4 at b
  change x = y
  simp only [List.mem_range] at hx hy
  omega

theorem two_periods : Conflict clocks id Eq Eq (List.range 24) 0 12 := by
  unfold Conflict
  decide

end Client.Recovery
