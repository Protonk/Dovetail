import Std

/-! One representative for each observed class suffices. This account uses
an existence argument, independent of either executable search. -/
namespace Dovetail.Recovery

variable {H R T : Type}
variable (read : H → R) (target : H → T)
  (same : R → R → Prop) (eqT : T → T → Prop) (xs : List H)

def Agrees : Prop :=
  ∀ x ∈ xs, ∀ y ∈ xs, same (read x) (read y) → eqT (target x) (target y)

def Conflict (x y : H) : Prop :=
  x ∈ xs ∧ y ∈ xs ∧ same (read x) (read y) ∧ ¬ eqT (target x) (target y)

structure Valid (table : List (R × T)) : Prop where
  unique : table.Pairwise (fun p q => ¬ same p.1 q.1)
  represented : ∀ p ∈ table, ∃ x ∈ xs, same p.1 (read x)
  covers : ∀ x ∈ xs, ∃ p ∈ table, same (read x) p.1
  correct : ∀ x ∈ xs, ∀ p ∈ table, same (read x) p.1 → eqT (target x) p.2

private theorem representatives {A : Type} (rel : A → A → Prop) (law : Equivalence rel)
    (rows : List A) : ∃ ys : List A, ys ⊆ rows ∧
      ys.Pairwise (fun a b => ¬ rel a b) ∧ ∀ a ∈ rows, ∃ b ∈ ys, rel a b := by
  classical
  induction rows with
  | nil => exact ⟨[], by simp⟩
  | cons a rows ih =>
    obtain ⟨ys, sub, unique, cover⟩ := ih
    by_cases h : ∃ b ∈ ys, rel a b
    · refine ⟨ys, fun _ e => List.mem_cons_of_mem _ (sub e), unique, ?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · exact h
      · exact cover _ hx
    · refine ⟨a :: ys, List.cons_subset_cons _ sub, List.pairwise_cons.mpr ⟨?_, unique⟩, ?_⟩
      · exact fun y hy ay => h ⟨y, hy, ay⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · exact ⟨_, List.mem_cons_self, law.refl _⟩
      · obtain ⟨b, hb, rb⟩ := cover _ hx
        exact ⟨b, List.mem_cons_of_mem _ hb, rb⟩

theorem decoder_iff (keys : Equivalence same) (values : Equivalence eqT) :
    (∃ table, Valid read target same eqT xs table) ↔ Agrees read target same eqT xs := by
  constructor
  · rintro ⟨table, ok⟩ x hx y hy sameXY
    obtain ⟨p, hp, key⟩ := ok.covers y hy
    exact values.trans (ok.correct x hx p hp (keys.trans sameXY key))
      (values.symm (ok.correct y hy p hp key))
  intro agree
  let pair := fun x => (read x, target x)
  let rel := fun p q : R × T => same p.1 q.1
  have law : Equivalence rel :=
    ⟨fun _ => keys.refl _, fun h => keys.symm h, fun h k => keys.trans h k⟩
  obtain ⟨ys, sub, unique, cover⟩ := representatives rel law (xs.map pair)
  refine ⟨ys, unique, ?_, ?_, ?_⟩
  · intro p hp
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp (sub hp)
    exact ⟨x, hx, keys.refl _⟩
  · exact fun x hx => cover (pair x) (List.mem_map_of_mem hx)
  · intro x hx p hp h
    obtain ⟨y, hy, rfl⟩ := List.mem_map.mp (sub hp)
    exact agree x hx y hy h

theorem alternative (keys : Equivalence same) (values : Equivalence eqT) :
    (∃ table, Valid read target same eqT xs table) ∨
    (∃ x y, Conflict read target same eqT xs x y) := by
  classical
  rw [decoder_iff read target same eqT xs keys values]
  by_cases h : Agrees read target same eqT xs
  · exact Or.inl h
  right
  apply Classical.byContradiction
  intro no
  apply h
  intro x hx y hy eq
  exact Classical.byContradiction fun ne => no ⟨x, y, hx, hy, eq, ne⟩

theorem exclusive (keys : Equivalence same) (values : Equivalence eqT)
    {table : List (R × T)} (ok : Valid read target same eqT xs table)
    {x y : H} (bad : Conflict read target same eqT xs x y) : False := by
  obtain ⟨hx, hy, sameRecord, different⟩ := bad
  have agree := (decoder_iff read target same eqT xs keys values).mp ⟨table, ok⟩
  exact different (agree x hx y hy sameRecord)

end Dovetail.Recovery
