import Dovetail.Reader

/-!
Only Charles's dated messages and Bob's enclosures are visible. The caller
specifies which enclosure streams are legal on each input and what it means
for the value on an input to lie in an enclosure.
-/
namespace Dovetail.Recognition

open Reader

variable {X C I : Type}

def Through {A : Type} (u v : Nat → A) (n : Nat) : Prop :=
  ∀ i, i ≤ n → u i = v i

def record (send : X → Nat → C) (x : X) (u : Nat → I) (i : Nat) : C × I :=
  (send x i, u i)

def Certifies (send : X → Nat → C) (legal : X → (Nat → I) → Prop)
    (zero : X → Prop) (x : X) (u : Nat → I) (n : Nat) : Prop :=
  ∀ y v, legal y v → Through (record send y v) (record send x u) n → zero y

def Gap (send : X → Nat → C) (inside : X → I → Prop)
    (zero : X → Prop) (x : X) (box : Nat → I) (n : Nat) : Prop :=
  ∀ y, Through (send y) (send x) n → inside y (box n) → zero y

variable {send : X → Nat → C} {legal : X → (Nat → I) → Prop}
  {inside : X → I → Prop} {zero : X → Prop} {x : X} {box : Nat → I}

-- Even a reader choosing dates adaptively uses a bounded part of this record.
theorem finite {next : Rule Nat (C × I)}
    (sound : ∀ y v, legal y v → Ends next (record send y v) [] true → zero y)
    (run : Ends next (record send x box) [] true) :
    ∃ n, Certifies send legal zero x box n := by
  obtain ⟨qs, replay⟩ := finiteUse run
  obtain ⟨n, bound⟩ := ceiling id qs
  exact ⟨n, fun y v h same =>
    sound y v h (replay _ fun i hi => same i (bound i hi))⟩

-- At a nested reference sequence, every input in the last box can replay
-- the entire prefix if arbitrary truthful prefixes may be extended.
theorem certifies_iff (n : Nat)
    (honest : ∀ y v, legal y v → ∀ i, inside y (v i))
    (nested : ∀ y i j, i ≤ j → inside y (box j) → inside y (box i))
    (extend : ∀ y, (∀ i, i ≤ n → inside y (box i)) →
      ∃ v, legal y v ∧ Through v box n) :
    Certifies send legal zero x box n ↔ Gap send inside zero x box n := by
  constructor
  · intro cert y same mem
    obtain ⟨v, ok, agree⟩ := extend y (fun i hi => nested y i n hi mem)
    exact cert y v ok fun i hi => Prod.ext (same i hi) (agree i hi)
  · intro gap y v ok agree
    apply gap y (fun i hi => congrArg Prod.fst (agree i hi))
    have e : v n = box n := congrArg Prod.snd (agree n (Nat.le_refl n))
    rw [← e]
    exact honest y v ok n

-- An exclusion found on one reference sequence works on other schedules.
-- Wait for both the messages and an enclosure inside the protected box.
theorem transfer {y : X} {v : Nat → I} {n m : Nat}
    (gap : Gap send inside zero x box n)
    (honest : ∀ z w, legal z w → ∀ i, inside z (w i))
    (messages : Through (send y) (send x) n)
    (narrow : ∀ z, inside z (v m) → inside z (box n)) :
    Certifies send legal zero y v (max n m) := by
  intro z w ok agree
  apply gap z
  · intro i hi
    have e : send z i = send y i :=
      congrArg Prod.fst (agree i (Nat.le_trans hi (Nat.le_max_left _ _)))
    exact e.trans (messages i hi)
  · have e : w m = v m := congrArg Prod.snd (agree m (Nat.le_max_right _ _))
    apply narrow
    rw [← e]
    exact honest z w ok m

end Dovetail.Recognition
