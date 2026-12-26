import Dovetail.PrimeChoice

namespace Client.PrimeChoice
open Dovetail.PrimeChoice

theorem cost : ∀ k d : Nat, 4 * k ≤ 2 * d → 2 * k ≤ d := by omega

/-- If a question has a budget of two sign changes per degree, separating
    both matchings on the specified angular order requires degree ≥ 2k. -/
theorem shared {k d : Nat} {c : Labelling}
    (p : First k c) (q : Second k c)
    (budget : changes ((angular k).map c) ≤ 2*d) :
    2*k ≤ d := by
  rw [common_changes p q] at budget
  exact cost k d budget

theorem sharp (k : Nat) :
    ∃ c, First k c ∧ Second k c ∧ changes ((angular k).map c) = 2*(2*k) := by
  obtain ⟨p,q⟩ := allowed (n := 3*k) true
  exact ⟨alternating true, p, q, (common_changes p q).trans (by omega)⟩

theorem separately {k : Nat} (hk : 0 < k) :
    (First k xSign ∧ changes ((angular k).map xSign) = 2) ∧
    (Second k ySign ∧ changes ((angular k).map ySign) = 2) :=
  ⟨⟨x_separates k, x_changes hk⟩, ⟨y_separates k, y_changes hk⟩⟩

example : angular 2 = [2,5,8,11,4,10,0,3,6,9,1,7] := by decide

theorem twelve {d : Nat} {c : Labelling}
    (p : First 2 c) (q : Second 2 c)
    (budget : changes ((angular 2).map c) ≤ 2*d) :
    4 ≤ d :=
  shared p q budget

theorem extreme_cost {k d : Nat} {c : Labelling}
    (p : P (4*k) c) (q : Q (4*k) c)
    (budget : changes ((extreme k).map c) ≤ 2*d) :
    4*k ≤ d := by
  rw [extreme_changes p q] at budget
  omega

end Client.PrimeChoice
