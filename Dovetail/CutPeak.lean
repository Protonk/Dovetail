
import Std

/-! Finite estimates on the comparison row. All indices go outwards
from the centre. The terminal zero is useful for bounding the probe. -/
namespace Dovetail.CutPeak

def t (m : Rat) : Nat → Rat
  | 0 => 1
  | j+1 => t m j * (m-(j+1:Rat)) / (m+(j+1:Rat))

def B (m : Rat) (j : Nat) : Rat := (2*j+1:Rat)*t m j

theorem prod {a b c d : Rat} (u : a ≤ b) (v : c ≤ d) (p : 0 ≤ a) (q : 0 ≤ d) :
    a*c ≤ b*d :=
  Rat.le_trans (Rat.mul_le_mul_of_nonneg_left v p) (Rat.mul_le_mul_of_nonneg_right u q)

theorem sq {a b : Rat} (u : a ≤ b) (p : 0 ≤ a) : a^2 ≤ b^2 := by
  have := prod u u p (Rat.le_trans p u)
  grind

theorem lo {a b : Rat} (p : 0 < a) (h : a*b ≥ 0) : 0 ≤ b :=
  Rat.le_of_mul_le_mul_left (by grind) p

theorem step {m : Rat} (hm : 0 < m) (i : Nat) :
    (m+(i+1:Rat))*t m (i+1) = (m-(i+1:Rat))*t m i := by
  rw [t, Rat.mul_comm, Rat.div_mul_cancel (by grind), Rat.mul_comm]

theorem slope {m : Rat} (hm : 0 < m) (i : Nat) :
    (m+(i+1:Rat))*(B m (i+1) - B m i) =
      2*(m-2*(i+1:Rat)^2)*t m i := by
  have h := congrArg (fun z => (2*(i+1:Rat)+1)*z) (step hm i)
  unfold B
  simp only [Rat.natCast_add, Rat.natCast_ofNat]
  grind

theorem move {m j a b : Rat} (hm : 0 < m) (hj : 1 ≤ j) (endpt : j ≤ m)
    (ha : 0 ≤ a) (e : (m+j)*b=(m-j)*a) :
    0 ≤ b ∧ b ≤ a ∧ j*a ≤ m*(a-b) ∧ 2*j*b ≤ m*(a-b) ∧ m*(a-b) ≤ 2*j*a := by
  have a0 := Rat.mul_nonneg (show 0 ≤ m-j by grind) ha
  have b0 := lo (a:=m+j) (b:=b) (by grind) (by grind)
  have pos := Rat.mul_nonneg (show 0 ≤ j by grind) (show 0 ≤ a+b by grind)
  have ba := lo (a:=m) (b:=a-b) hm (by grind)
  have := Rat.mul_nonneg (show 0 ≤ j by grind) ba
  have := Rat.mul_nonneg (show 0 ≤ j by grind) b0
  grind

structure Bounds (m j a : Rat) : Prop where
  nonneg : 0 ≤ a
  unit : a ≤ 1
  loss : m*(1-a) ≤ j*(j+1)
  second : j^2*a ≤ m*(1-a)
  fourth : j^4*a ≤ 4*m^2

private theorem fourth {m j a b : Rat} (hm : 0 < m) (hj : 1 ≤ j)
    (ha : 0 ≤ a) (paid : j*a ≤ m*(a-b))
    (prev : (j-1)^4*a ≤ 4*m^2) (second : j^2*b ≤ m) : j^4*b ≤ 4*m^2 := by
  have j0 : 0 ≤ j := by grind
  have j2 := Rat.mul_nonneg j0 j0
  have j3 := Rat.mul_nonneg j2 j0
  by_cases small : j^2 ≤ 4*m
  · have := prod small second (by grind) (by grind)
    grind
  · have expand := Rat.mul_nonneg (show 0 ≤ 6*j*j-4*j+1 by
      have := Rat.mul_nonneg j0 (show 0 ≤ j-1 by grind)
      grind) ha
    have h := Rat.mul_le_mul_of_nonneg_left paid (show 0 ≤ j^4 by
      have := Rat.mul_nonneg j2 j2
      grind)
    have h' := Rat.mul_nonneg (show 0 ≤ j^2-4*m by grind) (Rat.mul_nonneg j3 ha)
    have g : j^4*b ≤ j^4*a-4*j^3*a := Rat.le_of_mul_le_mul_left (by grind) hm
    grind

theorem bounds {m : Rat} (hm : 0 < m) (i : Nat) (hi : (i:Rat) ≤ m) :
    Bounds m i (t m i) := by
  induction i with
  | zero =>
    simp only [t, Rat.natCast_ofNat]
    have := Rat.mul_nonneg (show 0 ≤ m by grind) (show 0 ≤ m by grind)
    constructor <;> grind
  | succ i ih =>
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at hi ⊢
    obtain ⟨ha,one,l,s,f⟩ := ih (by grind)
    obtain ⟨hb,ba,r,u,v⟩ := move hm (by grind) hi ha (step hm i)
    have cost := Rat.mul_le_mul_of_nonneg_left one (show 0 ≤ (i:Rat)+1 by grind)
    have dec := Rat.mul_le_mul_of_nonneg_left ba (show 0 ≤ (i:Rat)^2 by
      have := Rat.mul_nonneg (Rat.natCast_nonneg (a:=i)) (Rat.natCast_nonneg (a:=i))
      grind)
    have s' : (i+1:Rat)^2*t m (i+1) ≤ m*(1-t m (i+1)) := by grind
    refine ⟨hb, by grind, by grind, s', fourth hm (by grind) ha r ?_ ?_⟩
    · rw [show (i:Rat)+1-1 = i by grind]
      exact f
    · have := Rat.mul_nonneg (show 0 ≤ m by grind) hb
      grind

