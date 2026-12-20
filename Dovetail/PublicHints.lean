import Std

/-! Public hints on a fixed set of possible starts.
The newest revealed decision is at the head of the list. A publication can
use the current decision, the past and the original start, hence also any
earlier publication under the same deterministic rule. -/
namespace Dovetail.PublicHints

variable {X H V : Type}

/-- At each node pick two different hints. Each has to allow either
decision and the remaining rounds. Extra hints can only raise the cost
of making the same guarantee for every public record. -/
def Room [DecidableEq H] (give : List Bool → X → Bool → H)
    (past : List Bool) (xs : List X) : Nat → Prop
  | 0 => xs ≠ []
  | n+1 => ∃ u v, u ≠ v ∧ ∀ c : Bool,
      Room give (c :: past) (xs.filter fun x => decide (give past x c = u)) n ∧
      Room give (c :: past) (xs.filter fun x => decide (give past x c = v)) n

private theorem disjoint [DecidableEq H] (f : X → H) (xs : List X) {u v : H}
    (diff : u ≠ v) :
    (xs.filter fun x => decide (f x = u)).length +
    (xs.filter fun x => decide (f x = v)).length ≤ xs.length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.filter_cons, List.filter_cons]
    by_cases a : f x = u
    · simp [a, diff]
      omega
    · simp [a]
      split
      · rw [List.length_cons]
        omega
      · omega

/-- Fix the next decision to false throughout. Even this one word
requires a distinct start for each of the binary hint histories. -/
theorem capacity [DecidableEq H] {give : List Bool → X → Bool → H}
    {past : List Bool} {xs : List X} {n : Nat} (h : Room give past xs n) :
    2^n ≤ xs.length := by
  induction n generalizing past xs with
  | zero =>
    rw [Room] at h
    cases xs <;> simp_all
  | succ n ih =>
    rw [Room] at h
    obtain ⟨u, v, diff, choices⟩ := h
    have left := ih (choices false).1
    have right := ih (choices false).2
    have bound := disjoint (fun x => give past x false) xs diff
    rw [Nat.pow_succ]
    omega

/-- At the return, the last mark is the departure mark XOR the decision.
Assume either decision is still allowed from *each* state in the archive. -/
def Closes (archive : X → V) (mark : X → Bool) : Prop :=
  ∀ x y a b, archive x = archive y → (mark x ^^ a) = (mark y ^^ b) → a = b

theorem criterion (archive : X → V) (mark : X → Bool) :
    Closes archive mark ↔ ∀ x y, archive x = archive y → mark x = mark y := by
  constructor
  · intro ok x y same
    exact ok x y (mark x) (mark y) same (by simp)
  · intro known x y a b same equal
    rw [known x y same] at equal
    cases mark y <;> simp_all

/-- An old mark is usable at any later book, with all decisions in between. -/
def carry (first : Bool) : List Bool → Bool
  | [] => first
  | c :: cs => carry first cs ^^ c

theorem recover (first : Bool) (past : List Bool) (c : Bool) :
    (carry first past ^^ carry first (c :: past)) = c := by
  simp only [carry]
  cases carry first past <;> simp

end Dovetail.PublicHints
