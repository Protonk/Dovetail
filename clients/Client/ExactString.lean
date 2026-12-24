import Dovetail.Commission

namespace Client.ExactString
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem root (a b r D : R)
    (h : r^2=D) :
    (1-r)*(a+b*r)=(a - b*D)+(b - a)*r := by grind

theorem pins (L : R)
    (h : 729≤L ∧ L≤904) :
    74^2*L<81*256^2 ∧ 81*256^2<128^2*L := by grind

theorem side (x y : Int)
    (h : x^2=y^2 ∧ ((x≤0 ∧ y≤0) ∨ (0≤x ∧ 0≤y))) :
    x=y := by
  have : (x-y)*(x+y)=0 := by grind
  rcases Int.mul_eq_zero.mp this with h | h <;> omega

theorem diagonal (d x : R)
    (h : 0<d ∧ 8*d^2=1 ∧ (x≤d ∨ 4*x≤1)) :
    1-2*d≤1-2*x := by
  have d1 : 1 ≤ 4*d := by
    by_cases k : 4*d < 1
    · have := OrderedRing.mul_pos (show 0<1-4*d by grind) (show 0<1+4*d by grind)
      grind
    · grind
  grind


private theorem squares (x y : R) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    x ≤ y ↔ x^2 ≤ y^2 := by
  constructor
  · intro h
    have := OrderedRing.mul_nonneg (show 0 ≤ y-x by grind) (show 0 ≤ y+x by grind)
    grind
  · intro h
    by_cases p : y < x
    · have := OrderedRing.mul_pos (show 0 < x-y by grind) (show 0 < x+y by grind)
      grind
    · grind

/-- U with the constant at index zero. -/
def term (x : R) : Nat → R
  | 0 => 1
  | 1 => 2*x
  | k+2 => 2*x*term x (k+1) - term x k

/-- The two coefficients in 1 and r. No irrationality premise. -/
def coefficients (D : R) : Nat → R × R
  | 0 => (1,0)
  | 1 => (2,-2)
  | k+2 =>
    let (a,b) := coefficients D k
    let (c,e) := coefficients D (k+1)
    (2*(c-D*e)-a, 2*(e-c)-b)

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem evaluate {r D : R} (h : r^2 = D) (k : Nat) :
    (coefficients D k).1 + (coefficients D k).2*r = term (1-r) k := by
  induction k using Nat.strongRecOn with
  | ind k ih =>
    match k with
    | 0 => simp only [coefficients, term]; grind
    | 1 => simp only [coefficients, term]; grind
    | k+2 =>
      rw [coefficients, term, ← ih k (by omega), ← ih (k+1) (by omega)]
      simp only
      grind

variable [DecidableEq R] [DecidableLE R] [DecidableLT R]

def nonpositive (a b D : R) : Bool :=
  if b = 0 ∨ D = 0 then decide (a ≤ 0)
  else if 0 < b then decide (a ≤ 0 ∧ D*b*b ≤ a*a)
  else decide (a ≤ 0 ∨ a*a ≤ D*b*b)

theorem sign (a b D r : R) (hr : 0 ≤ r) (e : r^2 = D) :
    nonpositive a b D = true ↔ a+b*r ≤ 0 := by
  unfold nonpositive
  split
  next h =>
    have z : b = 0 ∨ r = 0 := by
      by_cases p : 0 < r
      · have := OrderedRing.mul_pos p p
        grind
      · grind
    have : a+b*r = a := by rcases z with u|u <;> rw [u] <;> grind
    rw [this, decide_eq_true_eq]
  next =>
    split
    next hb =>
      have u := OrderedRing.mul_nonneg (show 0 ≤ b by grind) hr
      by_cases ha : a ≤ 0
      · have z := squares (b*r) (-a) u (by grind)
        rw [show (b*r)^2 = D*b*b by grind, show (-a)^2 = a*a by grind] at z
        rw [decide_eq_true_eq, ← z]
        grind
      · simp only [decide_eq_true_eq]
        grind
    next hb =>
      have u := OrderedRing.mul_nonneg (show 0 ≤ -b by grind) hr
      by_cases ha : a ≤ 0
      · simp only [decide_eq_true_eq]
        grind
      · have z := squares a (-b*r) (by grind) u
        rw [show (-b*r)^2 = D*b*b by grind, show a^2 = a*a by grind] at z
        rw [decide_eq_true_eq, ← z]
        grind

def scan (n : Nat) (D : R) : Bool :=
  if 1 ≤ D then true
  else if D = 0 then false
  else (List.range (n-1)).any fun i =>
    let p := coefficients D (i+1)
    nonpositive p.1 p.2 D

