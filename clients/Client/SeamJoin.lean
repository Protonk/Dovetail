import Client.SeamNames
import Client.SeamSignal
import Client.SeamGaps
import Client.SeamString

namespace Client.SeamJoin
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R] [DecidableLE R]

private theorem minimum (f : Int → R) (n : Nat) :
    ∃ i : Int, 0 ≤ i ∧ i ≤ n ∧ ∀ j : Int, 0 ≤ j → j ≤ n → f i ≤ f j := by
  induction n with
  | zero =>
    refine ⟨0, by omega, by omega, ?_⟩
    intro j h k
    have : j=0 := by omega
    grind
  | succ n ih =>
    obtain ⟨i,a,b,low⟩ := ih
    let t : Int := ↑(n+1)
    by_cases test : f i ≤ f t
    · refine ⟨i,a,by omega,?_⟩
      intro j u v
      by_cases hj : j=t
      · exact hj ▸ test
      · exact low j u (by omega)
    · refine ⟨t,by omega,by omega,?_⟩
      intro j u v
      by_cases hj : j=t
      · grind
      · have := low j u (by omega)
        grind

/-- Two local displacement laws for a strip of 55 phases.
    In this proof the input is the actual normalized table. -/
theorem returns (z e d : R) (y : Int → R)
    (data : 9<31*z ∧ 24*z<7 ∧ e=7*z-2 ∧ d=7-24*z)
    (unit : ∀ i, 0 ≤ i → i<55 → 0 ≤ y i ∧ y i<1)
    (seven : ∀ i, 7 ≤ i → i<31 →
      y (i-7)=y i-e ∨ y (i-7)=y i-e+1)
    (later : ∀ i, 0 ≤ i → i<31 →
      y (i+24)=y i-d ∨ y (i+24)=y i-d+1) :
    (∃ j, 0 ≤ j ∧ j<31 ∧ 10-e-y j ≤ 9) ∧
    (∃ j, 0 ≤ j ∧ j<55 ∧ 10-e-y j < 9) := by
  obtain ⟨pd,de,_,_⟩ := SeamSignal.pitch z e d data
  obtain ⟨i,lo,hi,best⟩ := minimum y 30
  have bound := unit i lo (by omega)
  have endTest (j : Int) := SeamString.meter e (y j) (10-e-y j) rfl
  by_cases a : i<7
  · have m := SeamGaps.least (y i) (y (i+24)) d
      ⟨pd, bound.1, best _ (by omega) (by omega), later i lo (by omega)⟩
    have h : 1-e < y (i+24) := by grind
    have c := endTest (i+24)
    exact ⟨⟨i+24,by omega,by omega,by grind⟩,⟨i+24,by omega,by omega,by grind⟩⟩
  · have date := SeamNames.dates i 31 ⟨by omega, by omega⟩
    have m := SeamGaps.least (y i) (y (i-7)) e
      ⟨by grind,bound.1,best _ (by omega) (by omega),seven i (by omega) (by omega)⟩
    have early : 0 ≤ i-7 := by have := date.1; omega
    have late : i+24 < 55 := by have := date.2.1; omega
    refine ⟨⟨i-7,early,by omega,(endTest _).1.mpr m.1⟩,?_⟩
    by_cases contact : y i=0
    · have b := later i lo (by omega)
      have u := unit (i+24) (by omega) (by omega)
      exact ⟨i+24,by omega,late,(endTest _).2.mpr (by grind)⟩
    · exact ⟨i-7,by omega,by omega,(endTest _).2.mpr (by grind)⟩

end Client.SeamJoin
