import Dovetail.CutPeak

/-! A finite modulus for all maximizers, with no choice of tie breaker.
The constants pay for both end gaps even though no late winner is there. -/
namespace Dovetail.CutPeak

def Close (n : Nat) (Q : Nat → Rat) : Prop :=
  ∀ i, i ≤ n →
    (n:Rat)*(B n i - Q i) ≤ 1500*(2*i+1:Rat) ∧
    (n:Rat)*(Q i - B n i) ≤ 1500*(2*i+1:Rat)

structure Scale (m k : Rat) : Prop where
  big : 10000 ≤ k
  lower : 4*k^2 ≤ m
  upper : m ≤ 5*k^2

theorem scale (n : Nat) (hn : 400000000 ≤ n) :
    Scale n (n/4).sqrt := by
  let k := (n/4).sqrt
  have le : 4*(k*k) ≤ n := by
    have h : k*k ≤ n/4 := Nat.sqrt_le _
    omega
  have lt : n < 4*((k+1)*(k+1)) := by
    have h : n/4 < (k+1)*(k+1) := Nat.lt_succ_sqrt _
    omega
  have big : 10000 ≤ k := by
    apply Classical.byContradiction
    intro h
    have b : k+1 ≤ 10000 := by omega
    have := Nat.mul_le_mul b b
    omega
  have g : (10000:Rat) ≤ k := by simpa using stamp k 10000 big
  have l := stamp n _ le
  have u := stamp _ _ (Nat.le_of_lt lt)
  simp only [Rat.natCast_mul, Rat.natCast_add, Rat.natCast_ofNat] at l u
  have := Rat.mul_nonneg (show 0 ≤ (k:Rat)-10000 by grind) (Rat.natCast_nonneg (a:=k))
  change Scale n k
  constructor <;> grind

theorem Scale.room {m k : Rat} (s : Scale m k) : 10000*k ≤ m := by
  have := Rat.mul_nonneg (show 0 ≤ k-10000 by have := s.big; grind)
    (show 0 ≤ k by have := s.big; grind)
  have := s.lower
  have := s.big
  grind

theorem trial {n k : Nat} {Q : Nat → Rat} (s : Scale n k) (q : Close n Q) :
    k ≤ n ∧ (k:Rat) ≤ Q k := by
  have r := s.room
  have h := s.big
  have l := s.lower
  have kn : (k:Rat) ≤ n := by grind
  have hk := Rat.natCast_le_natCast.mp kn
  have b := (bounds (m:=n) (by grind) k kn).loss
  have high : 2 ≤ 3*t n k := Rat.le_of_mul_le_mul_left (by grind) (show (0:Rat) < n by grind)
  have w := Rat.mul_le_mul_of_nonneg_right high (show 0 ≤ (2*k+1:Rat) by grind)
  have w' : 4*(k:Rat) ≤ 3*B n k := by unfold B; grind
  have approx := (q k hk).1
  have u := Rat.mul_le_mul_of_nonneg_left w' (Rat.natCast_nonneg (a:=n))
  have cost := Rat.mul_le_mul_of_nonneg_left (show (10000:Rat) ≤ n by grind)
    (Rat.natCast_nonneg (a:=k))
  refine ⟨hk, Rat.le_of_mul_le_mul_left ?_ (show (0:Rat) < n by grind)⟩
  grind

structure Band (m k j a : Rat) : Prop where
  left : k ≤ 6*j
  right : j ≤ 30*k
  mass : 1 ≤ 122*a
  room : j+1 ≤ m

