import Std

/-! Which later requests can be answered after keeping only one reading?
An illegal continuation can be represented by its own answer (e.g. none). -/
namespace Dovetail.AfterReading
variable {X R Q A : Type} {read : X → R} {ask : X → Q → A}

/-- All states with the same record answer every allowed request alike. -/
def Enough (read : X → R) (ask : X → Q → A) : Prop :=
  ∀ x y, read x = read y → ∀ q, ask x q = ask y q

theorem sufficient (run : R → Q → A) (correct : ∀ x q, run (read x) q = ask x q) :
    Enough read ask := by
  intro x y same q
  rw [← correct, ← correct y, same]

theorem distinguish {x y : X} {q : Q} (same : read x = read y)
    (split : ask x q ≠ ask y q) : ¬ Enough read ask :=
  fun h => split (h x y same q)

/-- A supplied representative for each reachable record gives a way to
run the computation. Agreement alone gives no algorithm for finding one. -/
theorem replay (pick : R → X) (rep : ∀ x, read (pick (read x)) = read x) :
    Enough read ask ↔ ∀ x q, ask (pick (read x)) q = ask x q :=
  ⟨fun h x => h _ x (rep x), fun h => sufficient (fun r => ask (pick r)) h⟩

/-- A single update of a reduced state suffices for arbitrary finite words
when it agrees with the full step on every reachable record. -/
theorem run {M : Type} {step : X → M → X} {update : R → M → R}
    (commute : ∀ x m, update (read x) m = read (step x m))
    (x : X) (ms : List M) :
    ms.foldl update (read x) = read (ms.foldl step x) := by
  induction ms generalizing x with
  | nil => rfl
  | cons m ms ih => simp only [List.foldl_cons, commute, ih]

end Dovetail.AfterReading
