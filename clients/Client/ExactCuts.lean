import Dovetail.CutResponse

/-! Finite cut comparisons for the folded grid. We use the signed central
normalization of CutResponse. The interpolation reduction, endpoint
estimate and comparison with the two shortened gaps come from the written proof. -/
namespace Client.ExactCuts
open Dovetail.CutPeak

/-- Indices 1 through L, with a strictly increasing first pair. -/
structure Turns (L : Nat) (δ : Nat → Rat) : Prop where
  first : 0 < δ 1
  second : δ 1 < δ 2
  peak : ∃ p, 2 ≤ p ∧ p ≤ L ∧
    (∀ i, 1 ≤ i → i < p → δ i ≤ δ (i+1)) ∧
    (∀ i, p ≤ i → i < L → δ (i+1) ≤ δ i)

/-- Work in from each end. Strict positivity is needed even if two
successive increments are equal at the maximum. -/
theorem inward {L : Nat} {δ E : Nat → Rat} (shape : Turns L δ)
    (start : E 0 = 0) (next : ∀ i, E (i+1) = δ (i+1) - E i)
    (last : 0 < E L ∧ E L < δ L) :
    ∀ j, 1 ≤ j → j ≤ L → 0 < E j := by
  obtain ⟨p, hp, hL, up, down⟩ := shape.peak
  have left : ∀ i, 1 ≤ i → i ≤ p → 0 < E i ∧ E i ≤ δ i ∧ (2 ≤ i → E i < δ i) := by
    intro i
    induction i with
    | zero => omega
    | succ i ih =>
      intro _ hi
      have e := next i
      by_cases h : i = 0
      · subst i
        have := shape.first
        simp only [Nat.zero_add] at *
        grind
      obtain ⟨pos, le, lt⟩ := ih (by omega) (by omega)
      have u : E i < δ (i+1) := by
        by_cases z : i = 1
        · subst i
          have := shape.second
          grind
        · have := lt (by omega)
          have := up i (by omega) hi
          grind
      grind
  have right : ∀ k, p ≤ L-k → 0 < E (L-k) ∧ E (L-k) < δ (L-k) := by
    intro k
    induction k with
    | zero => exact fun _ => last
    | succ k ih =>
      intro h
      have e := next (L-(k+1))
      have u := down (L-(k+1)) h (by omega)
      rw [show L-(k+1)+1 = L-k by omega] at e u
      have := ih (by omega)
      grind
  intro j h jL
  by_cases hj : j ≤ p
  · exact (left j h hj).1
  · simpa [Nat.sub_sub_self jL] using (right (L-j) (by omega)).1

def error (n i : Nat) := v n i - t n i * d n i
def delta (n i : Nat) := t n (i-1) * (d n i - d n (i-1:Nat))

theorem update (n i : Nat) :
    error n (i+1) = delta n (i+1) - error n i := by
  simp only [error, delta, Nat.add_sub_cancel, v]
  grind

structure Envelope (n : Nat) : Prop where
  shape : Turns (n-1) (delta n)
  endpoint : 0 < error n (n-1) ∧ error n (n-1) < delta n (n-1)

/-- The upper bound is strict, including at zero. -/
theorem sandwich {n : Nat} (hn : 100 ≤ n) (h : Envelope n)
    (j : Nat) (hj : j+2 ≤ n) :
    t n j*d n j ≤ v n j ∧ v n j < t n j*d n (j+1:Nat) := by
  have m : 8 ≤ (n:Rat) := by simpa using stamp n 8 (by omega)
  have z : error n 0 = 0 := by
    obtain ⟨a,b,_⟩ := base m (Rat.le_refl (a:=0)) (by grind)
    have p : 0 < den n 0 := by grind
    have e : d n 0 = 1 := Rat.le_antisymm
      (Rat.le_of_mul_le_mul_right (by rw [b]; unfold den; grind) p)
      (base m (Rat.le_refl (a:=0)) (by grind)).2.2.1
    simp [error, v, t, e]
    grind
  have inc := inward h.shape z (update n) h.endpoint
  have lo : 0 ≤ error n j := by
    cases j with
    | zero => rw [z]; exact Rat.le_refl
    | succ j => exact Rat.le_of_lt (inc _ (by omega) (by omega))
  have hi := inc (j+1) (by omega) (by omega)
  rw [update] at hi
  simp only [delta, Nat.add_sub_cancel, error] at hi lo
  grind

