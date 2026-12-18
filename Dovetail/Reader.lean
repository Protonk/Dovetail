import Std

/-!
A decision rule only sees the transcript, newest first. A finite derivation
records an actual halt. No time or query bound is assumed.
-/
namespace Dovetail.Reader

variable {Q R X : Type}

inductive Move (Q : Type) where
  | ask (q : Q)
  | stop (answer : Bool)

abbrev Rule (Q R : Type) := List (Q × R) → Move Q

inductive Ends (next : Rule Q R) (reply : Q → R) : List (Q × R) → Bool → Prop where
  | done {h b} (atEnd : next h = .stop b) : Ends next reply h b
  | step {h q b} (atStep : next h = .ask q)
      (rest : Ends next reply ((q, reply q) :: h) b) : Ends next reply h b

theorem finiteUse {next : Rule Q R} {reply : Q → R} {h b}
    (run : Ends next reply h b) :
    ∃ asks : List Q, ∀ other : Q → R, (∀ q ∈ asks, other q = reply q) →
      Ends next other h b := by
  induction run with
  | done e => exact ⟨[], fun _ _ => .done e⟩
  | @step h q b e _ ih =>
    obtain ⟨qs, replay⟩ := ih
    refine ⟨q :: qs, fun other agree => .step e ?_⟩
    rw [agree q List.mem_cons_self]
    exact replay other fun j hj => agree j (List.mem_cons_of_mem _ hj)

-- Pool the questions of finitely many accepting runs *before* choosing a match.
-- Each rule can represent a different fixed stream of private coins.
theorem jointUse {reply : Q → R} (rules : List (Rule Q R))
    (runs : ∀ next ∈ rules, Ends next reply [] true) :
    ∃ asks : List Q, ∀ other : Q → R, (∀ q ∈ asks, other q = reply q) →
      ∀ next ∈ rules, Ends next other [] true := by
  induction rules with
  | nil => exact ⟨[], fun _ _ _ h => nomatch h⟩
  | cons head rest ih =>
    obtain ⟨qs, headRun⟩ := finiteUse (runs head List.mem_cons_self)
    obtain ⟨rs, restRun⟩ := ih fun next h => runs next (List.mem_cons_of_mem _ h)
    refine ⟨qs ++ rs, fun other same next h => ?_⟩
    rcases List.mem_cons.mp h with rfl | member
    · exact headRun other fun q hq => same q (List.mem_append.mpr (.inl hq))
    · exact restRun other (fun q hq => same q (List.mem_append.mpr (.inr hq))) next member

-- A different input can match each finite list. No single impostor is required.
theorem noYes (observe : X → Q → R) (positive : X → Prop) (target : X)
    (matchList : ∀ qs : List Q, ∃ x, ¬ positive x ∧
      ∀ q ∈ qs, observe x q = observe target q)
    (next : Rule Q R)
    (sound : ∀ x, Ends next (observe x) [] true → positive x) :
    ¬ Ends next (observe target) [] true := by
  intro run
  obtain ⟨qs, replay⟩ := finiteUse run
  obtain ⟨x, neg, same⟩ := matchList qs
  exact neg (sound x (replay _ same))

end Dovetail.Reader
