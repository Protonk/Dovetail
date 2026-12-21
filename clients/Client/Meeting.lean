import Dovetail.Meeting
open Dovetail.Meeting

namespace Client.Meeting

/-- On the first four passes of the pulse the first two agree,
pass three fails, and pass four meets at zero. -/
def same (k : Nat) (x : Int) : Prop := k ≤ 2 ∨ (k = 4 ∧ x = 0)

theorem moving (site : Nat → Int) : (∀ i, i < 4 → same (i+1) (site i)) ↔
    (∀ k, k ≤ 4 → ∀ x, same k x) := by
  refine through same (by intro x; exact Or.inl (by decide)) ?_ site 4
  intro k prev x y hx
  have h := prev 1
  unfold same at *
  omega

theorem latest : same 4 0 ∧ ¬ same 4 1 ∧ ¬ same 3 0 := by
  unfold same
  omega

-- Pass five at -1, 0, 1 in units of 1/24. Each side works alone.
theorem twelve : second 0 12 168 - second (-168) (-12) 0 = 288 := by
  apply recover (k := 24) (m := 0) <;> decide

theorem twice : second 1 12 23 - second (-23) (-12) (-1) = 0 := by
  apply recover (k := 24) (m := 0) <;> decide

end Client.Meeting