/-- Dividing a row by one positive constant does not affect any winner.
D contains the ordinary drops in whichever such units are used. -/
structure Drops (n c B C : Nat) (D Q : Nat → Rat) : Prop where
  ordinary : ∀ i, i+2 ≤ n → Q i = (v n i).abs * D i
  positive : ∀ i, i+2 ≤ n → 0 < D i
  ends : Q (n-1) < Q (n-3) ∧ Q n < Q (n-3)
  before : ∀ i, i+3 ≤ n → 2*(i+1)^2 + 2*C ≤ c*n →
    ((n:Rat)+(i+1:Rat))*D i ≤ ((n:Rat)-(i+1:Rat))*D (i+1)
  after : ∀ i, i+3 ≤ n → c*n + 2*B ≤ 2*(i+1)^2 →
    ((n:Rat)-(i+1:Rat))*D (i+1)*d n (i+2:Nat) ≤
      ((n:Rat)+(i+1:Rat))*D i*d n i

private theorem compare {a b x y p q r s u w : Rat}
    (hp : 0 < p) (hq : 0 < q) (hr : 0 < r)
    (ha : 0 < a) (hu : 0 < u) (step : u*b = w*a)
    (lo : a*p ≤ x) (hi : x < a*q) (lo' : b*q ≤ y) (hi' : y < b*s)
    (d0 : 0 < w) (e : Rat) (he : 0 < e) :
    (u*r ≤ w*e → x.abs*r < y.abs*e) ∧
    (w*e*s ≤ u*r*p → y.abs*e < x.abs*r) := by
  have hb : 0 < b := Rat.lt_of_mul_lt_mul_left
    (by have := Rat.mul_pos d0 ha; grind) (by grind : 0 ≤ u)
  have := Rat.mul_pos ha hp
  have := Rat.mul_pos hb hq
  rw [Rat.abs_of_nonneg (by grind), Rat.abs_of_nonneg (by grind)]
  constructor
  · intro h
    have rise : a*r ≤ b*e := by
      have := Rat.mul_le_mul_of_nonneg_left h (Rat.le_of_lt ha)
      have := congrArg (fun z => z*e) step
      exact Rat.le_of_mul_le_mul_left (by grind) hu
    have := Rat.mul_le_mul_of_nonneg_left rise (Rat.le_of_lt hq)
    have := Rat.mul_lt_mul_of_pos_right hi hr
    have := Rat.mul_le_mul_of_nonneg_right lo' (Rat.le_of_lt he)
    grind
  · intro h
    have fall : b*e*s ≤ a*r*p := by
      have := Rat.mul_le_mul_of_nonneg_left h (Rat.le_of_lt ha)
      have := congrArg (fun z => z*e*s) step
      exact Rat.le_of_mul_le_mul_left (by grind) hu
    have := Rat.mul_lt_mul_of_pos_right hi' he
    have := Rat.mul_le_mul_of_nonneg_right lo (Rat.le_of_lt hr)
    grind

theorem neighbours {n c B C : Nat} {D Q : Nat → Rat} (hn : 100 ≤ n)
    (h : Envelope n) (r : Drops n c B C D Q) (i : Nat) (hi : i+3 ≤ n) :
    (2*(i+1)^2 + 2*C ≤ c*n → Q i < Q (i+1)) ∧
    (c*n + 2*B ≤ 2*(i+1)^2 → Q (i+1) < Q i) := by
  have m : 8 ≤ (n:Rat) := by simpa using stamp n 8 (by omega)
  have k : (i:Rat)+1+1+1 ≤ n := by
    have := stamp n (i+1+1+1) hi
    simpa using this
  have dp : ∀ j : Nat, j+1 ≤ n → 0 < d n j := by
    intro j hj
    have t : (j:Rat)+1 ≤ n := by simpa using stamp n _ hj
    have := (base m Rat.natCast_nonneg t).2.2.1
    grind
  have a := sandwich hn h i (by omega)
  have b := sandwich hn h (i+1) hi
  have l := compare (dp i (by omega)) (dp (i+1) (by omega))
    (r.positive i (by omega)) (pos (by grind) i (by grind))
    (by grind) (step (m:=(n:Rat)) (by grind) i)
    a.1 a.2 b.1 b.2 (by grind) _ (r.positive (i+1) hi)
  rw [r.ordinary i (by omega), r.ordinary (i+1) hi]
  exact ⟨fun z => l.1 (r.before i hi z), fun z => l.2 (r.after i hi z)⟩

def Band (n c B C j : Nat) :=
  2*j^2 < c*n + 2*B ∧ c*n < 2*(j+1)^2 + 2*C

