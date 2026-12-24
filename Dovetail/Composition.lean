import Dovetail.Recovery

/-! Observations are compared by the relations they induce on a list.
The comparison need not be decidable until we look up a key. -/
namespace Dovetail.Composition

structure Instrument (H R : Type) where
  read : H → R
  same : R → R → Prop

variable {H A B C : Type} {xs ys : List H}
  {a : Instrument H A} {b : Instrument H B} {c : Instrument H C}

def Block (a : Instrument H A) (x y : H) : Prop := a.same (a.read x) (a.read y)

def Refines (xs : List H) (a : Instrument H A) (b : Instrument H B) : Prop :=
  Recovery.Agrees a.read b.read a.same b.same xs

def Equivalent (xs : List H) (a : Instrument H A) (b : Instrument H B) : Prop :=
  Refines xs a b ∧ Refines xs b a

theorem refl (xs : List H) (a : Instrument H A) : Refines xs a a :=
  fun _ _ _ _ h => h

theorem trans (ab : Refines xs a b) (bc : Refines xs b c) : Refines xs a c :=
  fun x hx y hy h => bc x hx y hy (ab x hx y hy h)

theorem equiv_refl (xs : List H) (a : Instrument H A) : Equivalent xs a a :=
  ⟨refl xs a, refl xs a⟩

theorem equiv_symm (ab : Equivalent xs a b) : Equivalent xs b a := ab.symm

theorem equiv_trans (ab : Equivalent xs a b) (bc : Equivalent xs b c) :
    Equivalent xs a c := ⟨trans ab.1 bc.1, trans bc.2 ab.2⟩

theorem same_partition : Equivalent xs a b ↔
    ∀ x ∈ xs, ∀ y ∈ xs, (Block a x y ↔ Block b x y) :=
  ⟨fun ab x hx y hy => ⟨ab.1 x hx y hy, ab.2 x hx y hy⟩,
   fun h => ⟨fun x hx y hy => (h x hx y hy).mp, fun x hx y hy => (h x hx y hy).mpr⟩⟩

theorem restrict (sub : ys ⊆ xs) (ab : Refines xs a b) : Refines ys a b :=
  fun x hx y hy => ab x (sub hx) y (sub hy)

theorem enlarge_conflict (sub : ys ⊆ xs) {x y : H}
    (bad : Recovery.Conflict a.read b.read a.same b.same ys x y) :
    Recovery.Conflict a.read b.read a.same b.same xs x y :=
  ⟨sub bad.1, sub bad.2.1, bad.2.2⟩

def pair (a : Instrument H A) (b : Instrument H B) : Instrument H (A × B) where
  read x := (a.read x, b.read x)
  same p q := a.same p.1 q.1 ∧ b.same p.2 q.2

theorem pair_lawful (ra : Equivalence a.same) (rb : Equivalence b.same) :
    Equivalence (pair a b).same :=
  ⟨fun p => ⟨ra.refl p.1, rb.refl p.2⟩, fun h => ⟨ra.symm h.1, rb.symm h.2⟩,
   fun h k => ⟨ra.trans h.1 k.1, rb.trans h.2 k.2⟩⟩

theorem left : Refines xs (pair a b) a := fun _ _ _ _ h => h.1
theorem right : Refines xs (pair a b) b := fun _ _ _ _ h => h.2

theorem refine_pair (ca : Refines xs c a) (cb : Refines xs c b) :
    Refines xs c (pair a b) :=
  fun x hx y hy h => ⟨ca x hx y hy h, cb x hx y hy h⟩

theorem assoc : Equivalent xs (pair (pair a b) c) (pair a (pair b c)) :=
  same_partition.mpr fun _ _ _ _ => and_assoc

theorem comm : Equivalent xs (pair a b) (pair b a) :=
  same_partition.mpr fun _ _ _ _ => and_comm

theorem idem : Equivalent xs (pair a a) a :=
  same_partition.mpr fun _ _ _ _ => ⟨And.left, fun h => ⟨h, h⟩⟩

def forget (a : Instrument H A) (f : A → B) (r : B → B → Prop) :
    Instrument H B := ⟨f ∘ a.read, r⟩

