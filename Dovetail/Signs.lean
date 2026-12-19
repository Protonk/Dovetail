import Std

/-!
At a finite horizon, charge one group at a time. A list records choices
newest first, with true for the preferred sign. Integer comparisons also
cover rational costs after clearing a common positive denominator.
-/
namespace Dovetail.Signs

structure Group where
  cost : Int
  limit : Nat

def fits (g : Group) (b : Bool) : Prop :=
  (if b then g.cost else -g.cost) ≤ (g.limit : Int)

def pick (g : Group) : Bool := decide (g.cost ≤ (g.limit : Int))

theorem within (g : Group) : fits g (pick g) := by
  unfold fits pick
  split <;> simp_all <;> omega

-- An estimate accurate to d suffices if d has been set aside.
theorem robust (estimate actual : Group) (d : Nat)
    (lo : estimate.cost - d ≤ actual.cost)
    (hi : actual.cost ≤ estimate.cost + d)
    (room : estimate.limit + d ≤ actual.limit) :
    fits actual (pick estimate) := by
  have h := within estimate
  unfold fits at h ⊢
  cases e : pick estimate <;> simp [e] at h ⊢ <;> omega

abbrev History := List Bool

-- The continuation argument also applies to real costs and limits.
structure Rule where
  allows : History → Bool → Prop
  possible : ∀ l, ∃ b, allows l b

def ofGroups (g : History → Group) : Rule :=
  ⟨fun l b => fits (g l) b, fun l => ⟨pick (g l), within _⟩⟩

def valid (r : Rule) : History → Prop
  | [] => True
  | b :: l => valid r l ∧ r.allows l b

-- More signs may always be appended in a fixed finite problem.
theorem extend (r : Rule) (l : History) (ok : valid r l) (k : Nat) :
    ∃ m : History, l <:+ m ∧ k ≤ m.length ∧ valid r m := by
  induction k with
  | zero => exact ⟨l, ⟨[], rfl⟩, Nat.zero_le _, ok⟩
  | succ k ih =>
    obtain ⟨m, sub, len, good⟩ := ih
    obtain ⟨b, next⟩ := r.possible m
    exact ⟨b :: m, sub.trans (List.suffix_cons _ _),
      Nat.succ_le_succ len, good, next⟩

def run (choose : History → Bool) : Nat → History
  | 0 => []
  | n+1 => choose (run choose n) :: run choose n

-- A rule for the infinite list can use estimates from different horizons.
-- Only eventual admissibility of each individual decision is required.
theorem compatible (book : Nat → Rule) (choose : History → Bool)
    (later : ∀ l, ∃ h, ∀ t ≥ h, (book t).allows l (choose l)) (n : Nat) :
    ∃ h, ∀ t ≥ h, valid (book t) (run choose n) := by
  induction n with
  | zero => exact ⟨0, fun _ _ => True.intro⟩
  | succ n ih =>
    obtain ⟨a, earlier⟩ := ih
    obtain ⟨b, last⟩ := later (run choose n)
    exact ⟨max a b, fun t ht => ⟨earlier t (by omega), last t (by omega)⟩⟩

-- Freeze the first n decisions seen by one test. Its conclusion G follows
-- if long enough valid finite continuations certify G at all late horizons.
theorem transfer (book : Nat → Rule) (choose : History → Bool)
    (later : ∀ l, ∃ h, ∀ t ≥ h, (book t).allows l (choose l))
    (n start : Nat) (length : Nat → Nat) {G : Prop}
    (certify : ∀ t ≥ start, ∀ m : History, run choose n <:+ m →
      length t ≤ m.length → valid (book t) m → G) : G := by
  obtain ⟨h, good⟩ := compatible book choose later n
  let t := max start h
  obtain ⟨m, sub, len, ok⟩ :=
    extend (book t) _ (good t (Nat.le_max_right _ _)) (length t)
  exact certify t (Nat.le_max_left _ _) m sub len ok

end Dovetail.Signs
