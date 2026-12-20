import Std

/-! Work on representatives. The index n means reduction modulo 2^n G.
For a finite group, supply any complete list to enumerate the replies. -/
namespace Dovetail.LocalCosets

variable {G : Type} [Lean.Grind.AddCommMonoid G]

def times : Nat → G → G
  | 0, x => x
  | n+1, x => let y := times n x; y + y

def Allows (n : Nat) (base reply : G) := ∃ z, base + times n z = reply

/-- A list of candidate movements suffices. Repeated replies are retained
so that the caller can track the corresponding choices of z. -/
def replies (n : Nat) (base : G) (moves : List G) :=
  moves.map (fun z => base + times n z)

variable {n : Nat} {x y : G}

theorem mem_replies {moves : List G} (full : ∀ z, z ∈ moves) :
    y ∈ replies n x moves ↔ Allows n x y := by
  simp [replies, List.mem_map, full, Allows]

theorem times_double (n : Nat) (z : G) :
    times n (z+z) = times (n+1) z := by
  induction n with
  | zero => rfl
  | succ k ih => exact congrArg (fun u => u+u) ih

/-- Project. The point stays the same and the set of permitted replies grows. -/
theorem forget (h : Allows (n+1) x y) : Allows n x y := by
  obtain ⟨z, hz⟩ := h
  exact ⟨z+z, by rw [times_double, hz]⟩

open Lean.Grind.AddCommMonoid in
private theorem double_sum (a b : G) : (a+b)+(a+b) = (a+a)+(b+b) := by
  rw [add_assoc a b, ← add_assoc b, add_comm b a, add_assoc a b b, add_assoc a a]

/-- Include. Doubling all permitted points gives precisely the new coset. -/
theorem double_iff :
    Allows (n+1) (x+x) y ↔ ∃ u, Allows n x u ∧ u+u = y := by
  constructor
  · rintro ⟨z, rfl⟩
    exact ⟨_, ⟨z, rfl⟩, double_sum _ _⟩
  · rintro ⟨_, ⟨z, rfl⟩, rfl⟩
    exact ⟨z, (double_sum _ _).symm⟩

theorem exact_of_killed (kill : ∀ z : G, times n z = 0) :
    Allows n x y ↔ x = y := by
  constructor
  · rintro ⟨z, rfl⟩
    rw [kill, Lean.Grind.AddCommMonoid.add_zero]
  · rintro rfl
    exact ⟨0, by rw [kill, Lean.Grind.AddCommMonoid.add_zero]⟩

end Dovetail.LocalCosets