/-- One actual neighbour rules out each position, ties included.
Neither of the shortened gaps is treated as an ordinary gap. -/
theorem band {n c B C j : Nat} {D Q : Nat → Rat} (hn : 100 ≤ n) (hc : 1 ≤ c ∧ c ≤ 3)
    (h : Envelope n) (r : Drops n c B C D Q) (w : Wins n Q j) :
    Band n c B C j := by
  have stop : j+2 ≤ n := by
    have a := r.ends
    have b := w.2 (n-3) (by omega)
    have := w.1
    by_cases hj : j = n ∨ j = n-1
    · rcases hj with z|z <;> rw [z] at b <;> grind
    · omega
  constructor
  · cases j with
    | zero =>
      have := Nat.mul_le_mul_right n hc.1
      simp
      omega
    | succ i =>
      by_cases e : c*n + 2*B ≤ 2*(i+1)^2
      · have := (neighbours hn h r i stop).2 e
        have := w.2 i (by omega)
        grind
      · omega
  · by_cases hj : j+3 ≤ n
    · by_cases e : 2*(j+1)^2 + 2*C ≤ c*n
      · have := (neighbours hn h r j hj).1 e
        have := w.2 (j+1) (by omega)
        grind
      · omega
    · have := Nat.mul_le_mul_right n hc.2
      have := Nat.mul_le_mul_left (j+1) (show 3 ≤ j+1 by omega)
      rw [Nat.pow_two]
      omega

def Schedule (c B C : Nat) :=
  (c = 1 ∧ B = 2 ∧ C ≤ 25) ∨ (c = 3 ∧ B = 4 ∧ C = 1)

private theorem narrow {n j : Nat} (hn : 4096 ≤ n) (hi : 2*j^2 < 3*n+8) :
    32*j ≤ n := by
  by_cases h : 32*j ≤ n
  · exact h
  have a := Nat.mul_le_mul_left j (show 128 ≤ j by omega)
  rw [Nat.pow_two] at hi
  omega

theorem width {n c B C j : Nat} (hn : 4096 ≤ n) (s : Schedule c B C)
    (h : Band n c B C j) :
    (4*j + 2 + 2*C)^2 ≤ 26*n ∧ c*n < 2*j^2 + (4*j + 2 + 2*C) ∧
    2*j^2 ≤ c*n + (4*j + 2 + 2*C) := by
  obtain ⟨lo,hi⟩ := h
  rw [show 2*(j+1)^2 = 2*j^2 + 4*j + 2 by grind] at hi
  have one : 1 ≤ j := by
    by_cases z : j = 0
    · subst j
      rcases s with ⟨rfl,rfl,_⟩ | ⟨rfl,rfl,rfl⟩ <;> omega
    · omega
  rcases s with ⟨rfl,rfl,small⟩ | ⟨rfl,rfl,rfl⟩
  · have := narrow (j:=j) hn (by omega)
    have p := Nat.pow_le_pow_left (show 4*j + 2 + 2*C ≤ 4*j+52 by omega) 2
    rw [show (4*j+52)^2 = 16*j^2 + 416*j + 2704 by grind] at p
    omega
  · have := narrow (j:=j) hn (by omega)
    rw [show (4*j+2+2*1)^2 = 16*j^2 + 32*j + 16 by grind]
    omega

/-- Choose the requested reciprocal accuracy before seeing the row. -/
theorem date {n c B C j r : Nat} (hn : 4096 ≤ n) (s : Schedule c B C)
    (h : Band n c B C j) (hr : 1 ≤ r) (paid : 26*r^2 ≤ n) :
    r < j ∧ r*j < n ∧ 2*r*j^2 ≤ r*c*n+n ∧ r*c*n ≤ 2*r*j^2+n := by
  have big : r < j := by
    by_cases p : j ≤ r
    · have a := Nat.pow_le_pow_left p 2
      have b := Nat.mul_le_mul_left r hr
      rw [← Nat.pow_two] at b
      have e := h.2
      rw [show 2*(j+1)^2 = 2*j^2 + 4*j + 2 by grind] at e
      rcases s with ⟨rfl,rfl,_⟩ | ⟨rfl,rfl,rfl⟩ <;> omega
    · omega
  obtain ⟨p,u,w⟩ := width hn s h
  let a := 4*j+2+2*C
  have lim : r*a ≤ n := by
    have b := Nat.mul_le_mul p paid
    rw [show (4*j+2+2*C)^2 * (26*r^2) = 26*(r*a)^2 by unfold a; grind,
      show 26*n*n = 26*n^2 by grind] at b
    by_cases z : r*a ≤ n
    · exact z
    have := Nat.pow_le_pow_left (show n+1 ≤ r*a by omega) 2
    rw [show (n+1)^2 = n^2 + 2*n + 1 by grind] at this
    omega
  have close := Nat.mul_le_mul_left r (show j+1 ≤ a by unfold a; omega)
  have m := Nat.mul_le_mul_left r (Nat.le_of_lt u)
  have l := Nat.mul_le_mul_left r w
  unfold a at *
  simp only [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_one] at *
  rw [Nat.mul_comm r 2] at m l lim close
  omega

def Within (n c j : Nat) :=
  24*j^2 ≤ 12*c*n+n ∧ 12*c*n ≤ 24*j^2+n

theorem twelfth {n c B C j : Nat} {D Q : Nat → Rat} (hn : 4096 ≤ n)
    (s : Schedule c B C) (h : Envelope n) (r : Drops n c B C D Q)
    (w : Wins n Q j) : Within n c j := by
  have hc : 1 ≤ c ∧ c ≤ 3 := by unfold Schedule at s; omega
  have b := band (by omega) hc h r w
  exact (date (r:=12) hn s b (by decide) (by omega)).2.2


