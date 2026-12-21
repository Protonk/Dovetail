import Std

/-! Which two comparisons can we reverse together while preserving a record?
Use the actual movements as the domain. The record may contain many readings. -/
namespace Dovetail.Interchange

variable {X V : Type}

/-- The same record occurs with two different answers. -/
def Rivals (record : X → V) (bit : X → Bool) : Prop :=
  ∃ x y, record x = record y ∧ bit x ≠ bit y

def Both (record : X → V) (zero : V) (f g : X → Bool) : Prop :=
  ∃ x, record x = zero ∧ f x = true ∧ g x = true

/-- Two failures of determination supply one movement. Subtraction
takes equal records to zero and acts on bits by addition modulo two. -/
theorem criterion (record : X → V) (f g : X → Bool) (base : X)
    (hf : f base = false) (hg : g base = false) (sub : X → X → X)
    (cancel : ∀ x y, record x = record y → record (sub x y) = record base)
    (df : ∀ x y, f (sub x y) = (f x ^^ f y))
    (dg : ∀ x y, g (sub x y) = (g x ^^ g y)) :
    Both record (record base) f g ↔ Rivals record f ∧ Rivals record g := by
  constructor
  · rintro ⟨x, same, a, b⟩
    exact ⟨⟨x, base, same, by simp [a, hf]⟩, ⟨x, base, same, by simp [b, hg]⟩⟩
  · rintro ⟨⟨x,y,h,ne⟩, ⟨u,v,k,diff⟩⟩
    have z := cancel x y h
    have t := cancel u v k
    have xor : ∀ i j : Bool, i ≠ j → (i ^^ j) = true := by decide
    have a : f (sub x y) = true := (df x y).trans (xor _ _ ne)
    have b : g (sub u v) = true := (dg u v).trans (xor _ _ diff)
    cases c : g (sub x y) with
    | true => exact ⟨_, z, a, c⟩
    | false =>
      cases d : f (sub u v) with
      | true => exact ⟨_, t, d, b⟩
      | false =>
        exact ⟨_, cancel _ _ (z.trans t.symm), by rw [df,a,d]; rfl, by rw [dg,c,b]; rfl⟩

/-- If the record already supplies the sum, either pair of rivals suffices. -/
theorem same_rivals {record : X → V} {f g : X → Bool}
    (sum : ∀ x y, record x = record y → (f x ^^ g x) = (f y ^^ g y)) :
    Rivals record f ↔ Rivals record g := by
  have step : ∀ a b c d : Bool, (a ^^ b) = (c ^^ d) → (a ≠ c ↔ b ≠ d) := by decide
  constructor
  · rintro ⟨x,y,h,d⟩
    exact ⟨x,y,h,(step _ _ _ _ (sum x y h)).mp d⟩
  · rintro ⟨x,y,h,d⟩
    exact ⟨x,y,h,(step _ _ _ _ (sum x y h)).mpr d⟩

/-- To keep a class and clear the record, the half used in the
correction must itself come from a single allowed input. -/
theorem clear {C : Type} (classOf : X → C) (record : X → V) (zero : V) (twice : V → V)
    (adjust : X → X → X)
    (coset : ∀ x z, classOf z = classOf x ↔ ∃ y, z = adjust x y)
    (law : ∀ x y, record (adjust x y) = zero ↔ record x = twice (record y))
    (x : X) :
    (∃ z, classOf z = classOf x ∧ record z = zero) ↔
    ∃ h, (∃ y, record y = h) ∧ record x = twice h := by
  constructor
  · rintro ⟨z, same, moves⟩
    obtain ⟨y,rfl⟩ := (coset x z).mp same
    exact ⟨_, ⟨y,rfl⟩, (law x y).mp moves⟩
  · rintro ⟨_, ⟨y,rfl⟩, half⟩
    exact ⟨_, (coset x _).mpr ⟨y,rfl⟩, (law x y).mpr half⟩

end Dovetail.Interchange
