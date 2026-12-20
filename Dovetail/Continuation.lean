import Std

/-! A request is a predicate on later entries. We retain the earlier entry
itself, even if the local record cannot distinguish it from another one. -/
namespace Dovetail.Continuation

variable {Early Late Record : Type} (p : Late → Early) (P Q : Late → Prop)

def image (e : Early) : Prop := ∃ z, p z = e ∧ P z

/-- Commit to e now and pick the lift after learning which request applies. -/
def after (e : Early) : Prop := image p P e ∧ image p Q e

/-- Choose the lift itself before disclosure. -/
def before (e : Early) : Prop := image p (fun z => P z ∧ Q z) e

variable {p P Q} {e : Early}

theorem before_implies_after : before p P Q e → after p P Q e
  | ⟨z, hz, a, b⟩ => ⟨⟨z, hz, a⟩, ⟨z, hz, b⟩⟩

/-- Only the lifts over this entry need to agree on the second request. -/
theorem before_iff_of_agreement
    (agree : ∀ x y, p x = e → p y = e → Q y → Q x) :
    before p P Q e ↔ after p P Q e := by
  refine ⟨before_implies_after, ?_⟩
  rintro ⟨⟨x, hx, a⟩, ⟨y, hy, b⟩⟩
  exact ⟨x, hx, a, agree x y hx hy b⟩

/-- A second request that can already be checked on the old entry costs
nothing. The first request may still distinguish different lifts. -/
theorem before_iff_of_reading (R : Early → Prop) :
    before p P (R ∘ p) e ↔ after p P (R ∘ p) e :=
  before_iff_of_agreement fun _ _ hx hy h => by simpa [hx, hy] using h

theorem before_iff_of_injective (inj : ∀ x y, p x = p y → x = y) :
    before p P Q e ↔ after p P Q e :=
  before_iff_of_agreement fun x y hx hy h => (inj y x (hy.trans hx.symm)) ▸ h

/-- An extra observation can refute a common lift even if it was not requested. -/
theorem no_common_of_separated (read : Early → Record) {a b : Early}
    (different : read a ≠ read b) :
    ¬ ∃ z, p z = a ∧ p z = b := by
  rintro ⟨_, ha, hb⟩
  exact different (congrArg read (ha.symm.trans hb))

theorem local_of_projection {early : Early → Record} {late : Late → Record}
    (compatible : ∀ z, late z = early (p z)) {z : Late} (h : p z = e) :
    late z = early e :=
  (compatible z).trans (congrArg early h)

end Dovetail.Continuation