-- The sign of the next increment less the previous one. The factor four
-- in this polynomial clears the quarter in (m-1/2)^2.
def bend (m x : Rat) := (m-2*x)*((2*m-1)^2-4-4*x) + (16*m-8)*x

private theorem ends {m : Rat} (h : 100 ≤ m) :
    0 < bend m 1 ∧ bend m ((m-2)^2) < 0 := by
  have h1 : 0 ≤ m-100 := by grind
  have h2 := Rat.mul_nonneg h1 h1
  have h3 := Rat.mul_nonneg h1 h2
  unfold bend
  grind

private theorem convex {m x y z : Rat} (xy : x ≤ y) (yz : y ≤ z)
    (hx : bend m x ≤ 0) (hz : bend m z ≤ 0) : bend m y ≤ 0 := by
  by_cases p : x = z
  · rw [show y = z by grind]; exact hz
  have a : 0 ≤ z-y := by grind
  have b : 0 ≤ y-x := by grind
  have c : 0 < z-x := by grind
  have := Rat.mul_le_mul_of_nonneg_left hx a
  have := Rat.mul_le_mul_of_nonneg_left hz b
  have := Rat.mul_nonneg (Rat.mul_nonneg a b) (Rat.le_of_lt c)
  apply Rat.le_of_mul_le_mul_left _ c
  unfold bend at *
  grind

private theorem factors {m i a b : Rat} (hm : 100 ≤ m) (hi : 1 ≤ i) (top : i+2 ≤ m)
    (pa : 0 < a) (eq : (m+i)*b=(m-i)*a) :
    let u := a * (d m i - d m (i-1))
    let w := b * (d m (i+1) - d m i)
    0 < u ∧ (u < w ↔ 0 < bend m (i^2)) := by
  obtain ⟨z,f,g,_⟩ := base (m:=m) (by grind) (show 0 ≤ i by grind) (by grind)
  obtain ⟨l,p,_⟩ := base (m:=m) (by grind) (show 0 ≤ i-1 by grind) (by grind)
  obtain ⟨r,q,_⟩ := base (m:=m) (by grind) (show 0 ≤ i+1 by grind) (by grind)
  have left : (d m i-d m (i-1))*den m (i-1) = (8*i-4)*d m i := by
    unfold den at *
    grind
  have right : (d m (i+1)-d m i)*den m (i+1) = (8*i+4)*d m i := by
    unfold den at *
    grind
  have pi : 0 < d m i := by grind
  have pl : 0 < den m (i-1) := by grind
  have pr : 0 < den m (i+1) := by grind
  have ps : 0 < m+i := by grind
  have a1 : 0 < d m i-d m (i-1) :=
    Rat.lt_of_mul_lt_mul_right (by
      have := Rat.mul_pos (show 0 < 8*i-4 by grind) pi
      grind) (Rat.le_of_lt pl)
  refine ⟨Rat.mul_pos pa a1, ?_⟩
  have h : (b*(d m (i+1)-d m i) - a*(d m i-d m (i-1))) *
      ((m+i)*den m (i-1)*den m (i+1)) = (8*a*d m i)*bend m (i^2) := by
    have e := congrArg (fun z => z*(8*i+4)*d m i*den m (i-1)) eq
    have e' := congrArg (fun z => z*a*(m+i)*den m (i+1)) left
    have e'' := congrArg (fun z => z*b*(m+i)*den m (i-1)) right
    unfold den bend at *
    grind
  have big := Rat.mul_pos (Rat.mul_pos ps pl) pr
  have small := Rat.mul_pos (Rat.mul_pos (show (0:Rat) < 8 by decide) pa) pi
  constructor
  · intro u
    have := Rat.mul_pos (show 0 < b*(d m (i+1)-d m i)-a*(d m i-d m (i-1)) by grind) big
    exact Rat.lt_of_mul_lt_mul_left (by grind) (Rat.le_of_lt small)
  · intro u
    have := Rat.mul_pos small u
    have : 0 < b*(d m (i+1)-d m i)-a*(d m i-d m (i-1)) :=
      Rat.lt_of_mul_lt_mul_right (by grind) (Rat.le_of_lt big)
    grind


private theorem direction {n : Nat} (hn : 100 ≤ n) (i : Nat)
    (hi : 1 ≤ i) (stop : i+2 ≤ n) :
    0 < delta n i ∧ (delta n i < delta n (i+1) ↔ 0 < bend n ((i:Rat)^2)) := by
  cases i with
  | zero => omega
  | succ i =>
    have m : 100 ≤ (n:Rat) := by simpa using stamp n 100 hn
    have top : (i:Rat)+1+1+1 ≤ n := by simpa using stamp n (i+1+1+1) stop
    have u := factors m (show 1 ≤ (i:Rat)+1 by grind) (by grind)
      (pos (m:=(n:Rat)) (by grind) i (by grind)) (step (by grind) i)
    simpa [delta, show (i:Rat)+1-1=i by grind] using u

