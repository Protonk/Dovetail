import Std

/-!
Signs are bits, with true for minus. The user supplies the local readings,
the decomposition into generators or the global product law.
-/
namespace Dovetail.LocalSigns

variable {I J X : Type}

def product (sign : I → Bool) : List I → Bool
  | [] => false
  | i :: rest => sign i ^^ product sign rest

theorem product_append (s : I → Bool) (a b : List I) :
    product s (a ++ b) = (product s a ^^ product s b) := by
  induction a with
  | nil => simp [product]
  | cons i rest ih => simp [product, ih]

/-- The observed and unobserved signs agree if their joint product is plus. -/
theorem transfer {seen : List I} {hidden : List J} {s : I → Bool} {t : J → Bool}
    (law : (product s seen ^^ product t hidden) = false) :
    product s seen = product t hidden := by
  simpa using law

/-- Even multiplicities make no contribution. -/
def weighted (sign : I → Bool) (order : I → Nat) (i : I) : Bool :=
  sign i && decide (order i % 2 = 1)

/-- Compress a list of repeated factors without expanding large orders. -/
theorem product_weighted (sign : I → Bool) (order : I → Nat) (sites : List I) :
    product (weighted sign order) sites =
    product sign (sites.flatMap fun i => List.replicate (order i) i) := by
  have repeatSign (i : I) (n : Nat) :
      product sign (List.replicate n i) = (sign i && decide (n % 2 = 1)) := by
    induction n with
    | zero => simp [product]
    | succ n ih =>
      rw [List.replicate_succ, product, ih]
      cases h : sign i <;> apply Bool.eq_iff_iff.mpr <;> simp <;> omega
  induction sites with
  | nil => rfl
  | cons i rest ih => simp [product, product_append, repeatSign, ih, weighted]

/-- Extract an actual contributor, retaining the name of its site. -/
theorem locate {sites : List I} {sign : I → Bool} {order : I → Nat}
    (negative : product (weighted sign order) sites = true) :
    ∃ i, sites.find? (weighted sign order) = some i ∧
      i ∈ sites ∧ sign i = true ∧ order i % 2 = 1 := by
  induction sites with
  | nil => contradiction
  | cons i rest ih =>
    cases h : weighted sign order i with
    | true =>
      exact ⟨i, by simp [h], by simp, by simpa [weighted] using h⟩
    | false =>
      obtain ⟨j, found, mem, good⟩ := ih (by simpa [product, h] using negative)
      exact ⟨j, by simp [h, found], List.mem_cons_of_mem _ mem, good⟩

/-- Products of additive sign readings remain additive. -/
theorem product_add [Add X] (sites : List I) (s : I → X → Bool)
    (add : ∀ i ∈ sites, ∀ x y, s i (x + y) = (s i x ^^ s i y))
    (u v : X) :
    product (fun i => s i (u + v)) sites =
      (product (fun i => s i u) sites ^^ product (fun i => s i v) sites) := by
  induction sites with
  | nil => rfl
  | cons i rest ih =>
    simp [product, add i List.mem_cons_self, ih (fun j hj => add j (by simp [hj])),
      Bool.xor_left_comm]

/-- Generation modulo doubles suffices. The generators need not generate
the underlying group, nor do they have to be independent. -/
theorem onGenerators [Add X] (sites : List I) (s : I → X → Bool)
    (add : ∀ i ∈ sites, ∀ x y, s i (x + y) = (s i x ^^ s i y))
    (gens : List X)
    (span : ∀ x, ∃ (l : List X) (z : X), (∀ y ∈ l, y ∈ gens) ∧
      l.foldr (· + ·) (z + z) = x)
    (check : ∀ y ∈ gens, product (fun i => s i y) sites = false)
    (x : X) : product (fun i => s i x) sites = false := by
  obtain ⟨l, z, mem, rfl⟩ := span x
  induction l with
  | nil => simp [product_add sites s add]
  | cons y rest ih =>
    rw [List.foldr_cons, product_add sites s add, check y (mem y List.mem_cons_self),
      ih (fun w hw => mem w (List.mem_cons_of_mem _ hw))]
    rfl

end Dovetail.LocalSigns