theorem stamp (n : Nat) (j : Nat) (hj : j ≤ n) : (j:Rat) ≤ (n:Rat) :=
  Rat.natCast_le_natCast.mpr hj

theorem pos {m : Rat} (hm : 0 < m) (i : Nat) (hi : (i:Rat) < m) : 0 < t m i := by
  induction i with
  | zero => rw [t]; decide
  | succ i ih =>
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at hi
    have a := Rat.mul_pos (show 0 < m - (i+1:Rat) by grind) (ih (by grind))
    have b := step hm i
    exact Rat.lt_of_mul_lt_mul_left (a:=0) (b:=t m (i+1)) (c:=m+(i+1:Rat)) (by grind) (by grind)

theorem signs {m : Rat} (hm : 0 < m) (i : Nat) (hi : (i+1:Rat) ≤ m) :
    (B m i ≤ B m (i+1) ↔ 2*(i+1:Rat)^2 ≤ m) ∧
    (B m (i+1) ≤ B m i ↔ m ≤ 2*(i+1:Rat)^2) := by
  have h := slope hm i
  have p := pos hm i (by grind)
  have q : 0 < m+(i+1:Rat) := by grind
  constructor <;> constructor <;> intro e
  · exact Rat.le_of_mul_le_mul_right (by
      have := Rat.mul_le_mul_of_nonneg_left e (show 0 ≤ m+(i+1:Rat) by grind)
      grind) p
  · exact Rat.le_of_mul_le_mul_left (by
      have := Rat.mul_le_mul_of_nonneg_right e (show 0 ≤ t m i by grind)
      grind) q
  · exact Rat.le_of_mul_le_mul_right (by
      have := Rat.mul_le_mul_of_nonneg_left e (show 0 ≤ m+(i+1:Rat) by grind)
      grind) p
  · exact Rat.le_of_mul_le_mul_left (by
      have := Rat.mul_le_mul_of_nonneg_right e (show 0 ≤ t m i by grind)
      grind) q

def Wins (n : Nat) (Q : Nat → Rat) (j : Nat) : Prop :=
  j ≤ n ∧ ∀ i, i ≤ n → Q i ≤ Q j

theorem existsWinner (n : Nat) (Q : Nat → Rat) : ∃ j, Wins n Q j := by
  induction n with
  | zero => exact ⟨0, by simp [Wins]⟩
  | succ n ih =>
    obtain ⟨j, hj, h⟩ := ih
    by_cases e : Q j ≤ Q (n+1)
    · refine ⟨n+1, Nat.le_refl _, fun i hi => ?_⟩
      by_cases g : i ≤ n
      · exact Rat.le_trans (h i g) e
      · rw [show i=n+1 by omega]
        exact Rat.le_refl
    · refine ⟨j, by omega, fun i hi => ?_⟩
      by_cases g : i ≤ n
      · exact h i g
      · rw [show i=n+1 by omega]
        grind

/-- The weak ends include both winners at a tie. -/
theorem exactPeak (n j : Nat) (hn : 0 < (n:Rat)) (hj : j ≤ n) :
    Wins n (B n) j ↔ 2*(j:Rat)^2 ≤ (n:Rat) ∧ (n:Rat) ≤ 2*((j:Rat)+1)^2 := by
  have slot : ∀ i, i+1 ≤ n → (i+1:Rat) ≤ (n:Rat) := by
    intro i h
    simpa using stamp n _ h
  constructor
  · rintro ⟨_, w⟩
    constructor
    · cases j with
      | zero => simp; grind
      | succ i => simpa using (signs hn i (slot i hj)).1.mp (w i (by omega))
    · by_cases e : j+1 ≤ n
      · exact (signs hn j (slot j e)).2.mp (w _ e)
      · have := Rat.mul_nonneg (Rat.natCast_nonneg (a:=j)) (Rat.natCast_nonneg (a:=j))
        have g : j = n := by omega
        subst j
        grind
  · rintro ⟨a,b⟩
    refine ⟨hj, fun i hi => ?_⟩
    by_cases e : i ≤ j
    · have chain : ∀ k, k ≤ j → B n (j-k) ≤ B n j := by
        intro k
        induction k with
        | zero => intro; exact Rat.le_refl
        | succ k ih =>
          intro hk
          let z := j-(k+1)
          have h : z+1 ≤ j := by unfold z; omega
          have l : (z+1:Rat) ≤ (j:Rat) := by simpa using stamp j _ h
          have := sq l (by grind)
          apply Rat.le_trans ((signs hn z (slot z (by omega))).1.mpr (by grind))
          rw [show z+1 = j-k by unfold z; omega]
          exact ih (by omega)
      simpa [Nat.sub_sub_self e] using chain (j-i) (by omega)
    · have chain : ∀ k, j+k ≤ n → B n (j+k) ≤ B n j := by
        intro k
        induction k with
        | zero => intro; exact Rat.le_refl
        | succ k ih =>
          intro hk
          have l := stamp (j+k) j (by omega)
          have := sq (show (j+1:Rat) ≤ (↑(j+k)+1:Rat) by grind) (by grind)
          exact Rat.le_trans ((signs hn (j+k) (slot _ hk)).2.mpr (by grind)) (ih (by omega))
      simpa [Nat.add_sub_of_le (show j ≤ i by omega)] using chain (i-j) (by omega)

end Dovetail.CutPeak
