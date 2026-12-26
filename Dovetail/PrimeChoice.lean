import Std

/-! Two matchings in number order, one price in angular order. The hypotheses
    here concern indices and bits. Realizing the matchings by reductions and
    relating sign changes to degrees are separate steps. -/
namespace Dovetail.PrimeChoice

abbrev Labelling := Nat → Bool

/-- [n] counts edges of one matching on [2*n] numbered marks. -/
def P (n : Nat) (c : Labelling) : Prop :=
  ∀ j < n, c (2*j) ≠ c (2*j+1)

def Q (n : Nat) (c : Labelling) : Prop :=
  ∀ j < n, c (2*j+1) ≠ c ((2*j+2) % (2*n))

def alternating (start : Bool) (i : Nat) : Bool :=
  if i % 2 = 0 then start else !start

variable {n k : Nat} {c : Labelling}

private theorem step (p : P n c) (q : Q n c) {i : Nat} (hi : i+1 < 2*n) :
    c i ≠ c (i+1) := by
  by_cases even : i % 2 = 0
  · have edge := p (i/2) (by omega)
    rwa [show 2*(i/2) = i by omega] at edge
  · have edge := q (i/2) (by omega)
    rwa [Nat.mod_eq_of_lt (by omega : 2*(i/2)+2 < 2*n),
      show 2*(i/2)+1 = i by omega, show 2*(i/2)+2 = i+1 by omega] at edge

theorem forced (p : P n c) (q : Q n c) :
    ∀ i < 2*n, c i = alternating (c 0) i := by
  intro i
  induction i with
  | zero => intro; rfl
  | succ i ih =>
    intro hi
    have diff := step p q hi
    rw [ih (by omega)] at diff
    unfold alternating at *
    split <;> split at diff <;> first | omega | cases h : c 0 <;> simp_all

theorem allowed (start : Bool) :
    P n (alternating start) ∧ Q n (alternating start) := by
  constructor
  · intro j hj
    simp [alternating]
  · intro j hj
    have ev : ((2*j+2) % (2*n)) % 2 = 0 := by
      by_cases last : 2*j+2 = 2*n
      · rw [last, Nat.mod_self]
      · rw [Nat.mod_eq_of_lt (by omega : 2*j+2 < 2*n)]
        omega
    simp [alternating, ev]

abbrev First (k : Nat) := P (3*k)
abbrev Second (k : Nat) := Q (3*k)

/-- Within one quadrant, visit the specified offsets in each successive
    group of [stride], ordered by the point numbers. -/
def sector (stride k : Nat) (offsets : List Nat) : List Nat :=
  (List.range k).flatMap fun j => offsets.map (fun r => stride*j+r)

def angular (k : Nat) : List Nat :=
  sector 6 k [2,5] ++ sector 6 k [4] ++ sector 6 k [0,3] ++ sector 6 k [1]

private theorem sector_succ (stride k : Nat) (offsets : List Nat) :
    sector stride (k+1) offsets = sector stride k offsets ++ offsets.map (fun r => stride*k+r) := by
  simp [sector, List.range_succ]

theorem angular_perm (k : Nat) : (angular k).Perm (List.range (6*k)) := by
  induction k with
  | zero => simp [angular, sector]
  | succ k ih =>
    rw [Nat.mul_succ, List.range_add]
    apply List.perm_iff_count.mpr
    intro x
    have eq := List.perm_iff_count.mp ih x
    rw [List.count_append, ← eq]
    simp only [angular, sector_succ, List.count_append, List.map_cons, List.map_nil]
    change _ = _ + List.count x ([0,1,2,3,4,5].map (fun i => 6*k+i))
    simp only [List.map_cons, List.map_nil, List.count_cons, List.count_nil]
    omega

def copies (k : Nat) (word : List Bool) := (List.replicate k word).flatten