private theorem least {P : Nat → Prop} (e : ∃ i, P i) :
    ∃ i, P i ∧ ∀ j, j < i → ¬P j := by
  obtain ⟨i,h⟩ := e
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases q : ∃ j, j < i ∧ P j
    · obtain ⟨j,hj,v⟩ := q
      exact ih j hj v
    · exact ⟨i,h,fun j hj v => q ⟨j,hj,v⟩⟩

/-- No assumption on the shape of the increments is needed for this grid. -/
theorem turns {n : Nat} (hn : 100 ≤ n) : Turns (n-1) (delta n) := by
  have m : 100 ≤ (n:Rat) := by simpa using stamp n 100 hn
  have e := ends m
  have a := direction hn 1 (by omega) (by omega)
  have first : delta n 1 < delta n 2 := a.2.mpr (by simpa [show (1:Rat)^2 = 1 by decide] using e.1)
  have last : (↑(n-2) : Rat) = (n:Rat)-2 := by
    have := congrArg (fun i : Nat => (i:Rat)) (show n-2+2=n by omega)
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at this
    grind
  let P (i : Nat) := 1 ≤ i ∧ i+2 ≤ n ∧ delta n (i+1) ≤ delta n i
  have final : P (n-2) := by
    refine ⟨by omega, by omega, Rat.not_lt.mp ?_⟩
    intro h
    have := (direction hn (n-2) (by omega) (by omega)).2.mp h
    rw [last] at this
    grind
  obtain ⟨p,⟨hp,top,fall⟩,prev⟩ := least (P:=P) ⟨_,final⟩
  have two : 2 ≤ p := by
    by_cases v : p = 1
    · subst p; grind
    · omega
  refine ⟨a.1, first, p, two, by omega, ?_, ?_⟩
  · intro i h l
    have := Rat.not_le.mp (show ¬ delta n (i+1) ≤ delta n i from
      fun q => prev i l ⟨h, by omega, q⟩)
    exact Rat.le_of_lt this
  · intro i h l
    have neg : bend n ((p:Rat)^2) ≤ 0 :=
      Rat.not_lt.mp (fun r => (Rat.not_lt.mpr fall) ((direction hn p hp top).2.mpr r))
    have u := sq (stamp i p h) Rat.natCast_nonneg
    have w := sq (stamp (n-2) i (by omega)) Rat.natCast_nonneg
    rw [last] at w
    have low := convex u w neg (Rat.le_of_lt e.2)
    exact Rat.not_lt.mp (fun r => (Rat.not_lt.mpr low)
      ((direction hn i (by omega) (by omega)).2.mp r))

def Safe (Q : Nat → Nat → Rat) (c n : Nat) :=
  ∀ j, Wins n (Q n) j → Within n c j

/-- A last failing winner, the later finite rows, and the uniform
estimates play different roles. No exclusion before the failure is needed. -/
theorem sharp {c B C last bad : Nat} {D Q : Nat → Nat → Rat}
    (s : Schedule c B C)
    (endpoint : ∀ n, 4096 ≤ n → 0 < error n (n-1) ∧ error n (n-1) < delta n (n-1))
    (drops : ∀ n, 4096 ≤ n → Drops n c B C (D n) (Q n))
    (winner : Wins last (Q last) bad) (failure : ¬ Within last c bad)
    (checked : ∀ n, last < n → n < 4096 → Safe Q c n) (start : Nat) :
    (∀ n, start ≤ n → Safe Q c n) ↔ last < start := by
  constructor
  · intro h
    by_cases p : start ≤ last
    · exact False.elim (failure (h last p _ winner))
    · omega
  · intro p n hn
    by_cases small : n < 4096
    · exact checked n (by omega) small
    · have u : 4096 ≤ n := by omega
      exact fun _ w => twelfth u s ⟨turns (by omega), endpoint n u⟩ (drops n u) w

theorem witnesses :
    ¬ Within 966 1 21 ∧ Within 967 1 22 ∧
    ¬ Within 1969 1 30 ∧ Within 1970 1 31 ∧
    ¬ Within 3266 3 69 ∧ Within 3267 3 70 := by
  unfold Within
  omega


-- y represents twice the squared index, keeping the coefficients integral.
def tail4 (m y : Rat) :=
  ((3*y+1)*m-y*(y+2))*((2*m-1)^2-4-2*y) + 4*(2*m*y*(y+2)-3*y^2-y)

