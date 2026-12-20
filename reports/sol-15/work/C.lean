import Dovetail.Continuation

namespace Warehouse
open Dovetail.Continuation

inductive Colour where
  | red | blue

def Box (Lot : Type) := Lot × Colour

def lot {Lot : Type} (b : Box Lot) : Lot := b.1

def red {Lot : Type} (b : Box Lot) : Prop := b.2 = Colour.red

def blue {Lot : Type} (b : Box Lot) : Prop := b.2 = Colour.blue

variable {Lot : Type}

theorem either_colour (l : Lot) :
    after lot red blue l ∧ ¬ before lot red blue l := by
  constructor
  · exact ⟨⟨(l, Colour.red), rfl, rfl⟩, ⟨(l, Colour.blue), rfl, rfl⟩⟩
  · rintro ⟨b, _, hred, hblue⟩
    have h : Colour.red = Colour.blue := hred.symm.trans hblue
    cases h

theorem lot_request (R : Lot → Prop) (l : Lot) :
    (before lot red (fun b => R (lot b)) l ↔
      after lot red (fun b => R (lot b)) l) ∧
    (after lot red (fun b => R (lot b)) l ↔ R l) := by
  constructor
  · apply before_iff_of_agreement
    intro x y hx hy h
    change R (lot y) at h
    change R (lot x)
    rw [hx, ← hy]
    exact h
  · constructor
    · rintro ⟨_, ⟨b, hb, h⟩⟩
      change R (lot b) at h
      rwa [hb] at h
    · intro h
      exact ⟨⟨(l, Colour.red), rfl, rfl⟩, ⟨(l, Colour.red), rfl, h⟩⟩

theorem same_lot_order (l : Lot) :
    before lot red (fun b => lot b = l) l ∧
    after lot red (fun b => lot b = l) l := by
  have h := lot_request (fun k => k = l) l
  have ha := h.2.mpr rfl
  exact ⟨h.1.mpr ha, ha⟩

end Warehouse
