import Dovetail.CutPeak

/-! Normalized response of the folded uniform grid. In the paired row the
two normalized interpolation weights at radius j sum to
(-1)^j (t_{j-1}+t_j) d_j. The outer pair is omitted at the probe. -/
namespace Dovetail.CutPeak

def den (m x : Rat) := (2*m-1)^2 - 4*x^2
def d (m x : Rat) := (2*m-1)^2 / den m x

def v (m : Rat) : Nat → Rat
  | 0 => 1
  | i+1 => (t m i + t m (i+1))*d m (i+1) - v m i

theorem base {m x : Rat} (hm : 8 ≤ m) (hx : 0 ≤ x) (endpt : x+1 ≤ m) :
    2*m ≤ den m x ∧ d m x * den m x = (2*m-1)^2 ∧ 1 ≤ d m x ∧ d m x ≤ 2*m := by
  have a := sq (show x ≤ m-1 by grind) hx
  have b := Rat.mul_nonneg hx hx
  have z : 2*m ≤ den m x := by unfold den; grind
  have pos : 0 < den m x := by grind
  have e : d m x * den m x = (2*m-1)^2 := Rat.div_mul_cancel (by grind)
  refine ⟨z, e, Rat.le_of_mul_le_mul_right ?_ pos, Rat.le_of_mul_le_mul_right ?_ pos⟩
  · rw [e]
    unfold den
    grind
  · rw [e]
    have := Rat.mul_le_mul_of_nonneg_left z (show 0 ≤ 2*m by grind)
    grind

theorem inner {m x : Rat} (hm : 8 ≤ m) (hx : 0 ≤ x) (small : 2*x ≤ m) :
    2*m^2 ≤ den m x ∧ d m x ≤ 2 := by
  have ⟨z, e, _⟩ := base hm hx (by grind)
  have a := sq small (by grind)
  have b := Rat.mul_nonneg (show 0 ≤ m-8 by grind) (show 0 ≤ m by grind)
  have bound : 2*m^2 ≤ den m x := by unfold den; grind
  exact ⟨bound, Rat.le_of_mul_le_mul_right (by rw [e]; grind) (show 0 < den m x by grind)⟩

theorem jump {m x : Rat} (hm : 8 ≤ m) (hx : 1 ≤ x) (endpt : x+1 ≤ m) :
    0 ≤ d m x - d m (x-1) ∧
    (2*x ≤ m → m^2*(d m x-d m (x-1)) ≤ 8*x) := by
  obtain ⟨z,e,_⟩ := base hm (show 0 ≤ x by grind) endpt
  obtain ⟨_,f,unit,_⟩ := base hm (show 0 ≤ x-1 by grind) (by grind)
  have eq : den m x * (d m x-d m (x-1)) = (8*x-4)*d m (x-1) := by
    unfold den at *
    grind
  have pos := Rat.mul_nonneg (show 0 ≤ 8*x-4 by grind) (show 0 ≤ d m (x-1) by grind)
  have up := lo (b:=d m x-d m (x-1)) (show 0 < den m x by grind) (by grind)
  refine ⟨up, ?_⟩
  intro small
  have h := (inner hm (show 0 ≤ x by grind) small).1
  have l := (inner hm (show 0 ≤ x-1 by grind) (by grind)).2
  have := Rat.mul_le_mul_of_nonneg_right h up
  have := Rat.mul_le_mul_of_nonneg_left l (show 0 ≤ 8*x-4 by grind)
  grind

theorem far {m x a : Rat} (hm : 8 ≤ m) (g : Bounds m x a)
    (hx : m ≤ 3*x) : m^2*a ≤ 324 := by
  have pos : 0 < m*m := Rat.mul_pos (by grind) (by grind)
  have q := sq hx (by grind)
  have h := sq q (by grind)
  have := Rat.mul_le_mul_of_nonneg_right h g.nonneg
  have := g.fourth
  exact Rat.le_of_mul_le_mul_left (by grind) pos