private theorem confine {m k j a : Rat} (s : Scale m k) (g : Bounds m j a)
    (hj : 0 ≤ j) (stop : j ≤ m) (cost : m*(k-(2*j+1)*a) ≤ 1500*(2*j+1)) :
    Band m k j a := by
  have hk := s.big
  have hr := s.room
  have hi := s.upper
  have w : k ≤ 2*((2*j+1)*a) := by
    have mk := Rat.mul_le_mul_of_nonneg_left hk (show 0 ≤ m by grind)
    exact Rat.le_of_mul_le_mul_left (by grind) (show 0 < m by grind)
  have a0 := g.nonneg
  have a1 := g.unit
  have cap := Rat.mul_le_mul_of_nonneg_left a1 (show 0 ≤ 2*j+1 by grind)
  have left : k ≤ 6*j := by grind
  have ma := Rat.mul_nonneg (show 0 ≤ m by grind) a0
  have sec := g.second
  have ja := Rat.mul_le_mul_of_nonneg_right (show j ≤ j^2 by
    have := Rat.mul_nonneg hj (show 0 ≤ j-1 by grind)
    grind) a0
  have jk := Rat.mul_le_mul_of_nonneg_left w hj
  have right : j ≤ 30*k := Rat.le_of_mul_le_mul_right (by grind) (show 0 < k by grind)
  have mx := Rat.mul_le_mul_of_nonneg_right (show 2*(2*j+1) ≤ 122*k by grind) a0
  have mass : 1 ≤ 122*a := Rat.le_of_mul_le_mul_left (by grind) (show 0 < k by grind)
  exact ⟨left, right, mass, by grind⟩

theorem band {n k j : Nat} {Q : Nat → Rat} (s : Scale n k) (q : Close n Q)
    (w : Wins n Q j) : Band n k j (t n j) := by
  obtain ⟨hk,b⟩ := trial s q
  have imp := Rat.mul_le_mul_of_nonneg_left (Rat.le_trans b (w.2 k hk))
    (Rat.natCast_nonneg (a:=n))
  have cost := (q j w.1).2
  unfold B at cost
  have := s.room
  have := s.big
  have stop := stamp n j w.1
  exact confine s (bounds (by grind) j stop) Rat.natCast_nonneg stop (by grind)

theorem rival {n j : Nat} {Q : Nat → Rat} (q : Close n Q) (w : Wins n Q j)
    (i : Nat) (h : i ≤ n) :
    (n:Rat)*(B n i - B n j) ≤ 3000*((i:Rat)+j+1) := by
  have := (q i h).1
  have := (q j w.1).2
  have := Rat.mul_le_mul_of_nonneg_left (w.2 i h) (Rat.natCast_nonneg (a:=n))
  grind

/-- Compare to the adjacent index in the direction of the larger proxy.
No actual maximum needs to be unique. -/
private theorem neighbor {m k i a x z : Rat} (s : Scale m k)
    (hi : 0 ≤ i) (endpt : i ≤ m) (mass : 1 ≤ 122*a)
    (reversal : m*x ≤ 186000*k) (id : (m+i)*x = 2*z*a) :
    z ≤ 22692000*k := by
  have := s.big
  have := s.room
  have h := Rat.mul_le_mul_of_nonneg_left reversal (show 0 ≤ m+i by grind)
  have e := Rat.mul_nonneg (show 0 ≤ m-i by grind) (show 0 ≤ k by grind)
  have t := congrArg (fun w => m*w) id
  have cap : z*a ≤ 186000*k := Rat.le_of_mul_le_mul_left (by grind) (show 0 < m by grind)
  by_cases hz : 0 ≤ z
  · have := Rat.mul_le_mul_of_nonneg_left mass hz
    grind
  · grind

theorem window {n k j : Nat} {Q : Nat → Rat} (s : Scale n k) (q : Close n Q)
    (w : Wins n Q j) :
    2*(j:Rat)^2-n ≤ 23000000*(k:Rat) ∧ (n:Rat)-2*(j:Rat)^2 ≤ 23000000*(k:Rat) := by
  have g := s.big
  have r := s.room
  have posn : 0 < (n:Rat) := by grind
  obtain ⟨left,right,mass,room⟩ := band s q w
  constructor
  · cases j with
    | zero => simp; grind
    | succ i =>
      have ij := stamp n _ w.1
      have rv := rival q w i (by have := w.1; omega)
      simp only [Rat.natCast_add, Rat.natCast_ofNat] at ij rv right mass
      have t0 := (bounds posn i (by grind)).nonneg
      have dec := (move posn (by grind) ij t0 (step posn i)).2.1
      have e := slope posn i
      have := neighbor (i:=i+1) (a:=t n i) (x:=B n i - B n (i+1))
        (z:=2*(i+1:Rat)^2-n) s (by grind) ij (by grind) (by grind) (by grind)
      simp only [Rat.natCast_add, Rat.natCast_ofNat]
      grind
  · have ij : j+1 ≤ n := Rat.natCast_le_natCast.mp (by simpa using room)
    have rv := rival q w (j+1) ij
    simp only [Rat.natCast_add, Rat.natCast_ofNat] at rv
    have := neighbor (i:=j+1) s (by grind) room mass (by grind) (slope posn j)
    grind

