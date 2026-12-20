import Std

/-! A candidate may, for example, be a list of generators of a subspace.
The caller supplies the test for vanishing on that candidate. -/
namespace Dovetail.VanishingTests

variable {T X : Type} (vanishes : T → X → Bool)

def survivors (tests : List T) (x : X) : List T :=
  tests.filter (fun t => vanishes t x)

def detects (tests : List T) (x : X) : Prop :=
  ∃ t ∈ tests, vanishes t x = true

theorem detects_perm {ts us : List T} (h : ts.Perm us) (x : X) :
    detects vanishes ts x ↔ detects vanishes us x := by
  simp only [detects, h.mem_iff]

theorem mem_survivors {tests : List T} {x : X} {t : T} :
    t ∈ survivors vanishes tests x ↔ t ∈ tests ∧ vanishes t x = true :=
  List.mem_filter

/-- Delete every copy of a label. Multiplicity cannot make it dispensable. -/
def omitTest [DecidableEq T] (t : T) (tests : List T) :=
  tests.filter (fun u => decide (u ≠ t))

theorem sole_iff_indispensable [DecidableEq T] (eligible : X → Prop)
    (tests : List T) (t : T) :
    (∃ x, eligible x ∧ t ∈ survivors vanishes tests x ∧
      ∀ u ∈ survivors vanishes tests x, u = t) ↔
    (∃ x, eligible x ∧ detects vanishes tests x ∧
      ¬ detects vanishes (omitTest t tests) x) := by
  simp only [mem_survivors, detects, omitTest, List.mem_filter, decide_eq_true_eq]
  constructor
  · rintro ⟨x, hx, ht, only⟩
    refine ⟨x, hx, ⟨t, ht⟩, ?_⟩
    rintro ⟨u, ⟨hu, ne⟩, h⟩
    exact ne (only u ⟨hu, h⟩)
  · rintro ⟨x, hx, ⟨u, hu, h⟩, lost⟩
    have only : ∀ v, v ∈ tests ∧ vanishes v x = true → v = t := by
      rintro v ⟨hv, ok⟩
      by_cases he : v = t
      · exact he
      · exact False.elim (lost ⟨v, ⟨hv, he⟩, ok⟩)
    exact ⟨x, hx, only u ⟨hu, h⟩ ▸ And.intro hu h, only⟩

variable [DecidableEq T]

private def tryDrop (xs : List X) (current : List T) (t : T) : List T :=
  let rest := omitTest t current
  if xs.all (fun x => !(vanishes t x) || rest.any (fun u => vanishes u x))
  then rest else current

/-- Recheck after each deletion. Two interchangeable tests cannot both
be discarded just because each can be omitted from the original list.
Greedy deletion preserves detection on the given candidates. The number
of retained tests can depend on their order. See the two lamp orders in
Client.VanishingTests. -/
def prune (xs : List X) (tests : List T) : List T :=
  tests.foldl (tryDrop vanishes xs) tests

theorem detects_prune {xs : List X} (tests : List T) {x : X} (hx : x ∈ xs) :
    detects vanishes (prune vanishes xs tests) x ↔ detects vanishes tests x := by
  suffices ∀ work current : List T,
      detects vanishes (work.foldl (tryDrop vanishes xs) current) x ↔
      detects vanishes current x from this tests tests
  intro work
  induction work with
  | nil => intro current; rfl
  | cons t ts ih =>
    intro current
    rw [List.foldl_cons, ih]
    dsimp only [tryDrop]
    split
    · rename_i safe
      constructor
      · rintro ⟨u, hu, ok⟩
        exact ⟨u, (List.mem_filter.mp hu).1, ok⟩
      · rintro ⟨u, hu, ok⟩
        by_cases he : u = t
        · subst u
          have h := List.all_eq_true.mp safe x hx
          simpa [ok, List.any_eq_true, detects] using h
        · exact ⟨u, List.mem_filter.mpr ⟨hu, decide_eq_true he⟩, ok⟩
    · rfl

end Dovetail.VanishingTests
