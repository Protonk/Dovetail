import Std

/-! What does a recipient learn when a request arrives?
The domain is the allowed histories. A view includes everything available
at a specified instant, including earlier messages and their order. -/
namespace Dovetail.Request

variable {X V : Type}

def Knows (view : X → V) (P : X → Prop) (x : X) : Prop :=
  ∀ y, view y = view x → P y

/-- Give a rival history from before receipt and rule out every rival after. -/
def Learns (view : X → V) (ask : X → Bool) (P : X → Prop) (x : X) : Prop :=
  (∃ y, view y = view x ∧ ¬ P y) ∧ Knows (fun y => (view y, ask y)) P x

theorem Learns.not_before {view : X → V} {ask : X → Bool} {P : X → Prop} {x : X}
    (h : Learns view ask P x) : ¬ Knows view P x := by
  obtain ⟨y, same, no⟩ := h.1
  exact fun knew => no (knew y same)

/-- An actual request is the first evidence for P exactly when the
recipient still had a counterexample immediately before receipt. -/
theorem on_receipt {view : X → V} {ask : X → Bool} {P : X → Prop} {x : X}
    (valid : ∀ y, ask y = true → P y) (got : ask x = true) :
    Learns view ask P x ↔ ∃ y, view y = view x ∧ ¬ P y := by
  constructor
  · exact fun h => h.1
  · intro rival
    refine ⟨rival, ?_⟩
    intro z eq
    exact valid z ((congrArg Prod.snd eq).trans got)

/-- The issuer who decides from their own view can already infer P. -/
theorem issuer {view : X → V} {P : X → Prop} (issue : V → Bool)
    (valid : ∀ y, issue (view y) = true → P y)
    {x : X} (sent : issue (view x) = true) : Knows view P x := by
  intro y same
  exact valid y (by rw [same]; exact sent)

/-- Fix one path of a deterministic conversation. At a given prefix
the next observed message puts a condition on just its speaker's input.
The condition can depend on the whole prefix. -/
abbrev Step (A B : Type) := Sum (A → Prop) (B → Prop)

variable {A B : Type}

def Fits : List (Step A B) → A → B → Prop
  | [], _, _ => True
  | .inl test :: rest, a, b => test a ∧ Fits rest a b
  | .inr test :: rest, a, b => test b ∧ Fits rest a b

/-- With all input pairs initially available, crossing two pairs
consistent with the same conversation keeps every message. -/
theorem cross {h : List (Step A B)} {a a' : A} {b b' : B}
    (ab : Fits h a b) (other : Fits h a' b') : Fits h a b' := by
  induction h with
  | nil => trivial
  | cons test rest ih =>
    cases test with
    | inl _ => exact ⟨ab.1, ih ab.2 other.2⟩
    | inr _ => exact ⟨other.1, ih ab.2 other.2⟩

/-- Just before a request issued by the second speaker that requires
equality, the conversation already fixes the first speaker's input. -/
theorem before {h : List (Step A A)} (issue : A → Bool)
    (valid : ∀ u v, Fits h u v → issue v = true → u = v)
    {a b : A} (actual : Fits h a b) (sent : issue b = true) :
    ∀ u v, Fits h u v → u = a := by
  intro u v fits
  exact (valid u b (cross fits actual) sent).trans (valid a b actual sent).symm

end Dovetail.Request