/-- The price of one change of d can be charged to loss of t up to
halfway. Beyond halfway pay with the fourth moment. -/
theorem pay {m : Rat} (hm : 8 ≤ m) (i : Nat) (stop : (i:Rat)+2 ≤ m) :
    m^2*t m i*(d m (i+1) - d m i) ≤
      8*m*(t m i - t m (i+1)) + 324*(d m (i+1) - d m i) := by
  have gi := bounds (m:=m) (by grind) i (by grind)
  have u := gi.nonneg
  have c := move (show 0 < m by grind) (show 1 ≤ (i:Rat)+1 by grind)
    (by grind) u (step (by grind) i)
  have h := jump hm (show 1 ≤ (i:Rat)+1 by grind) (by grind)
  rw [show (i:Rat)+1-1 = i by grind] at h
  by_cases small : 2*((i:Rat)+1) ≤ m
  · have := Rat.mul_le_mul_of_nonneg_right (h.2 small) u
    grind
  · have := Rat.mul_le_mul_of_nonneg_right (far hm gi (by grind)) h.1
    have := Rat.mul_nonneg (show 0 ≤ m by grind) (show 0 ≤ t m i - t m (i+1) by grind)
    grind

def budget (m : Rat) (i : Nat) := 8*m*(1-t m i) + 324*(d m i-1)
def residual (m : Rat) (i : Nat) := m^2*(v m i - t m i*d m i)

theorem paid {m : Rat} (hm : 8 ≤ m) (i : Nat) (stop : (i:Rat)+1 ≤ m) :
    residual m i ≤ budget m i ∧ -residual m i ≤ budget m i := by
  induction i with
  | zero =>
    have e : d m 0 = 1 := by
      obtain ⟨z,f,_⟩ := base hm (show (0:Rat) ≤ 0 by decide) (by grind)
      have pos : 0 < den m 0 := by grind
      exact Rat.le_antisymm (Rat.le_of_mul_le_mul_right (by rw [f]; unfold den; grind) pos) (base hm (show (0:Rat) ≤ 0 by decide) (by grind)).2.2.1
    simp only [residual, budget, t, v, Rat.natCast_ofNat, e]
    grind
  | succ i ih =>
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at stop
    have z := ih (by grind)
    have u := pay hm i (by grind)
    have g := Rat.mul_nonneg
      (show 0 ≤ m^2*t m i by
        have := Rat.mul_nonneg (Rat.mul_nonneg (show 0 ≤ m by grind) (show 0 ≤ m by grind))
          (bounds (m:=m) (by grind) i (by grind)).nonneg
        grind)
      (show 0 ≤ d m (i+1) - d m i by
        have := (jump hm (show 1 ≤ (i:Rat)+1 by grind) (by grind)).1
        rw [show (i:Rat)+1-1 = i by grind] at this
        exact this)
    unfold residual budget at z ⊢
    simp only [Rat.natCast_add, Rat.natCast_ofNat, v]
    grind

/-- Uniform, including the cut just inside the probe. -/
theorem response {m : Rat} (hm : 8 ≤ m) (i : Nat) (stop : (i:Rat)+1 ≤ m) :
    m*((v m i).abs-t m i) ≤ 1304 ∧ m*(t m i-(v m i).abs) ≤ 1304 := by
  have mp : 0 < m := by grind
  have b := bounds mp i (by grind)
  obtain ⟨a,b'⟩ := paid hm i stop
  obtain ⟨_,id,unit,high⟩ := base hm (Rat.natCast_nonneg (a:=i)) stop
  have t0 := b.nonneg
  have mt := Rat.mul_nonneg (show 0 ≤ m by grind) t0
  have budgetCap : budget m i ≤ 656*m := by unfold budget; grind
  have u : m*(v m i - t m i*d m i) ≤ 656 := by
    unfold residual at a
    exact Rat.le_of_mul_le_mul_left (by grind) mp
  have l : m*(t m i*d m i - v m i) ≤ 656 := by
    unfold residual at b'
    exact Rat.le_of_mul_le_mul_left (by grind) mp
  have lo := Rat.mul_le_mul_of_nonneg_left unit mt
  have hi : m*t m i*(d m i-1) ≤ 648 := by
    by_cases small : 2*(i:Rat) ≤ m
    · obtain ⟨h,_⟩ := inner hm Rat.natCast_nonneg small
      have pos : 0 < den m i := by have := (base hm Rat.natCast_nonneg stop).1; grind
      have s := b.second
      have z := Rat.mul_le_mul_of_nonneg_left (show (i:Rat)^2*t m i ≤ m by grind) (show 0 ≤ m by grind)
      have e : (d m i-1)*den m i = 4*(i:Rat)^2 := by unfold den at *; grind
      apply Rat.le_of_mul_le_mul_right _ pos
      rw [Rat.mul_assoc, e]
      have := Rat.mul_pos mp mp
      grind
    · have h := far hm b (by grind)
      have := Rat.mul_le_mul_of_nonneg_left high mt
      grind
  by_cases nonneg : 0 ≤ v m i
  · rw [Rat.abs_of_nonneg nonneg]
    grind
  · rw [Rat.abs_of_nonpos (show v m i ≤ 0 by grind)]
    have := Rat.mul_nonneg (show 0 ≤ m by grind) (show 0 ≤ -v m i by grind)
    grind