private theorem fallEnds {m : Rat} (h : 100 ≤ m) :
    bend m ((m+4)/2) < 0 ∧ tail4 m (3*m+8) < 0 ∧ tail4 m (2*(m-2)^2) < 0 := by
  have h1 : 0 ≤ m-100 := by grind
  have h2 := Rat.mul_nonneg h1 h1
  have h3 := Rat.mul_nonneg h1 h2
  have h4 := Rat.mul_nonneg h1 h3
  have h5 := Rat.mul_nonneg h1 h4
  have e := Rat.div_mul_cancel (a:=m+4) (b:=2) (by decide)
  unfold bend tail4
  grind

private theorem quarticRange {m x y z : Rat} (hm : 100 ≤ m)
    (hp : 0 < x) (xy : x ≤ y) (yz : y ≤ z)
    (hx : tail4 m x ≤ 0) (hz : tail4 m z ≤ 0) : tail4 m y ≤ 0 := by
  by_cases p : x = z
  · rw [show y = z by grind]; exact hz
  have a : 0 ≤ z-y := by grind
  have b : 0 ≤ y-x := by grind
  have c : 0 < z-x := by grind
  have yp : 0 < y := by grind
  have zp : 0 < z := by grind
  have w := Rat.mul_pos (Rat.mul_pos hp zp) c
  have g : 0 ≤ 2*x*y*z + m*((2*m-1)^2-4) := by
    have := Rat.mul_pos (Rat.mul_pos hp yp) zp
    have := Rat.mul_pos (show 0 < m by grind)
      (show 0 < (2*m-1)^2-4 by
        have := Rat.mul_pos (show 0 < m-99 by grind) (show 0 < m by grind)
        grind)
    grind
  have := Rat.mul_le_mul_of_nonneg_left hx
    (Rat.mul_nonneg (Rat.le_of_lt (Rat.mul_pos zp yp)) a)
  have := Rat.mul_le_mul_of_nonneg_left hz
    (Rat.mul_nonneg (Rat.le_of_lt (Rat.mul_pos hp yp)) b)
  have := Rat.mul_nonneg (Rat.mul_nonneg (Rat.mul_nonneg a b) (Rat.le_of_lt c)) g
  apply Rat.le_of_mul_le_mul_left _ w
  unfold tail4 at *
  grind