theorem forget_refines {f : A → B} {r : B → B → Prop}
    (respects : ∀ x y, a.same x y → r (f x) (f y)) :
    Refines xs a (forget a f r) :=
  fun x _ y _ => respects (a.read x) (a.read y)

abbrev Table (xs : List H) (a : Instrument H A) (b : Instrument H B) :=
  Recovery.Valid a.read b.read a.same b.same xs

theorem table_iff (ra : Equivalence a.same) (rb : Equivalence b.same) :
    (∃ rows, Table xs a b rows) ↔ Refines xs a b :=
  Recovery.decoder_iff _ _ _ _ _ ra rb

/-- Relabel each row using an existing partial function, failing on any
missing middle reading. No enumeration of histories occurs here. -/
def relabel (rows : List (A × B)) (d : A × B → Option C) : Option (List (A × C)) :=
  rows.mapM fun p => (d p).map fun z => (p.1, z)

def join (rows : List (A × B)) (d : B → Option C) := relabel rows (fun p => d p.2)

private theorem relabel_spec {rows : List (A × B)} {d : A × B → Option C}
    (total : ∀ p ∈ rows, ∃ z, d p = some z) :
    ∃ out, relabel rows d = some out ∧ out.map Prod.fst = rows.map Prod.fst ∧
      ∀ q ∈ out, ∃ p ∈ rows, p.1 = q.1 ∧ d p = some q.2 := by
  induction rows with
  | nil => exact ⟨[], rfl, rfl, by simp⟩
  | cons p ps ih =>
    obtain ⟨z, dz⟩ := total p List.mem_cons_self
    obtain ⟨qs, found, keys, origin⟩ := ih (fun u hu => total u (List.mem_cons_of_mem _ hu))
    refine ⟨(p.1, z) :: qs, ?_, by simp [keys], ?_⟩
    · unfold relabel at *
      simp [List.mapM_cons, dz, found]
    intro q hq
    rcases List.mem_cons.mp hq with rfl | hq
    · exact ⟨p, List.mem_cons_self, rfl, dz⟩
    obtain ⟨u, hu, hit⟩ := origin q hq
    exact ⟨u, List.mem_cons_of_mem _ hu, hit⟩

def lookup (same : B → B → Prop) [DecidableRel same] (rows : List (B × C))
    (y : B) : Option C :=
  (rows.find? fun p => decide (same p.1 y)).map Prod.snd

theorem lookup_correct [DecidableRel b.same] (rb : Equivalence b.same)
    {rows : List (B × C)} (valid : Table xs b c rows) {x : H} (hx : x ∈ xs)
    {r : B} (hr : b.same (b.read x) r) :
    ∃ z, lookup b.same rows r = some z ∧ c.same (c.read x) z := by
  unfold lookup
  cases f : rows.find? (fun p => decide (b.same p.1 r)) with
  | none =>
    obtain ⟨p, hp, key⟩ := valid.covers x hx
    exact False.elim (List.find?_eq_none.mp f p hp (decide_eq_true (rb.trans (rb.symm key) hr)))
  | some p =>
    have found := List.find?_some f
    have hit : b.same p.1 r := of_decide_eq_true found
    exact ⟨p.2, rfl, valid.correct x hx p (List.mem_of_find?_eq_some f)
      (rb.trans hr (rb.symm hit))⟩

