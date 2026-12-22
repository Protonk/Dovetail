import Dovetail.TwoReadings

/-! A quotation can be any scalar. To accept a commission the clerk
must also exhibit a surviving slip with that reading. -/
namespace Dovetail.Commission
open Lean.Grind Dovetail.TwoReadings

variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

def Fits (s : R → Prop) (x c : R) :=
  ∀ y, s y → y-x ≤ c ∧ x-y ≤ c

def Can (s : R → Prop) (c : R) := ∃ x, s x ∧ Fits s x c

def Ends (s : R → Prop) (l h : R) :=
  s l ∧ s h ∧ ∀ x, s x → l ≤ x ∧ x ≤ h

def Reversal (start first other last : Prop) := start ∧ ¬ first ∧ other ∧ last

variable {s t : R → Prop} {l h x c : R}

theorem band (e : Ends s l h) : Fits s x c ↔ h-c ≤ x ∧ x ≤ l+c := by
  constructor
  · intro f
    have := f l e.1
    have := f h e.2.1
    grind
  · intro g y hy
    have := e.2.2 y hy
    grind

theorem accept (e : Ends s l h) :
    Can s c ↔ ∃ z, s z ∧ h-c ≤ z ∧ z ≤ l+c := by
  unfold Can
  simp only [band e]

theorem doubled [DecidableLT R] (e : Ends s l h) :
    Fits s x c ↔ h-l + magnitude (2*x-l-h) ≤ 2*c := by
  rw [band e]
  unfold magnitude
  split <;> grind

omit [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem keep (narrow : ∀ y, t y → s y) (old : Fits s x c) (survives : t x) :
    Can t c :=
  ⟨x, survives, fun y hy => old y (narrow y hy)⟩

theorem lost (old : Can s c) (e : Ends t l h) :
    (Can s c ∧ ¬ Can t c) ↔ ∀ y, t y → y < h-c ∨ l+c < y := by
  rw [accept e]
  grind

theorem unchanged (e : Ends s l h) (f : Ends t l h) (sub : ∀ y, t y → s y) :
    Can t c ↔ ∃ y, t y ∧ s y ∧ Fits s y c := by
  unfold Can
  simp only [band e, band f]
  grind

theorem pair (a b c : R) (ab : a ≤ b) :
    Can (fun z => z=a ∨ z=b) c ↔ b-a ≤ c := by
  have e : Ends (fun z => z=a ∨ z=b) a b := by unfold Ends; grind
  rw [accept e]
  constructor
  · grind
  · intro h; exact ⟨a, .inl rfl, by grind⟩

theorem triple (a b d c : R) (order : a ≤ b ∧ b ≤ d) (near : b-a ≤ d-b) :
    Can (fun z => z=a ∨ z=b ∨ z=d) c ↔ d-b ≤ c := by
  have e : Ends (fun z => z=a ∨ z=b ∨ z=d) a d := by unfold Ends; grind
  rw [accept e]
  constructor
  · grind
  · intro h; exact ⟨b, .inr (.inl rfl), by grind⟩

theorem single (a c : R) : Can (fun z => z=a) c ↔ 0 ≤ c := by
  simpa only [or_self, show a-a=(0:R) by grind] using pair a a c (by grind)

def Shift (w : R) (s : R → Prop) (z : R) := s (z-w)
def EitherCut (w : R) (s : R → Prop) (z : R) := s z ∨ Shift w s z

theorem translate (w : R) : Can (Shift w s) c ↔ Can s c := by
  unfold Can Fits Shift
  constructor
  · rintro ⟨z,hz,f⟩
    refine ⟨z-w,hz,?_⟩
    intro y hy
    have := f (y+w) (by rwa [show y+w-w=y by grind])
    grind
  · rintro ⟨z,hz,f⟩
    refine ⟨z+w, by rwa [show z+w-w=z by grind], ?_⟩
    intro y hy
    have := f (y-w) hy
    grind

theorem twoEnds {r w : R} (e : Ends s 0 r) (pos : 0 ≤ w) :
    Ends (EitherCut w s) 0 (w+r) := by
  refine ⟨Or.inl e.1, Or.inr ?_, ?_⟩
  · unfold Shift; rw [show w+r-w=r by grind]; exact e.2.1
  · intro y hy
    rcases hy with a | b
    · have := e.2.2 y a; grind
    · have := e.2.2 _ b; grind

/-- The earliest missing piece covers a whole free tail precisely when
it is at least as long as the tail. Both extreme tails must be possible. -/
theorem enough {r w : R} (e : Ends s 0 r) (pos : 0 ≤ w) :
    Can (EitherCut w s) w ↔ r ≤ w := by
  rw [accept (twoEnds e pos)]
  constructor
  · grind
  · intro h; exact ⟨r,.inl e.2.1,by grind⟩

theorem firstCut {r w : R} (e : Ends s 0 r) (large : r ≤ w) :
    Can (EitherCut w s) c ↔ w ≤ c := by
  have pos : 0 ≤ w := by have := e.2.2 0 e.1; grind
  rw [accept (twoEnds e pos)]
  constructor
  · rintro ⟨z,a | b,hz⟩
    · have := e.2.2 z a; grind
    · have := e.2.2 _ b; grind
  · intro h; exact ⟨r,.inl e.2.1,by grind⟩

theorem block (n u w : R) (size : w=n*u) (pos : 0 < u) :
    (u ≤ w-u ↔ 2 ≤ n) ∧ n*(w-u)=(n-1)*w := by
  constructor
  · constructor
    · intro bound
      by_cases lt : n < 2
      · have := OrderedRing.mul_neg_of_pos_of_neg pos (show n-2 < 0 by grind)
        grind
      · grind
    · intro bound
      have := OrderedRing.mul_nonneg (show 0 ≤ u by grind) (show 0 ≤ n-2 by grind)
      grind
  · grind

end Dovetail.Commission
