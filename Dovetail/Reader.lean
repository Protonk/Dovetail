import Std

/-!
A decision rule only sees the transcript, oldest first. A finite derivation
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
      (rest : Ends next reply (h ++ [(q, reply q)]) b) : Ends next reply h b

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
-- Each rule is a named procedure, with any private instructions fixed.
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

theorem unique {next : Rule Q R} {reply : Q → R} {h a b}
    (x : Ends next reply h a) (y : Ends next reply h b) : a = b := by
  induction x with
  | done e =>
    cases y with
    | done f => rw [e] at f; exact Move.stop.inj f
    | step f _ => rw [e] at f; contradiction
  | step e _ ih =>
    cases y with
    | done f => rw [e] at f; contradiction
    | step f rest =>
      rw [e] at f
      cases Move.ask.inj f
      exact ih rest

-- A standard for which sets of named readers suffice. Names carry no weights.
abbrev Standard (I : Type) := (I → Prop) → Prop

variable {I : Type}

-- When the whole set suffices, so does some stage of every increasing exhaustion.
def AtSomeStage (P : Standard I) : Prop :=
  ∀ (A : I → Prop) (C : Nat → I → Prop),
    (∀ i, A i ↔ ∃ n, C n i) →
    (∀ n m, n ≤ m → ∀ i, C n i → C m i) →
    P A → ∃ n, P (C n)

theorem ceiling (size : Q → Nat) (qs : List Q) : ∃ n, ∀ q ∈ qs, size q ≤ n := by
  induction qs with
  | nil => exact ⟨0, by simp⟩
  | cons q qs ih =>
    obtain ⟨n, le⟩ := ih
    refine ⟨max (size q) n, fun j hj => ?_⟩
    rcases List.mem_cons.mp hj with rfl | h
    · exact Nat.le_max_left _ _
    · exact Nat.le_trans (le _ h) (Nat.le_max_right _ _)

-- At each stage one opposite input defeats every member of that stage.
-- The set of names can be infinite. Divergence earns neither answer.
theorem obstructionByStage (size : Q → Nat) (observe : X → Q → R)
    (target : X) (rival : X → Prop)
    (matchesAt : ∀ n, ∃ x, rival x ∧
      ∀ q, size q ≤ n → observe x q = observe target q)
    (rules : I → Rule Q R) (P N : Standard I)
    (stage : AtSomeStage P)
    (overlap : ∀ A B, P A → N B → ∃ i, A i ∧ B i)
    (ref : P fun i => Ends (rules i) (observe target) [] true)
    (others : ∀ x, rival x → N fun i => Ends (rules i) (observe x) [] false) :
    False := by
  let C := fun (n : Nat) (i : I) =>
    ∀ reply : Q → R, (∀ q, size q ≤ n → reply q = observe target q) →
      Ends (rules i) reply [] true
  have exhaust : ∀ i, Ends (rules i) (observe target) [] true ↔ ∃ n, C n i := by
    intro i
    constructor
    · intro run
      obtain ⟨qs, replay⟩ := finiteUse run
      obtain ⟨n, le⟩ := ceiling size qs
      exact ⟨n, fun reply same => replay reply fun q h => same q (le _ h)⟩
    · rintro ⟨n, all⟩
      exact all _ (fun _ _ => rfl)
  obtain ⟨n, enough⟩ := stage _ C exhaust
    (fun _ _ nm _ hit reply same => hit reply (fun q h => same q (Nat.le_trans h nm))) ref
  obtain ⟨x, neg, same⟩ := matchesAt n
  obtain ⟨i, first, second⟩ := overlap _ _ enough (others x neg)
  exact Bool.noConfusion (unique (first _ same) second)

end Dovetail.Reader