/-- The absolute price of the remaining outer pair. -/
def probe (m : Rat) (i : Nat) : Rat := t m i * ((2*m-1)^2 / (4*m-1))

theorem outer {m : Rat} (hm : 8 ≤ m) (i : Nat) (last : (i:Rat)+1 = m) :
    0 ≤ probe m i ∧ m*probe m i ≤ 324 := by
  have b := bounds (m:=m) (by grind) i (by grind)
  have f := far hm b (by grind)
  have t0 := b.nonneg
  have e : (2*m-1)^2 / (4*m-1) * (4*m-1) = (2*m-1)^2 := Rat.div_mul_cancel (by grind)
  have p : 0 < 4*m-1 := by grind
  have u : (2*m-1)^2 / (4*m-1) ≤ m :=
    Rat.le_of_mul_le_mul_right (by rw [e]; grind) p
  have l : 0 ≤ (2*m-1)^2 / (4*m-1) := by
    have := Rat.mul_pos (show 0 < 2*m-1 by grind) (show 0 < 2*m-1 by grind)
    exact Rat.le_of_mul_le_mul_right (by rw [e]; grind) p
  have := Rat.mul_le_mul_of_nonneg_left u (Rat.mul_nonneg (show 0 ≤ m by grind) t0)
  exact ⟨Rat.mul_nonneg t0 l, by unfold probe; grind⟩


/-- Twice the normalized binomial factor. Its recurrence identifies
the t-based response with the paired p-based row in CutDistance. -/
def pair (m : Rat) : Nat → Rat
  | 0 => 2
  | i+1 => t m i + t m (i+1)

theorem change {m : Rat} (hm : 0 < m) (i : Nat) :
    (m-(i:Rat))*pair m i = 2*m*t m i := by
  cases i with
  | zero => simp [pair,t]; grind
  | succ i =>
    rw [pair]
    simp only [Rat.natCast_add, Rat.natCast_ofNat]
    have := step hm i
    grind

theorem paired {m : Rat} (hm : 0 < m) (i : Nat) :
    (m+(i+1:Rat))*pair m (i+1) = (m-(i:Rat))*pair m i ∧
    v m (i+1) = pair m (i+1)*d m (i+1) - v m i := by
  rw [change hm, pair, v]
  have := step hm i
  grind

theorem lastPair {m : Rat} (hm : 0 < m) (i : Nat) (last : (i:Rat)+1=m) :
    pair m (i+1)*d m m = -probe m i := by
  have v0 : t m (i+1) = 0 := by
    have h := step hm i
    rw [last] at h
    have p : 0 < m+m := by grind
    exact Rat.le_antisymm (Rat.le_of_mul_le_mul_left (by grind) p)
      (Rat.le_of_mul_le_mul_left (by grind) p)
  rw [pair,v0]
  unfold d den probe
  have mp : 1 ≤ m := by grind
  have p : 0 < 4*m-1 := by grind
  have e := Rat.div_mul_cancel (a:=(2*m-1)^2) (show 4*m-1 ≠ 0 by grind)
  have f := Rat.div_mul_cancel (a:=(2*m-1)^2) (show -(4*m-1) ≠ 0 by grind)
  have g : (2*m-1)^2 / -(4*m-1) = -((2*m-1)^2/(4*m-1)) :=
    Rat.le_antisymm (Rat.le_of_mul_le_mul_right (by grind) p)
      (Rat.le_of_mul_le_mul_right (by grind) p)
  rw [show (2*m-1)^2-4*m^2 = -(4*m-1) by grind, g]
  grind

end Dovetail.CutPeak
