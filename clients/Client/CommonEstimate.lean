import Dovetail.CommonEstimate

namespace Client.CommonEstimate
open Dovetail.CommonEstimate

-- A moving bad choice. Each fixed choice is eventually good.
def late (_ n x : Nat) : Prop := x < n

example : ∀ x, ∃ N, ∀ n, N ≤ n → late 2 n x :=
  fun x => ⟨x+1, fun _ h => h⟩

example : ∀ N, ∃ n, N ≤ n ∧ ∃ x, ¬ late 2 n x :=
  fun N => ⟨N, Nat.le_refl _, N, Nat.lt_irrefl _⟩

-- A finite list of three directions is enough at this cut. The estimates
-- and the coefficient-order relation are inputs, for any coefficient type.
example {α : Type} [Zero α] {a : Nat} {c : Nat → α}
    (below : ∀ k, k < a → c k = 0)
    (high : (j n : Nat) → Fin (n+1) → Prop)
    (three : ∀ j, j < 3 → ∃ N, ∀ n, N ≤ n → ∀ x, high j n x)
    (mean : a ≤ 2 → ∀ N, ∃ n, N ≤ n ∧ ∃ x, ¬ high 2 n x) : c 2 = 0 :=
  vanishes high below (three 2 (by decide)) mean

-- The second coefficient alone is not controlled by a bound of two.
example : (∀ j : Nat, j < 2 → (if j = 2 then 1 else 0 : Nat) = 0) ∧
    (if (2 : Nat) = 2 then 1 else 0 : Nat) ≠ 0 := by
  constructor
  · intro j hj
    simp [Nat.ne_of_lt hj]
  · decide

end Client.CommonEstimate