private theorem cancelFar {m k x y : Rat} (hm : 100 ≤ m) (hk : 1 ≤ k) (hk' : k+2 ≤ m)
    (z : x*den m (k-1) ≤ y*den m (k+1)) :
    x*d m (k+1) ≤ y*d m (k-1) := by
  obtain ⟨l,p,_⟩ := base (m:=m) (by grind) (show 0 ≤ k-1 by grind) (by grind)
  obtain ⟨r,q,_⟩ := base (m:=m) (by grind) (show 0 ≤ k+1 by grind) (by grind)
  have g := Rat.mul_pos (show 0 < den m (k-1) by grind) (show 0 < den m (k+1) by grind)
  have s := Rat.mul_nonneg (show 0 ≤ 2*m-1 by grind) (show 0 ≤ 2*m-1 by grind)
  have := Rat.mul_le_mul_of_nonneg_left z s
  have := congrArg (fun u => y*u*den m (k+1)) p
  have := congrArg (fun u => x*u*den m (k-1)) q
  exact Rat.le_of_mul_le_mul_right (by grind) g

theorem powers {m k : Rat} (hm : 100 ≤ m) (hk : 1 ≤ k) (hk' : k+2 ≤ m) :
    (2*k^2 ≤ m → (m+k)*(2*k-1) ≤ (m-k)*(2*k+1)) ∧
    (m+4 ≤ 2*k^2 → (m-k)*(2*k+1)*d m (k+1) ≤ (m+k)*(2*k-1)*d m (k-1)) ∧
    (2*k^2+2 ≤ 3*m → (m+k)*(k^4-(k-1)^4) ≤ (m-k)*((k+1)^4-k^4)) ∧
    (3*m+8 ≤ 2*k^2 → (m-k)*((k+1)^4-k^4)*d m (k+1) ≤
      (m+k)*(k^4-(k-1)^4)*d m (k-1)) := by
  obtain ⟨q,a,b⟩ := fallEnds hm
  have z := sq (show k ≤ m-2 by grind) (by grind)
  refine ⟨by grind, ?_, ?_, ?_⟩
  · intro h
    have e := Rat.div_mul_cancel (a:=m+4) (b:=2) (by decide)
    have t := convex (show (m+4)/2 ≤ k^2 by grind) z
      (Rat.le_of_lt q) (Rat.le_of_lt (ends hm).2)
    apply cancelFar hm hk hk'
    unfold bend den at *
    grind
  · intro h
    have := Rat.mul_nonneg (Rat.mul_nonneg (show 0 ≤ k by grind) (show 0 ≤ k by grind))
      (show 0 ≤ 3*m-2*k^2-2 by grind)
    grind
  · intro h
    have t := quarticRange hm (by grind) h (show 2*k^2 ≤ 2*(m-2)^2 by grind)
      (Rat.le_of_lt a) (Rat.le_of_lt b)
    apply cancelFar hm hk hk'
    unfold tail4 den at *
    grind

def damping (m x : Rat) := m^2 + 25*x^2
def runge (m x : Rat) := (2*x+1)/(damping m x * damping m (x+1))

private theorem damped {m x : Rat} (hm : 100 ≤ m) (hx : 0 ≤ x) :
    0 < damping m x := by
  have := Rat.mul_pos (show 0 < m by grind) (show 0 < m by grind)
  have := Rat.mul_nonneg hx hx
  unfold damping
  grind

private theorem weighted {x y a b u w : Rat} (pa : 0 < a) (pb : 0 < b)
    (h : x*u*b ≤ y*w*a) : x*(u/a) ≤ y*(w/b) := by
  have := congrArg (fun q => x*q*b) (Rat.div_mul_cancel (a:=u) (b:=a) (by grind))
  have := congrArg (fun q => y*q*a) (Rat.div_mul_cancel (a:=w) (b:=b) (by grind))
  exact Rat.le_of_mul_le_mul_right (by grind) (Rat.mul_pos pa pb)

theorem fraction {m k : Rat} (hm : 100 ≤ m) (hk : 1 ≤ k) (hk' : k+2 ≤ m) :
    (2*k^2+50 ≤ m → (m+k)*runge m (k-1) ≤ (m-k)*runge m k) ∧
    (m+4 ≤ 2*k^2 → (m-k)*runge m k*d m (k+1) ≤
       (m+k)*runge m (k-1)*d m (k-1)) := by
  have x := damped hm (show 0 ≤ k-1 by grind)
  have y := damped hm (show 0 ≤ k by grind)
  have z := damped hm (show 0 ≤ k+1 by grind)
  unfold runge
  rw [show k-1+1=k by grind]
  constructor
  · intro h
    apply weighted (Rat.mul_pos x y) (Rat.mul_pos y z)
    have l : (m+k)*(2*(k-1)+1)*damping m (k+1) ≤ (m-k)*(2*k+1)*damping m (k-1) := by
      have a := Rat.mul_nonneg (show 0 ≤ m-2*k^2-50 by grind)
        (Rat.le_of_lt (damped hm (show 0 ≤ k by grind)))
      have b := Rat.mul_nonneg (show 0 ≤ m-2*k^2 by grind) (show 0 ≤ m by grind)
      have c := Rat.mul_nonneg (show 0 ≤ k by grind) (show 0 ≤ k by grind)
      unfold damping at *
      grind
    have := Rat.mul_le_mul_of_nonneg_right l (Rat.le_of_lt y)
    grind
  · intro h
    have a := (powers hm hk hk').2.1 h
    have b := (base (m:=m) (by grind) (show 0 ≤ k-1 by grind) (by grind)).2.2.1
    have s : damping m (k-1) ≤ damping m (k+1) := by unfold damping; grind
    have p := Rat.mul_pos (Rat.mul_pos (show 0 < m+k by grind) (show 0 < 2*k-1 by grind))
      (show 0 < d m (k-1) by grind)
    have l := Rat.mul_le_mul_of_nonneg_right a (Rat.le_of_lt x)
    have u := Rat.mul_le_mul_of_nonneg_left s (Rat.le_of_lt p)
    have v := Rat.mul_le_mul_of_nonneg_right (Rat.le_trans l u) (Rat.le_of_lt y)
    have w := weighted (x:=(m-k)*d m (k+1)) (y:=(m+k)*d m (k-1))
      (u:=2*k+1) (w:=2*(k-1)+1) (Rat.mul_pos y z) (Rat.mul_pos x y) (by grind)
    grind

/-- The three ordinary drops, with the positive rescalings in the proof. -/
inductive Sheet where
  | quadratic
  | runge
  | quartic

namespace Sheet

def c : Sheet → Nat | quartic => 3 | _ => 1
def B : Sheet → Nat | quartic => 4 | _ => 2
def C : Sheet → Nat | quadratic => 0 | runge => 25 | quartic => 1

def drop (s : Sheet) (n i : Nat) : Rat :=
  let x : Rat := i
  match s with
  | quadratic => 2*x+1
  | runge => ExactCuts.runge n x
  | quartic => (x+1)^4-x^4

theorem schedule (s : Sheet) : Schedule s.c s.B s.C := by
  cases s <;> simp [Schedule, c, B, C]

private theorem positive (s : Sheet) {n : Nat} (hn : 100 ≤ n) (i : Nat) :
    0 < s.drop n i := by
  have m : 100 ≤ (n:Rat) := by simpa using stamp n 100 hn
  cases s with
  | quadratic => simp [drop]; grind
  | runge =>
    simp only [drop, ExactCuts.runge]
    have p := Rat.mul_pos (damped m (Rat.natCast_nonneg (a:=i)))
      (damped m (show 0 ≤ (i:Rat)+1 by grind))
    have z := Rat.div_mul_cancel (a:=2*(i:Rat)+1) (Rat.ne_of_gt p)
    exact Rat.lt_of_mul_lt_mul_right (by grind) (Rat.le_of_lt p)
  | quartic =>
    have z := Rat.natCast_nonneg (a:=i)
    have p := Rat.mul_nonneg z z
    have := Rat.mul_nonneg z p
    simp only [drop]
    grind

private theorem criteria (s : Sheet) {n : Nat} (hn : 100 ≤ n)
    (i : Nat) (hi : i+3 ≤ n) :
    (2*(i+1)^2 + 2*s.C ≤ s.c*n →
      ((n:Rat)+(i+1:Rat))*s.drop n i ≤ ((n:Rat)-(i+1:Rat))*s.drop n (i+1)) ∧
    (s.c*n + 2*s.B ≤ 2*(i+1)^2 →
      ((n:Rat)-(i+1:Rat))*s.drop n (i+1)*d n (i+2:Nat) ≤
        ((n:Rat)+(i+1:Rat))*s.drop n i*d n i) := by
  have m : 100 ≤ (n:Rat) := by simpa using stamp n 100 hn
  have hk : 1 ≤ (i:Rat)+1 := by grind
  have e : (i:Rat)+1+2 ≤ n := by simpa using stamp n (i+1+2) hi
  obtain ⟨a,b,p,q⟩ := powers m hk e
  obtain ⟨u,w⟩ := fraction m hk e
  have before (z : 2*(i+1)^2 + 2*s.C ≤ s.c*n) :
      2*(i+1:Rat)^2 + 2*(s.C:Rat) ≤ (s.c:Rat)*n := by
    simpa [Rat.natCast_pow] using Rat.natCast_le_natCast.mpr z
  have after (z : s.c*n + 2*s.B ≤ 2*(i+1)^2) :
      (s.c:Rat)*n + 2*(s.B:Rat) ≤ 2*(i+1:Rat)^2 := by
    simpa [Rat.natCast_pow] using Rat.natCast_le_natCast.mpr z
  rw [show (i:Rat)+1-1=i by grind] at p q u w b
  have g : (↑(i+2):Rat) = (i:Rat)+1+1 := by simp; grind
  cases s <;> simp only [c,C,B,drop,Rat.natCast_ofNat, Rat.natCast_add] at * <;> grind

theorem drops (s : Sheet) {n : Nat} {Q : Nat → Rat} (hn : 100 ≤ n)
    (ordinary : ∀ i, i+2 ≤ n → Q i = (v n i).abs * s.drop n i)
    (ends : Q (n-1) < Q (n-3) ∧ Q n < Q (n-3)) :
    Drops n s.c s.B s.C (s.drop n) Q :=
  ⟨ordinary, fun i _ => s.positive hn i, ends,
    fun i hi => (s.criteria hn i hi).1, fun i hi => (s.criteria hn i hi).2⟩

end Sheet

/-- The floor-square-root scan keeps exactly the same set of maximizers,
including equality at a maximum. It suffices to certify the first omitted
index. The first inequality excludes a scan past the end of the row. -/
theorem pruned {n cap j : Nat} {Q : Nat → Rat} (s : Sheet) (hn : 100 ≤ n)
    (endpoint : 0 < error n (n-1) ∧ error n (n-1) < delta n (n-1))
    (ordinary : ∀ i, i+2 ≤ n → Q i = (v n i).abs * s.drop n i)
    (ends : Q (n-1) < Q (n-3) ∧ Q n < Q (n-3))
    (size : cap ≤ n) (omitted : 3*n+8 ≤ 2*(cap+1)^2) :
    Wins cap Q j ↔ Wins n Q j := by
  have inside : ∀ i, Wins n Q i → i ≤ cap := by
    intro i w
    have hc : 1 ≤ s.c ∧ s.c ≤ 3 := by cases s <;> simp [Sheet.c]
    have p := (band hn hc ⟨turns hn, endpoint⟩ (s.drops hn ordinary ends) w).1
    have k := Nat.mul_le_mul_right n hc.2
    have b : s.B ≤ 4 := by cases s <;> simp [Sheet.B]
    by_cases h : i ≤ cap
    · exact h
    · have := Nat.pow_le_pow_left (show cap+1 ≤ i by omega) 2
      omega
  constructor
  · intro w
    obtain ⟨a,ha⟩ := existsWinner n Q
    exact ⟨Nat.le_trans w.1 size, fun i hi =>
      Rat.le_trans (ha.2 i hi) (w.2 a (inside a ha))⟩
  · intro w
    exact ⟨inside j w, fun i hi => w.2 i (Nat.le_trans hi size)⟩

end Client.ExactCuts