/-- A bounded number of indices from the reference peak. -/
theorem squared {n j : Nat} {Q : Nat → Rat} (hn : 400000000 ≤ n)
    (q : Close n Q) (w : Wins n Q j) :
    (2*(j:Rat)^2-n)^2 ≤ 11500000^2*(n:Rat) := by
  have s := scale n hn
  obtain ⟨a,b⟩ := window s q w
  have g := Rat.mul_nonneg (show 0 ≤ 23000000*((n/4).sqrt:Rat) - (2*(j:Rat)^2-n) by grind)
    (show 0 ≤ 23000000*((n/4).sqrt:Rat) + (2*(j:Rat)^2-n) by grind)
  have := s.lower
  grind

def threshold (r : Nat) := (11500000*r)^2

/-- One schedule for three tests. Here j is the distance in indices,
j/n the radius, and 2j²/n the magnified distance after folding. -/
theorem three {n j r : Nat} {Q : Nat → Rat} (hr : 1 ≤ r)
    (hn : threshold r ≤ n) (q : Close n Q) (w : Wins n Q j) :
    r < j ∧ r*j < n ∧
    (r:Rat)*(2*(j:Rat)^2-n) ≤ n ∧ (r:Rat)*((n:Rat)-2*(j:Rat)^2) ≤ n := by
  have size : 400000000 ≤ n := by
    have h := Nat.mul_le_mul (Nat.mul_le_mul_left 11500000 hr) (Nat.mul_le_mul_left 11500000 hr)
    unfold threshold at hn
    rw [Nat.pow_two] at hn
    omega
  have s := scale n size
  have b := s.big
  have u := s.upper
  have l := s.lower
  let k := (n/4).sqrt
  have rr : 1 ≤ (r:Rat) := by simpa using stamp _ _ hr
  have th := stamp _ _ hn
  unfold threshold at th
  simp only [Rat.natCast_pow, Rat.natCast_mul, Rat.natCast_ofNat] at th
  have rk : 1000*(r:Rat) < k := by
    apply Classical.byContradiction
    intro h
    have := sq (show (k:Rat) ≤ 1000*r by grind) Rat.natCast_nonneg
    have := sq rr (by decide)
    unfold k at *
    grind
  obtain ⟨left,right,_,_⟩ := band s q w
  have close := squared size q w
  have rj := prod (show 1000*(r:Rat) ≤ k by grind) right (by grind) (by grind)
  have mp := Rat.mul_nonneg (Rat.natCast_nonneg (a:=n)) (Rat.natCast_nonneg (a:=n))
  have sqr := Rat.mul_nonneg (Rat.natCast_nonneg (a:=r)) (Rat.natCast_nonneg (a:=r))
  have cost := Rat.mul_le_mul_of_nonneg_left close sqr
  have total := Rat.mul_le_mul_of_nonneg_right th (Rat.natCast_nonneg (a:=n))
  have early : (r:Rat) < j := by unfold k at rk; grind
  have small : (↑(r*j):Rat) < n := by rw [Rat.natCast_mul]; unfold k at rj; grind
  refine ⟨Rat.natCast_lt_natCast.mp early, Rat.natCast_lt_natCast.mp small, ?_, ?_⟩
  · apply Classical.byContradiction
    intro h
    have g := Rat.mul_pos (show 0 < (r:Rat)*(2*(j:Rat)^2-n)-n by grind)
      (show 0 < (r:Rat)*(2*(j:Rat)^2-n)+n by grind)
    grind
  · apply Classical.byContradiction
    intro h
    have g := Rat.mul_pos (show 0 < (r:Rat)*((n:Rat)-2*(j:Rat)^2)-n by grind)
      (show 0 < (r:Rat)*((n:Rat)-2*(j:Rat)^2)+n by grind)
    grind

end Dovetail.CutPeak
