import Std

/-! A finite list of signed sums for a quadrilateral comparison.
Costs are in a common integer unit. Use the same reading of a shift at
both appearances, or charge the discrepancy to the local error. -/
namespace Dovetail.SignRows

abbrev Word := List Bool

def double (w : Word) : List Word := [w ++ w, w ++ w.map (!·)]

/-- Sylvester rows with the two extensions of each row next to one another. -/
def rows : Nat → List Word
  | 0 => [[true]]
  | k+1 => (rows k).flatMap double

private theorem count (ws : List Word) :
    (ws.flatMap double).length = ws.length * 2 := by
  induction ws with
  | nil => rfl
  | cons w ws ih =>
    rw [List.flatMap_cons, List.length_append, ih]
    simp [double, Nat.add_mul, Nat.add_comm]

theorem size (k : Nat) : (rows k).length = 2^k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [rows, count, ih, Nat.pow_succ]

theorem width {k : Nat} {w : Word} (h : w ∈ rows k) :
    w.length = 2^k := by
  induction k generalizing w with
  | zero => simp [rows] at h; simp [h]
  | succ k ih =>
    rw [rows, List.mem_flatMap] at h
    obtain ⟨v,hv,hw⟩ := h
    simp [double] at hw
    rcases hw with rfl | rfl <;> simp [ih hv, Nat.pow_succ, Nat.mul_two]

/-- The first argument locates the start of a block of consecutive slots.
The word specifies the signs in the block. All other slots are unused. -/
abbrev Cost := Nat → Word → Int

def axes (C : Cost) : Nat → Nat → Int
  | 0, i => C i [true]
  | k+1, i => axes C k i + axes C k (i+2^k)

/-- One quadrilateral per matched row of the two halves, recursively.
No comparison is required at an unlisted word. -/
def Checks (C : Cost) (e : Int) : Nat → Nat → Prop
  | 0, _ => True
  | k+1, i =>
    Checks C e k i ∧ Checks C e k (i+2^k) ∧
    ∀ w ∈ rows k, C i (w ++ w) + C i (w ++ w.map (!·)) ≤
      2*(C i w + C (i+2^k) w) + e

private theorem join (p l r : Word → Int) (e : Int) (ws : List Word)
    (step : ∀ w ∈ ws, p (w ++ w) + p (w ++ w.map (!·)) ≤ 2*(l w + r w) + e) :
    ((ws.flatMap double).map p).sum ≤
      2*((ws.map l).sum + (ws.map r).sum) + (ws.length : Int)*e := by
  induction ws with
  | nil => simp
  | cons w ws ih =>
    have a := step w (by simp)
    have b := ih (fun v h => step v (List.mem_cons_of_mem _ h))
    simp only [List.flatMap_cons, double, List.cons_append, List.nil_append,
      List.map_cons, List.sum_cons, List.length_cons, Int.natCast_succ, Int.add_mul,
      Int.one_mul] at *
    omega

variable {C : Cost} {k i : Nat} {e : Int}

/-- For a = 2^k, the total excess due to local errors is at most a(a-1)e/2. -/
theorem total (ok : Checks C e k i) :
    2*((rows k).map (C i)).sum ≤
      (2:Int)^k * (2*axes C k i + ((2:Int)^k-1)*e) := by
  induction k generalizing i with
  | zero => simp [axes, rows]
  | succ k ih =>
    rw [Checks] at ok
    obtain ⟨left,right,step⟩ := ok
    have a := ih left
    have b := ih right
    have c := join (C i) (C i) (C (i+2^k)) e (rows k) step
    rw [size, Int.natCast_pow] at c
    rw [rows, axes, Int.pow_succ]
    grind

private theorem lower (L : Int) (p : Word → Int) (ws : List Word)
    (h : ∀ w ∈ ws, L ≤ p w) : (ws.length : Int)*L ≤ (ws.map p).sum := by
  induction ws with
  | nil => simp
  | cons w ws ih =>
    have a := h w (by simp)
    have b := ih (fun v hv => h v (List.mem_cons_of_mem _ hv))
    simp only [List.length_cons, List.map_cons, List.sum_cons, Int.natCast_succ,
      Int.add_mul, Int.one_mul]
    omega

/-- A common terminal bound is needed only on the displayed rows. -/
theorem terminal (ok : Checks C e k i) {L : Int} (all : ∀ w ∈ rows k, L ≤ C i w) :
    2*L ≤ 2*axes C k i + ((2:Int)^k-1)*e := by
  have h := lower L (C i) (rows k) all
  rw [size, Int.natCast_pow] at h
  apply Int.le_of_mul_le_mul_left (a := (2:Int)^k) _ (Int.pow_pos (by decide))
  apply Int.le_trans _ (total ok)
  grind

theorem affordable (ok : Checks C 0 k i) :
    ∃ w ∈ rows k, C i w ≤ axes C k i := by
  apply Classical.byContradiction
  intro h
  have all (w) (hw : w ∈ rows k) : axes C k i + 1 ≤ C i w := by
    have bad : ¬ C i w ≤ axes C k i := fun le => h ⟨w,hw,le⟩
    omega
  have bound := terminal ok all
  omega

end Dovetail.SignRows
