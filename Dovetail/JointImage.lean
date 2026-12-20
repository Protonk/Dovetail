import Std

/-!
A witness reports a whole record. Pairing two readings keeps their witness
in common. A decoder goes in the opposite direction and may be iterated.
-/
namespace Dovetail.JointImage

variable {X A B : Type}

def Attains (report : X → A) (a : A) : Prop := ∃ x, report x = a

def joint (left : X → A) (right : X → B) (x : X) := (left x, right x)

theorem Attains.project {report : X → A} {a : A} (h : Attains report a)
    (view : A → B) : Attains (view ∘ report) (view a) := by
  obtain ⟨x, rfl⟩ := h
  exact ⟨x, rfl⟩

/-- When can the observer answer the full question from a coarser image?
Every alternative in the fibre of an actual record must itself be attainable. -/
theorem exact_iff (report : X → A) (view : A → B) :
    (∀ a, Attains report a ↔ Attains (view ∘ report) (view a)) ↔
    (∀ x a, view (report x) = view a → Attains report a) := by
  constructor
  · exact fun h x a e => (h a).mpr ⟨x, e⟩
  · intro lift a
    refine ⟨fun h => h.project view, ?_⟩
    rintro ⟨x, e⟩
    exact lift x a e

/-- A total recipe with a precise domain of success. On a rejected request,
there is no promise about the output of the recipe. -/
structure Decoder (report : X → A) where
  accepts : A → Prop
  build : A → X
  necessary : ∀ x, accepts (report x)
  realizes : ∀ a, accepts a → report (build a) = a

namespace Decoder

variable {report : X → A}

theorem correct (d : Decoder report) (a : A) : Attains report a ↔ d.accepts a := by
  constructor
  · rintro ⟨x, rfl⟩
    exact d.necessary x
  · exact fun h => ⟨d.build a, d.realizes a h⟩

/-- Start from a reading on which every reply occurs. -/
def full (build : A → X) (realizes : ∀ a, report (build a) = a) : Decoder report :=
  ⟨fun _ => True, build, fun _ => trivial, fun a _ => realizes a⟩

/-- Extend by a new reply. The correction need only work on the witnesses
we actually built. Necessity, in contrast, has to cover every witness. -/
def extend (d : Decoder report) (next : X → B)
    (allowed : A → B → Prop) (adjust : X → B → X)
    (law : ∀ x, allowed (report x) (next x))
    (fixes : ∀ a b, d.accepts a → allowed a b →
      report (adjust (d.build a) b) = report (d.build a) ∧
      next (adjust (d.build a) b) = b) :
    Decoder (joint report next) where
  accepts r := d.accepts r.1 ∧ allowed r.1 r.2
  build r := adjust (d.build r.1) r.2
  necessary x := ⟨d.necessary x, law x⟩
  realizes := by
    rintro ⟨a, b⟩ ⟨ha, hb⟩
    obtain ⟨old, new⟩ := fixes a b ha hb
    exact Prod.ext (old.trans (d.realizes a ha)) new

end Decoder
end Dovetail.JointImage