theorem loop {n : Nat} {D r : R} (hr : 0 ≤ r) (e : r^2 = D) (h : 0 < D ∧ D < 1) :
    scan n D = true ↔ ∃ k, 2 ≤ k ∧ k ≤ n ∧ term (1-r) (k-1) ≤ 0 := by
  have a : ¬1 ≤ D := by grind
  have b : D ≠ 0 := by grind
  simp only [scan, if_neg a, if_neg b, List.any_eq_true, List.mem_range,
    sign _ _ D r hr e, evaluate e]
  constructor
  · rintro ⟨i,hi,w⟩
    exact ⟨i+2, by omega, by omega, w⟩
  · rintro ⟨k,hk,ku,w⟩
    refine ⟨k-2, by omega, ?_⟩
    rw [show k-2+1=k-1 by omega]
    exact w

/-- Here c = cos(π/n) and the geometric input is the first crossing
property for U. Outside (0,1) no trigonometric comparison is required. -/
theorem threshold {n : Nat} {D r c : R} (hr : 0 ≤ r) (e : r^2 = D)
    (hc : 0 ≤ c ∧ c < 1)
    (crossing : 0 < r → r < 1 →
      ((∃ k, 2 ≤ k ∧ k ≤ n ∧ term (1-r) (k-1) ≤ 0) ↔ 1-r ≤ c)) :
    scan n D = true ↔ 1-r ≤ c := by
  have high := squares 1 r (by grind) hr
  have low := squares r 0 hr (by grind)
  rw [e, show (1:R)^2 = 1 by grind] at high
  rw [e, show (0:R)^2 = 0 by grind] at low
  by_cases a : 1 ≤ D
  · rw [scan, if_pos a]
    grind
  by_cases b : D = 0
  · rw [scan, if_neg a, if_pos b]
    grind
  have p : 0 < D := by have := OrderedRing.sq_nonneg (a:=r); grind
  rw [loop hr e ⟨p,by grind⟩]
  exact crossing (by grind) (by grind)

/-- Put w=mR. The radicand only has to be formed if s ≥ H.
The actual roll length is compared after squaring. -/
theorem length_test {n : Nat} {D r c w H s : R} (hs : 0 ≤ s) (hH : 0 < H)
    (hw : 0 < w) (hc : 0 ≤ c ∧ c < 1)
    (radicand : H ≤ s → 0 ≤ r ∧ r^2 = D ∧ w^2 * D = s^2-H^2)
    (crossing : 0 < r → r < 1 →
      ((∃ k, 2 ≤ k ∧ k ≤ n ∧ term (1-r) (k-1) ≤ 0) ↔ 1-r ≤ c)) :
    (decide (H ≤ s) && scan n D) = true ↔ H^2+(w*(1-c))^2 ≤ s^2 := by
  rw [Bool.and_eq_true, decide_eq_true_eq]
  by_cases h : H ≤ s
  · obtain ⟨p,e,f⟩ := radicand h
    rw [threshold p e hc crossing]
    have u := squares (w*(1-c)) (w*r)
      (OrderedRing.mul_nonneg (by grind) (by grind)) (OrderedRing.mul_nonneg (by grind) p)
    rw [show (w*r)^2 = s^2-H^2 by grind] at u
    have q : w*(1-c) ≤ w*r ↔ 1-r ≤ c := by
      constructor
      · intro z
        by_cases t : 1-r ≤ c
        · exact t
        · have := OrderedRing.mul_pos hw (show 0 < 1-c-r by grind)
          grind
      · intro z
        have := OrderedRing.mul_nonneg (show 0 ≤ w by grind) (show 0 ≤ r-(1-c) by grind)
        grind
    grind
  · have := squares H s (by grind) hs
    have := OrderedRing.sq_nonneg (a:=w*(1-c))
    grind

/-- The half-index used by Python. The strict side gives the smaller
even strip when the desired point lies exactly halfway between two. -/
def station (m j : Nat) := (128*j^2 + m-1)/(2*m)

theorem station_iff {m j s : Nat} (hm : 0 < m) :
    station m j = s ↔ m*(2*s) < 128*j^2+m ∧ 128*j^2 ≤ m*(2*s)+m := by
  unfold station
  rw [Nat.div_eq_iff (by omega), show s*(2*m) = m*(2*s) by grind]
  omega

theorem earlier : station 128 1 = 0 ∧ station 128 1 ≠ 1 := by decide

end Client.ExactString
