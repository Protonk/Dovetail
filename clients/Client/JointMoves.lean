import Dovetail.JointMoves
import Client.Exchange

namespace Client.JointMoves
open Dovetail.JointMoves

-- Four coordinates in the order P₁,...,P₄. For a card the order is
-- 47, 233, 263, 1321. True means different, and T on the return.
abbrev W := Bool × Bool × Bool × Bool
abbrev Moves := W × W
abbrev Case := W × Bool

def left (u : W) := u.1
def right (v : W) := v.1 ^^ v.2.2.1
def change (m : Moves) := left m.1 ^^ right m.2
def total (v : W) := v.1 ^^ v.2.1 ^^ v.2.2.1 ^^ v.2.2.2

def card (m : Moves) (x : Case) : W :=
  let (a,b,c,d) := x.1
  (a ^^ left m.1, a ^^ c ^^ right m.2, a ^^ b ^^ c ^^ d, a ^^ b ^^ d ^^ x.2)

-- Check both walk marks against the preceding example.
def bits (k : Fin 16) : W :=
  (k.val.testBit 0, k.val.testBit 1, k.val.testBit 2, k.val.testBit 3)

theorem walk : ∀ k e,
    let v := card (bits 0, bits 0) (bits k, e)
    v.2.2 = ((Exchange.marks k).2.2.2,
      (Exchange.marks (if e then Exchange.flip k else k)).2.2.1) := by decide

theorem law (m : Moves) (x : Case) :
    x.2 = (total (card m x) ^^ change m) := by
  rcases x with ⟨⟨a,b,c,d⟩, e⟩
  simp only [total, card, change]
  generalize left m.1 = l
  generalize right m.2 = r
  revert a b c d e l r
  decide

/-- Keep the fourth coordinate free even after fixing the whole card. -/
def account (m : Moves) (v : W) (d : Bool) : Case :=
  let a := v.1 ^^ left m.1
  let c := v.1 ^^ v.2.1 ^^ change m
  ((a, v.2.2.1 ^^ a ^^ c ^^ d, c, d), total v ^^ change m)

theorem realize (m : Moves) (v : W) (d : Bool) : card m (account m v d) = v := by
  rcases v with ⟨a,b,s,t⟩
  simp only [account, change, card, total]
  generalize left m.1 = l
  generalize right m.2 = r
  revert a b s t d l r
  decide

theorem restore (m : Moves) (x : Case) :
    account m (card m x) x.1.2.2.2 = x := by
  rcases x with ⟨⟨a,b,c,d⟩, e⟩
  simp only [account, change, card, total]
  generalize left m.1 = l
  generalize right m.2 = r
  revert a b c d e l r
  decide

theorem permitted (allowed : Moves → Prop) :
    Determines allowed card Prod.snd ↔ Constant allowed change :=
  criterion allowed card Prod.snd total change law
    ⟨bits 0, fun m _ => ⟨_, realize m (bits 0) false⟩⟩

theorem rivals (m n : Moves) (diff : change m ≠ change n) (v : W) :
    ∃ x y, card m x = v ∧ card n y = v ∧ x.2 ≠ y.2 :=
  opposite card Prod.snd total change law
    (fun p t => ⟨_, realize p t false⟩) m n diff v

-- Change the order. The second reviewer receives the first comparison
-- before deciding whether to add P₁. Erase that first comparison.
def follow (x : Case) : Moves :=
  (bits 0, if left x.1 then bits 1 else bits 0)

theorem handoff (x : Case) :
    let v := card (follow x) x
    v.2.1 = x.1.2.2.1 ∧ x.2 = (v.2.1 ^^ v.2.2.1 ^^ v.2.2.2) := by
  rcases x with ⟨⟨a,b,c,d⟩, e⟩
  revert a b c d e
  decide

-- The rational directions are P₁ and P₄. On a square P₂ is free.
def joined (u : W) : Prop := ∃ a b d, u = (a,b,false,d)

def pairing (u v : W) := (u.2.1 && v.2.2.1) ^^ (u.2.2.1 && v.2.1)

theorem common (u : W) :
    change (u,u) = pairing (bits 2) u ∧ (change (u,u) = false ↔ joined u) := by
  obtain ⟨a,b,c,d⟩ := u
  rw [show bits 2 = (false,true,false,false) from rfl]
  cases a <;> cases c <;> simp [joined, change, left, right, pairing]

-- With 47 fixed, only P₄ may be added between squares.
def vertical (u : W) : Prop := ∃ b d, u = (false,b,false,d)

theorem keep47 (u : W) :
    vertical u ↔ left u = false ∧ pairing (bits 2) u = false := by
  obtain ⟨a,b,c,d⟩ := u
  rw [show bits 2 = (false,true,false,false) from rfl]
  cases a <;> cases c <;> simp [vertical, left, pairing]

theorem invisible : ¬ vertical (bits 1) ∧ ∀ z, pairing z (bits 1) = false := by
  rw [show bits 1 = (true,false,false,false) from rfl]
  simp [vertical, pairing]

-- The two shifts can even lie on different sides of the drawing.
theorem together :
    change (bits 1, bits 4) = false ∧
    change (bits 1, bits 0) = true ∧ change (bits 0, bits 4) = true := by decide

-- Replace the plane by a space with basis e₁, f₁, e₂, f₂.
def form (u v : W) :=
  (u.1 && v.2.1) ^^ (u.2.1 && v.1) ^^
  (u.2.2.1 && v.2.2.2) ^^ (u.2.2.2 && v.2.2.1)

def sameSquare (u v : W) := u.2 = v.2

theorem missed :
    form (bits 1) (bits 0) = form (bits 1) (bits 4) ∧
    ¬ sameSquare (bits 0) (bits 4) := by unfold sameSquare; decide

theorem repair (u v : W) :
    (form (bits 1) u, form (bits 4) u, form (bits 8) u) =
    (form (bits 1) v, form (bits 4) v, form (bits 8) v) ↔ sameSquare u v := by
  rcases u with ⟨a,b,c,d⟩
  rcases v with ⟨e,f,g,h⟩
  rw [show bits 1 = (true,false,false,false) from rfl,
      show bits 4 = (false,false,true,false) from rfl,
      show bits 8 = (false,false,false,true) from rfl]
  simp [form, sameSquare, and_comm]

end Client.JointMoves