private theorem paint {stride : Nat} (offsets : List Nat) (word : List Bool)
    (h : ∀ j < k, offsets.map (fun r => c (stride*j+r)) = word) :
    (sector stride k offsets).map c = copies k word := by
  induction k with
  | zero => simp [sector, copies]
  | succ k ih =>
    rw [sector_succ, List.map_append, ih (fun j hj => h j (by omega)), List.map_map]
    rw [show c ∘ (fun r => stride*k+r) = (fun r => c (stride*k+r)) by rfl, h k (by omega)]
    simp [copies, List.replicate_succ']

/-- Reading a six-bit row repeated in number order, after sorting by angle. -/
def quadrants (k : Nat) (a b c d e f : Bool) :=
  copies k [c,f] ++ copies k [e] ++ copies k [a,d] ++ copies k [b]

theorem reorder {a b d e f g : Bool}
    (h : ∀ j < k, c (6*j) = a ∧ c (6*j+1) = b ∧ c (6*j+2) = d ∧
                   c (6*j+3) = e ∧ c (6*j+4) = f ∧ c (6*j+5) = g) :
    (angular k).map c = quadrants k a b d e f g := by
  unfold angular quadrants
  simp only [List.map_append]
  congr 1
  · congr 1
    · congr 1
      · apply paint; intro j hj
        simp [(h j hj).2.2.1, (h j hj).2.2.2.2.2]
      · apply paint; intro j hj; simp [(h j hj).2.2.2.2.1]
    · apply paint; intro j hj; simp [(h j hj).1, (h j hj).2.2.2.1]
  · apply paint; intro j hj; simp [(h j hj).2.1]

def walk : Bool → List Bool → Nat
  | _, [] => 0
  | a, b :: rest => (if a = b then 0 else 1) + walk b rest

/-- Start with the last bit so that the first step counts the closing gap. -/
def changes (bits : List Bool) := walk (bits.getLast?.getD false) bits

private theorem through (k : Nat) (p a b : Bool) (rest : List Bool) :
    walk p (copies (k+1) [a,b] ++ rest) =
      (if p = a then 0 else 1) + (if a = b then 0 else 2*k+1) + walk b rest := by
  induction k generalizing p with
  | zero => simp [walk, copies, Nat.add_assoc]
  | succ k ih =>
    rw [show copies (k+1+1) [a,b] = a :: b :: copies (k+1) [a,b] by
      simp [copies, List.replicate_succ]]
    rw [List.cons_append, List.cons_append, walk, walk, ih]
    cases p <;> cases a <;> cases b <;> simp <;> omega

private theorem across (k : Nat) (p a : Bool) (rest : List Bool) :
    walk p (copies (k+1) [a] ++ rest) =
      (if p = a then 0 else 1) + walk a rest := by
  induction k generalizing p with
  | zero => simp [walk, copies]
  | succ k ih =>
    rw [show copies (k+1+1) [a] = a :: copies (k+1) [a] by
      simp [copies, List.replicate_succ]]
    rw [List.cons_append, walk, ih]
    simp

theorem quadrant_count (k : Nat) (a b c d e f : Bool) :
    changes (quadrants (k+1) a b c d e f) =
      (if b = c then 0 else 1) + (if c = f then 0 else 2*k+1) +
      (if f = e then 0 else 1) + (if e = a then 0 else 1) +
      (if a = d then 0 else 2*k+1) + (if d = b then 0 else 1) := by
  have last : (quadrants (k+1) a b c d e f).getLast? = some b := by
    rw [quadrants, List.getLast?_append,
        show copies (k+1) [b] = copies k [b] ++ [b] by simp [copies, List.replicate_succ'],
        List.getLast?_append]
    rfl
  unfold changes
  rw [last]
  simp only [quadrants, List.append_assoc, Option.getD_some]
  rw [through, across, through, ← List.append_nil (copies (k+1) [b]), across, walk]
  omega

/-- Every successful common bit, including either choice of first bit,
    has the same number of changes around the circle. -/
theorem common_changes (p : First k c) (q : Second k c) :
    changes ((angular k).map c) = 4*k := by
  cases k with
  | zero => rfl
  | succ k =>
    have alt : ∀ i < 6*(k+1), c i = alternating (c 0) i := fun i hi => forced p q i (by omega)
    have labels : (angular (k+1)).map c =
        quadrants (k+1) (c 0) (!(c 0)) (c 0) (!(c 0)) (c 0) (!(c 0)) := by
      apply reorder
      intro j hj
      simp [alt _ (by omega : 6*j < 6*(k+1)),
            alt _ (by omega : 6*j+1 < 6*(k+1)),
            alt _ (by omega : 6*j+2 < 6*(k+1)),
            alt _ (by omega : 6*j+3 < 6*(k+1)),
            alt _ (by omega : 6*j+4 < 6*(k+1)),
            alt _ (by omega : 6*j+5 < 6*(k+1)), alternating]
      omega
    rw [labels, quadrant_count]
    cases c 0 <;> simp <;> omega

/-- Signs of the individual coordinates, read from the six quadrant assignments. -/
def xSign (i : Nat) : Bool := decide (i%6 = 1 ∨ i%6 = 2 ∨ i%6 = 5)
def ySign (i : Nat) : Bool := decide (i%6 = 2 ∨ i%6 = 4 ∨ i%6 = 5)

theorem x_separates (k : Nat) : First k xSign := by
  intro j hj
  simp only [xSign, ne_eq, decide_eq_decide]
  omega

theorem y_separates (k : Nat) : Second k ySign := by
  intro j hj
  rw [← Nat.mul_assoc]
  by_cases last : 2*j+2 = 6*k
  · rw [last, Nat.mod_self]
    simp only [ySign, ne_eq, decide_eq_decide]
    omega
  · rw [Nat.mod_eq_of_lt (by omega : 2*j+2 < 6*k)]
    simp only [ySign, ne_eq, decide_eq_decide]
    omega

theorem x_changes (hk : 0 < k) : changes ((angular k).map xSign) = 2 := by
  cases k with
  | zero => omega
  | succ k =>
    rw [reorder (c := xSign) (k := k+1) (a := false) (b := true)
          (d := true) (e := false) (f := false) (g := true) (by
            intro j hj; simp [xSign, Nat.add_mod]), quadrant_count]
    simp

theorem y_changes (hk : 0 < k) : changes ((angular k).map ySign) = 2 := by
  cases k with
  | zero => omega
  | succ k =>
    rw [reorder (c := ySign) (k := k+1) (a := false) (b := false)
          (d := true) (e := false) (f := true) (g := true) (by
            intro j hj; simp [ySign, Nat.add_mod]), quadrant_count]
    simp

/-- An eight-point block uses two offsets in every quadrant. -/
def extreme (k : Nat) : List Nat :=
  sector 8 k [0,3] ++ sector 8 k [2,5] ++ sector 8 k [6,1] ++ sector 8 k [4,7]

theorem extreme_perm (k : Nat) : (extreme k).Perm (List.range (8*k)) := by
  induction k with
  | zero => simp [extreme, sector]
  | succ k ih =>
    rw [Nat.mul_succ, List.range_add]
    apply List.perm_iff_count.mpr
    intro x
    have eq := List.perm_iff_count.mp ih x
    rw [List.count_append, ← eq]
    simp only [extreme, sector_succ, List.count_append, List.map_cons, List.map_nil]
    change _ = _ + List.count x ([0,1,2,3,4,5,6,7].map (fun i => 8*k+i))
    simp only [List.map_cons, List.map_nil, List.count_cons, List.count_nil]
    omega

private theorem striped {a b : Nat} (he : a % 2 = 0) (ho : b % 2 = 1)
    (ha : a < 8) (hb : b < 8) (p : P (4*k) c) (q : Q (4*k) c) :
    (sector 8 k [a,b]).map c = copies k [c 0, !(c 0)] := by
  apply paint
  intro j hj
  simp only [List.map_cons, List.map_nil,
    forced p q _ (by omega : 8*j+a < 2*(4*k)),
    forced p q _ (by omega : 8*j+b < 2*(4*k)), alternating]
  simp [show (8*j+a)%2 = 0 by omega, show (8*j+b)%2 = 1 by omega]

theorem extreme_changes (p : P (4*k) c) (q : Q (4*k) c) :
    changes ((extreme k).map c) = 8*k := by
  cases k with
  | zero => rfl
  | succ k =>
    unfold extreme
    simp only [List.map_append, striped (a := 0) (b := 3) rfl rfl (by decide) (by decide) p q,
      striped (a := 2) (b := 5) rfl rfl (by decide) (by decide) p q,
      striped (a := 6) (b := 1) rfl rfl (by decide) (by decide) p q,
      striped (a := 4) (b := 7) rfl rfl (by decide) (by decide) p q, List.append_assoc]
    let word := copies (k+1) [c 0, !(c 0)]
    have last : word.getLast? = some (!(c 0)) := by
      rw [show word = copies k [c 0, !(c 0)] ++ [c 0, !(c 0)] by
            simp [word, copies, List.replicate_succ'], List.getLast?_append]
      rfl
    change changes (word ++ (word ++ (word ++ word))) = _
    unfold changes
    simp only [List.getLast?_append, last, Option.or_some, Option.getD_some]
    rw [← List.append_nil (word ++ (word ++ (word ++ word)))]
    simp only [List.append_assoc]
    unfold word
    rw [through, through, through, through, walk]
    cases c 0 <;> simp <;> omega

end Dovetail.PrimeChoice
