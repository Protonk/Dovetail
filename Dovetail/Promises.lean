import Std

/-! Keep one congruence after every successful addition to a list.
Each request fixes the low bits of the same integer. An impossible
request, or an inconsistent list, is represented by none. -/
namespace Dovetail.Promises

structure Rule where
  bits : Nat
  value : Nat
deriving Repr, DecidableEq

abbrev Record := Option Rule

def Fits (r : Record) (z : Nat) : Prop :=
  match r with
  | none => False
  | some a => z % 2^a.bits = a.value % 2^a.bits

def check (a b : Rule) : Record :=
  if b.value % 2^a.bits = a.value % 2^a.bits then some b else none

def merge (l r : Record) : Record :=
  match l, r with
  | some a, some b => if a.bits ≤ b.bits then check a b else check b a
  | _, _ => none

theorem check_iff (a b : Rule) (le : a.bits ≤ b.bits) (z : Nat) :
    Fits (check a b) z ↔ Fits (some a) z ∧ Fits (some b) z := by
  have h : Fits (some b) z → z % 2^a.bits = b.value % 2^a.bits := by
    intro hz
    have eq := congrArg (fun x => x % 2^a.bits) (show z % 2^b.bits = b.value % 2^b.bits from hz)
    simpa only [Nat.mod_mod_of_dvd _ (Nat.pow_dvd_pow 2 le)] using eq
  unfold check
  split
  next ok => exact ⟨fun hb => ⟨(h hb).trans ok,hb⟩, And.right⟩
  next bad =>
    exact ⟨False.elim, fun ⟨ha,hb⟩ => bad ((h hb).symm.trans ha)⟩

theorem merge_iff (l r : Record) (z : Nat) :
    Fits (merge l r) z ↔ Fits l z ∧ Fits r z := by
  cases l with
  | none => simp [merge, Fits]
  | some a =>
    cases r with
    | none => simp [merge, Fits]
    | some b =>
      simp only [merge]
      split
      next le => exact check_iff a b le z
      next gt => exact (check_iff b a (Nat.le_of_not_ge gt) z).trans and_comm

def keep (xs : List Record) : Record :=
  xs.foldr merge (some ⟨0,0⟩)

theorem keep_iff (xs : List Record) (z : Nat) :
    Fits (keep xs) z ↔ ∀ r ∈ xs, Fits r z := by
  induction xs with
  | nil => simp [keep, Fits, Nat.mod_one]
  | cons r rs ih =>
    change Fits (merge r (keep rs)) z ↔ _
    rw [merge_iff, ih]
    simp

/-- Return a witness from the record, including after adding further requests. -/
theorem realize (xs : List Record) (a : Rule) (h : keep xs = some a) :
    ∀ r ∈ xs, Fits r a.value :=
  (keep_iff xs _).mp (by rw [h]; exact Eq.refl _)

/-- An observer may have a longer list than the one promised. If the longer
list succeeds, keep just the promised number of low bits of its solution. -/
theorem recover {old seen : List Record} {a b : Rule}
    (includes : ∀ r ∈ old, r ∈ seen)
    (before : keep old = some a) (after : keep seen = some b) (z : Nat) :
    Fits (some ⟨a.bits,b.value⟩) z ↔ ∀ r ∈ old, Fits r z := by
  have h := (keep_iff old b.value).mpr
    (fun r hr => realize seen b after r (includes r hr))
  rw [before] at h
  rw [← keep_iff, before]
  change b.value % 2^a.bits = a.value % 2^a.bits at h
  simp only [Fits,h]

/-- The entry must be made before the new question is chosen.
If the later tests distinguish any two old cases, so does the entry. -/
theorem separate {X Y R : Type} (write : X → R) (ask : R → Y → Bool)
    (works : X → Y → Bool) (correct : ∀ x y, ask (write x) y = works x y)
    (apart : ∀ x x', x ≠ x' → ∃ y, works x y ≠ works x' y) :
    ∀ x x', write x = write x' → x = x' := by
  intro x x' same
  apply Classical.byContradiction
  intro different
  obtain ⟨y,bad⟩ := apart x x' different
  apply bad
  rw [← correct, ← correct, same]

end Dovetail.Promises
