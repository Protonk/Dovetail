import Dovetail.JointImage

open Dovetail.JointImage

structure Ticket where
  a : Bool
  b : Bool

def first (t : Ticket) := t.a
def second (t : Ticket) := t.a ^^ t.b
def third (t : Ticket) := t.b

def start : Decoder first :=
  Decoder.full (fun a => ⟨a, false⟩) (fun _ => rfl)

def adjustPair (t : Ticket) (s : Bool) : Ticket :=
  ⟨t.a, t.a ^^ s⟩

def both : Decoder (joint first second) :=
  start.extend second (fun _ _ => True) adjustPair
    (fun _ => trivial)
    (by
      intro a s _ _
      cases a <;> cases s <;> exact ⟨rfl, rfl⟩)

theorem everyPair (a s : Bool) : Attains (joint first second) (a,s) :=
  (both.correct _).mpr ⟨trivial, trivial⟩

def permitted (p : Bool × Bool) (b : Bool) : Prop :=
  (p.1 ^^ p.2) = b

def allThree : Decoder (joint (joint first second) third) :=
  both.extend third permitted (fun t _ => t)
    (by
      intro t
      rcases t with ⟨a,b⟩
      cases a <;> cases b <;> rfl)
    (by
      rintro ⟨a,s⟩ b _ hb
      exact ⟨rfl, hb⟩)

theorem triple_iff (a s b : Bool) :
    Attains (joint (joint first second) third) ((a,s),b) ↔ (a ^^ s) = b := by
  rw [allThree.correct]
  change ((True ∧ True) ∧ (a ^^ s) = b) ↔ (a ^^ s) = b
  exact ⟨fun h => h.2, fun h => ⟨⟨trivial, trivial⟩, h⟩⟩

theorem impossible :
    ¬Attains (joint (joint first second) third) ((false,false),true) := by
  rw [triple_iff]
  decide
