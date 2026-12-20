import Std

/-! Can two reviewers discard their choice of references?
A private move m and a case x produce the public card read m x.
The possible cases are the same for every allowed move. -/
namespace Dovetail.JointMoves

variable {M X V U Z : Type}

def Constant (allowed : M → Prop) (bit : M → Bool) : Prop :=
  ∀ m n, allowed m → allowed n → bit m = bit n

def Determines (allowed : M → Prop) (read : M → X → V) (answer : X → Bool) : Prop :=
  ∀ m n x y, allowed m → allowed n → read m x = read n y → answer x = answer y

/-- One common attainable card already proves necessity. -/
theorem criterion (allowed : M → Prop) (read : M → X → V) (answer : X → Bool)
    (total : V → Bool) (change : M → Bool)
    (law : ∀ m x, answer x = (total (read m x) ^^ change m))
    (common : ∃ v, ∀ m, allowed m → ∃ x, read m x = v) :
    Determines allowed read answer ↔ Constant allowed change := by
  constructor
  · intro ok m n hm hn
    obtain ⟨v, all⟩ := common
    obtain ⟨x, hx⟩ := all m hm
    obtain ⟨y, hy⟩ := all n hn
    have eq := ok m n x y hm hn (hx.trans hy.symm)
    rw [law m x, law n y, hx, hy] at eq
    cases total v <;> simp_all
  · intro same m n x y hm hn card
    rw [law m x, law n y, card, same m n hm hn]

/-- When every move realizes every card, incompatible changes defeat
the reader at *each* card, even one chosen by the reader. -/
theorem opposite (read : M → X → V) (answer : X → Bool)
    (total : V → Bool) (change : M → Bool)
    (law : ∀ m x, answer x = (total (read m x) ^^ change m))
    (full : ∀ m v, ∃ x, read m x = v)
    (m n : M) (diff : change m ≠ change n) (v : V) :
    ∃ x y, read m x = v ∧ read n y = v ∧ answer x ≠ answer y := by
  obtain ⟨x, hx⟩ := full m v
  obtain ⟨y, hy⟩ := full n v
  refine ⟨x, y, hx, hy, ?_⟩
  rw [law m x, law n y, hx, hy]
  cases total v <;> simp_all

/-- If either reviewer may choose freely from a separate list, each
list must keep its own bit constant. Both lists must be inhabited. -/
theorem rectangle {left : U → Prop} {right : Z → Prop}
    (l : U → Bool) (r : Z → Bool) (hl : ∃ u, left u) (hr : ∃ v, right v) :
    Constant (fun p : U × Z => left p.1 ∧ right p.2)
      (fun p => l p.1 ^^ r p.2) ↔ Constant left l ∧ Constant right r := by
  obtain ⟨u, hu⟩ := hl
  obtain ⟨v, hv⟩ := hr
  constructor
  · intro same
    constructor
    · intro a b ha hb
      have eq : (l a ^^ r v) = (l b ^^ r v) := same (a,v) (b,v) ⟨ha,hv⟩ ⟨hb,hv⟩
      cases r v <;> simp_all
    · intro a b ha hb
      have eq : (l u ^^ r a) = (l u ^^ r b) := same (u,a) (u,b) ⟨hu,ha⟩ ⟨hu,hb⟩
      cases l u <;> simp_all
  · rintro ⟨a,b⟩ ⟨i,j⟩ ⟨k,l'⟩ ⟨hi,hj⟩ ⟨hk,hl'⟩
    change (l i ^^ r j) = (l k ^^ r l')
    rw [a i k hi hk, b j l' hj hl']

/-- A responder relying only on a message must be able to distinguish
any two first moves that affect the first comparison differently. -/
theorem must_tell (l : U → Bool) (r : Z → Bool) (send : U → M) (reply : M → Z)
    (ok : ∀ u, r (reply (send u)) = l u) {a b : U} (diff : l a ≠ l b) :
    send a ≠ send b := by
  intro same
  apply diff
  rw [← ok a, ← ok b, same]

end Dovetail.JointMoves