theorem relabel_valid (ra : Equivalence a.same) {first : List (A × B)}
    (ab : Table xs a b first) (d : A × B → Option C)
    (answers : ∀ x ∈ xs, ∀ p ∈ first, a.same (a.read x) p.1 →
      ∃ z, d p = some z ∧ c.same (c.read x) z) :
    ∃ out, relabel first d = some out ∧ out.map Prod.fst = first.map Prod.fst ∧
      Table xs a c out := by
  have total : ∀ p ∈ first, ∃ z, d p = some z := by
    intro p hp
    obtain ⟨x, hx, key⟩ := ab.represented p hp
    obtain ⟨z, dz, _⟩ := answers x hx p hp (ra.symm key)
    exact ⟨z, dz⟩
  obtain ⟨out, built, keys, origin⟩ := relabel_spec total
  refine ⟨out, built, keys, ?_, ?_, ?_, ?_⟩
  · have unique : (out.map Prod.fst).Pairwise (fun u v => ¬ a.same u v) := by
      rw [keys, List.pairwise_map]
      exact ab.unique
    exact List.pairwise_map.mp unique
  · intro q hq
    obtain ⟨p, hp, hit, _⟩ := origin q hq
    rw [← hit]
    exact ab.represented p hp
  · intro x hx
    obtain ⟨p, hp, hit⟩ := ab.covers x hx
    have mem : p.1 ∈ out.map Prod.fst := keys.symm ▸ List.mem_map_of_mem hp
    obtain ⟨q, hq, eq⟩ := List.mem_map.mp mem
    exact ⟨q, hq, eq.symm ▸ hit⟩
  · intro x hx q hq hit
    obtain ⟨p, hp, key, val⟩ := origin q hq
    obtain ⟨z, dz, good⟩ := answers x hx p hp (key.symm ▸ hit)
    rw [val] at dz
    exact (Option.some.inj dz).symm ▸ good

theorem compose [DecidableRel b.same] (ra : Equivalence a.same) (rb : Equivalence b.same)
    {first : List (A × B)} {second : List (B × C)}
    (ab : Table xs a b first) (bc : Table xs b c second) :
    ∃ out, join first (lookup b.same second) = some out ∧ Table xs a c out := by
  obtain ⟨out, built, _, valid⟩ := relabel_valid (c := c) ra ab
    (fun p => lookup b.same second p.2)
    (fun x hx p hp hit => lookup_correct rb bc hx (ab.correct x hx p hp hit))
  exact ⟨out, built, valid⟩

/-- Filter the old rows in their original order, retaining their representatives. -/
def prune (ys : List H) (a : Instrument H A) [DecidableRel a.same]
    (rows : List (A × B)) :=
  rows.filter fun p => ys.any fun x => decide (a.same p.1 (a.read x))

theorem prune_valid [DecidableRel a.same] (ra : Equivalence a.same)
    (sub : ys ⊆ xs) {rows : List (A × B)} (valid : Table xs a b rows) :
    Table ys a b (prune ys a rows) := by
  refine ⟨valid.unique.sublist (List.filter_sublist), ?_, ?_, ?_⟩
  · intro p hp
    obtain ⟨x, hx, hit⟩ := List.any_eq_true.mp (List.mem_filter.mp hp).2
    exact ⟨x, hx, of_decide_eq_true hit⟩
  · intro x hx
    obtain ⟨p, hp, hit⟩ := valid.covers x (sub hx)
    exact ⟨p, List.mem_filter.mpr ⟨hp, List.any_eq_true.mpr
      ⟨x, hx, decide_eq_true (ra.symm hit)⟩⟩, hit⟩
  · intro x hx p hp
    exact valid.correct x (sub hx) p (List.mem_filter.mp hp).1

/-- Keep the first table's keys and answers. Query the second at those keys. -/
theorem pair_tables [DecidableRel a.same] (ra : Equivalence a.same)
    {first : List (A × B)} {second : List (A × C)}
    (ab : Table xs a b first) (ac : Table xs a c second) :
    ∃ out, relabel first (fun p => (lookup a.same second p.1).map fun z =>
      (p.2, z)) = some out ∧ out.map Prod.fst = first.map Prod.fst ∧
      Table xs a (pair b c) out := by
  let d := fun p : A × B => (lookup a.same second p.1).map fun z => (p.2, z)
  apply relabel_valid (c := pair b c) ra ab d
  intro x hx p hp hit
  obtain ⟨z, dz, good⟩ := lookup_correct ra ac hx hit
  exact ⟨(p.2, z), by simp [d, dz], ab.correct x hx p hp hit, good⟩

theorem transport_conflict {x y : H} {D : Type} {u : Instrument H D} {v : Instrument H C}
    (source : Refines xs a u) (target : Refines xs v b)
    (bad : Recovery.Conflict a.read b.read a.same b.same xs x y) :
    Recovery.Conflict u.read v.read u.same v.same xs x y := by
  obtain ⟨hx, hy, hit, miss⟩ := bad
  exact ⟨hx, hy, source x hx y hy hit, fun h => miss (target x hx y hy h)⟩

end Dovetail.Composition
