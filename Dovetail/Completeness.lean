import Dovetail.Finality

/-!
A local verifier reads just an input and a proposal. Truth of a statement
about all inputs has no place in that type. The search can observe even an
unreliable hint. Fairness must be established for each schedule used.
-/
namespace Dovetail.Certificate

variable {I C : Type} (accept : I → C → Bool) (goal : I → Prop)
  (offer : I → Nat → C)

def Sound := ∀ i c, accept i c = true → goal i
def Adequate := ∀ i, goal i → ∃ c, accept i c = true
def Fair := ∀ i c, ∃ n, offer i n = c

/-- A finite budget of n attempts. False is a report about those attempts. -/
def found (i : I) (n : Nat) : Bool :=
  (List.range n).any fun j => accept i (offer i j)

theorem found_iff (i : I) (n : Nat) :
    found accept offer i n = true ↔ ∃ j < n, accept i (offer i j) = true := by
  simp [found]

theorem accepted (sound : Sound accept goal) (i : I) (n : Nat)
    (h : found accept offer i n = true) : goal i := by
  obtain ⟨j, _, hj⟩ := (found_iff accept offer i n).mp h
  exact sound i (offer i j) hj

theorem eventually (fair : Fair offer) (i : I) :
    (∃ n, found accept offer i n = true) ↔ ∃ c, accept i c = true := by
  constructor
  · rintro ⟨n, h⟩
    obtain ⟨j, _, hj⟩ := (found_iff accept offer i n).mp h
    exact ⟨_, hj⟩
  · rintro ⟨c, hc⟩
    obtain ⟨j, hj⟩ := fair i c
    exact ⟨j+1, (found_iff accept offer i (j+1)).mpr ⟨j, Nat.lt_succ_self j, hj.symm ▸ hc⟩⟩

theorem change_schedule (other : I → Nat → C) (f : Fair offer) (g : Fair other) (i : I) :
    (∃ n, found accept offer i n = true) ↔ ∃ n, found accept other i n = true :=
  (eventually accept offer f i).trans (eventually accept other g i).symm

/-- Two obligations. All goals hold, and the language can express a proof
    whenever the goal holds. Neither obligation goes into a local check. -/
theorem universal (sound : Sound accept goal) (fair : Fair offer) :
    (∀ i, ∃ n, found accept offer i n = true) ↔ (∀ i, goal i) ∧ Adequate accept goal := by
  constructor
  · intro total
    have h (i : I) := (eventually accept offer fair i).mp (total i)
    refine ⟨fun i => ?_, fun i _ => h i⟩
    obtain ⟨c, hc⟩ := h i
    exact sound i c hc
  · rintro ⟨all, language⟩ i
    exact (eventually accept offer fair i).mpr (language i (all i))

/-- A proposed global premise H has to pay for both obligations. -/
theorem conditional (H : Prop) (holds : H → ∀ i, goal i)
    (express : H → Adequate accept goal) (fair : Fair offer) (h : H) :
    ∀ i, ∃ n, found accept offer i n = true :=
  fun i => (eventually accept offer fair i).mpr (express h i (holds h i))

/-- In the rank setting the semantic target includes *both* inequalities.
    The checker must certify an agreement and protect it against later changes. -/
theorem paired (s : I → Reports) (a b : I → Nat)
    (honest : ∀ i, (s i).Sound (a i) (b i))
    (acc : ∀ i, (s i).Accumulates)
    (hit : ∀ i, (s i).Attains (a i) (b i))
    (protect : ∀ i c, accept i c = true →
      ∃ t, (s i).Agrees t ∧ (s i).FixedFrom t) (fair : Fair offer) :
    (∀ i, ∃ n, found accept offer i n = true) ↔
      (∀ i, a i = b i) ∧ Adequate accept (fun i => a i = b i) :=
  universal accept _ offer (fun i c hc =>
    ((s i).equal_iff (honest i) (acc i) (hit i)).mpr (protect i c hc)) fair

end Dovetail.Certificate
