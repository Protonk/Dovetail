import Dovetail.CutLimit
import Dovetail.CutResponse

/-! All the signed prices have been divided by the same nonzero central
weight. Compare magnitudes. Rescale the Runge rises by m²/25. -/
namespace Client.Runge
open Dovetail.CutPeak

def g (m x : Rat) := m^2 / (m^2+25*x^2)
def gap (m x y : Rat) := (y^2-x^2)*g m x*g m y
def half : Rat := 1/2

def score (n i : Nat) : Rat :=
  let m : Rat := n
  if i = n then probe m (n-1) * gap m (m-half) m
  else (v m i).abs * gap m i (if i+1 = n then m-half else (i+1:Rat))

theorem damp {m : Rat} (hm : 0 < m) (x : Rat) (h : 0 ≤ x) :
    0 ≤ g m x ∧ g m x ≤ 1 ∧ g m x * (m^2+25*x^2) = m^2 := by
  have p := Rat.mul_pos hm hm
  have q := Rat.mul_nonneg h h
  have b : 0 < m^2+25*x^2 := by grind
  have e : g m x * (m^2+25*x^2) = m^2 := Rat.div_mul_cancel (by grind)
  exact ⟨Rat.le_of_mul_le_mul_right (by rw [e]; grind) b,
    Rat.le_of_mul_le_mul_right (by rw [e]; grind) b, e⟩

theorem rise {m x y : Rat} (hm : 0 < m) (hx : 0 ≤ x) (hy : x ≤ y) :
    m^2*(g m x - g m y) = 25*gap m x y := by
  have u := (damp hm x hx).2.2
  have w := (damp hm y (by grind)).2.2
  have := congrArg (fun z => z*g m x) w
  have := congrArg (fun z => z*g m y) u
  unfold gap
  grind

private theorem unitGap {m x y j : Rat} (hm : 0 < m) (hx : 0 ≤ x)
    (hy : x ≤ y) (ht : y^2-x^2 ≤ 2*j+1) :
    0 ≤ gap m x y ∧ gap m x y ≤ 2*j+1 := by
  obtain ⟨p,q,_⟩ := damp hm x hx
  obtain ⟨u,w,_⟩ := damp hm y (by grind)
  have := sq hy hx
  have h : 0 ≤ y^2-x^2 := by grind
  have z := Rat.mul_nonneg h p
  have := Rat.mul_le_mul_of_nonneg_left q h
  have := Rat.mul_le_mul_of_nonneg_left w z
  exact ⟨Rat.mul_nonneg z u, by unfold gap; grind⟩

private theorem loss {m t x c : Rat} (hm : 0 < m) (hx : 0 ≤ x) (ht : 0 ≤ t)
    (cost : x^2*t ≤ c*m) : m*t*(1-g m x) ≤ 25*c := by
  obtain ⟨_,u,w⟩ := damp hm x hx
  have p := Rat.mul_nonneg (Rat.mul_nonneg hx hx) ht
  have := Rat.mul_le_mul_of_nonneg_left u p
  have := congrArg (fun z => t*z) w
  exact Rat.le_of_mul_le_mul_left (by grind) hm

private theorem near {m j a b : Rat} (hm : 8 ≤ m) (hj : 0 ≤ j)
    (bounds : Bounds m j a) (over : m*(b-a) ≤ 1304) (under : m*(a-b) ≤ 1304) :
    m*((2*j+1)*a - b*gap m j (j+1)) ≤ 1500*(2*j+1) ∧
    m*(b*gap m j (j+1) - (2*j+1)*a) ≤ 1500*(2*j+1) := by
  have pos : 0 < m := by grind
  have a0 := bounds.nonneg
  have cap := bounds.unit
  have h := bounds.second
  have mt := Rat.mul_nonneg (show 0 ≤ m by grind) a0
  have e := loss (c:=1) pos hj a0 (by grind)
  have h' := Rat.mul_nonneg (show 0 ≤ j^2-2*j+1 by
    by_cases z : 1 ≤ j
    · have := Rat.mul_nonneg (show 0 ≤ j-1 by grind) (show 0 ≤ j-1 by grind)
      grind
    · have := Rat.mul_nonneg (show 0 ≤ 1-j by grind) (show 0 ≤ 1-j by grind)
      grind) a0
  have f := loss (c:=4) pos (show 0 ≤ j+1 by grind) a0 (by grind)
  obtain ⟨x,X,_⟩ := damp pos j hj
  obtain ⟨y,Y,_⟩ := damp pos (j+1) (by grind)
  have z := Rat.mul_nonneg x y
  have u := prod X Y x (by decide)
  have l := Rat.mul_nonneg mt (Rat.mul_nonneg (show 0 ≤ 1-g m j by grind)
    (show 0 ≤ 1-g m (j+1) by grind))
  have w := Rat.mul_nonneg mt (show 0 ≤ 1-g m j*g m (j+1) by grind)
  have p := Rat.mul_le_mul_of_nonneg_right over z
  have q := Rat.mul_le_mul_of_nonneg_right under z
  have big : m*(b*g m j*g m (j+1)-a) ≤ 1500 := by grind
  have small : m*(a-b*g m j*g m (j+1)) ≤ 1500 := by grind
  have := Rat.mul_le_mul_of_nonneg_right big (show 0 ≤ 2*j+1 by grind)
  have := Rat.mul_le_mul_of_nonneg_right small (show 0 ≤ 2*j+1 by grind)
  unfold gap
  grind

private theorem endGap {m j a b z : Rat} (hm : 8 ≤ m) (far : m ≤ 2*j)
    (bounds : Bounds m j a) (over : m*(b-a) ≤ 1304) (b0 : 0 ≤ b)
    (gaps : 0 ≤ z ∧ z ≤ 2*j+1) :
    m*((2*j+1)*a - b*z) ≤ 1500*(2*j+1) ∧ m*(b*z - (2*j+1)*a) ≤ 1500*(2*j+1) := by
  have h := bounds.second
  have ma := Rat.mul_nonneg (show 0 ≤ m by grind) bounds.nonneg
  have := Rat.mul_le_mul_of_nonneg_right (sq far (by grind)) bounds.nonneg
  have high : m*a ≤ 4 := Rat.le_of_mul_le_mul_left (by grind) (show 0 < m by grind)
  have := Rat.mul_le_mul_of_nonneg_right high (show 0 ≤ 2*j+1 by grind)
  have mb := Rat.mul_nonneg (show 0 ≤ m by grind) b0
  have := Rat.mul_nonneg mb gaps.1
  have := Rat.mul_le_mul_of_nonneg_left gaps.2 mb
  have := Rat.mul_le_mul_of_nonneg_right over (show 0 ≤ 2*j+1 by grind)
  grind

theorem close {n : Nat} (hn : 8 ≤ n) : Close n (score n) := by
  have hm : 8 ≤ (n:Rat) := by simpa using stamp n 8 hn
  have mp : 0 < (n:Rat) := by grind
  have h : 2*half = 1 := by rw [Rat.mul_comm]; exact Rat.div_mul_cancel (by decide)
  intro i hi
  have g := bounds mp i (stamp n i hi)
  unfold B score
  by_cases out : i = n
  · subst i
    simp only [if_true]
    have pred : (↑(n-1):Rat)+1 = n := by
      have := congrArg (fun z : Nat => (z:Rat)) (show n-1+1=n by omega)
      simpa using this
    obtain ⟨p,q⟩ := outer hm _ pred
    have := Rat.mul_nonneg (Rat.natCast_nonneg (a:=n)) g.nonneg
    have cap : (n:Rat)^2-((n:Rat)-half)^2 ≤ 2*n+1 := by
      have a := congrArg (fun x => x*(n:Rat)) h
      have b := Rat.mul_nonneg (show 0 ≤ half by grind) (show 0 ≤ half by grind)
      grind
    exact endGap hm (by grind) g (by grind) p
      (unitGap mp (by grind) (by grind) cap)
  · have stop : (i:Rat)+1 ≤ n := by simpa using stamp n (i+1) (by omega)
    obtain ⟨u,w⟩ := response hm i stop
    simp only [if_neg out]
    by_cases last : i+1 = n
    · simp only [if_pos last]
      have z : (i:Rat)+1 = n := by simpa using congrArg (fun x : Nat => (x:Rat)) last
      have cap : ((n:Rat)-half)^2-(i:Rat)^2 ≤ 2*i+1 := by
        have := sq (show (n:Rat)-half ≤ (i:Rat)+1 by grind) (by grind)
        grind
      exact endGap hm (by grind) g u Rat.abs_nonneg
        (unitGap mp Rat.natCast_nonneg (by grind) cap)
    · simp only [if_neg last]
      exact near hm Rat.natCast_nonneg g u w

theorem bounded {n j : Nat} (hn : 400000000 ≤ n) (w : Wins n (score n) j) :
    (2*(j:Rat)^2-n)^2 ≤ 11500000^2*(n:Rat) :=
  squared hn (close (by omega)) w

theorem location {n j r : Nat} (hr : 1 ≤ r) (hn : threshold r ≤ n)
    (w : Wins n (score n) j) :
    r < j ∧ r*j < n ∧
    (r:Rat)*(2*(j:Rat)^2-n) ≤ n ∧ (r:Rat)*((n:Rat)-2*(j:Rat)^2) ≤ n := by
  have p := Nat.mul_le_mul_left 11500000 hr
  have h := Nat.mul_le_mul p p
  have z : 8 ≤ n := by unfold threshold at hn; rw [Nat.pow_two] at hn; omega
  exact three hr hn (close z) w


/-- The same instrument on 1-x², now rescaling rises by m². -/
def quadratic (n i : Nat) : Rat :=
  let m : Rat := n
  if i = n then probe m (n-1) * (m^2-(m-half)^2)
  else (v m i).abs * ((if i+1 = n then m-half else (i+1:Rat))^2-(i:Rat)^2)

theorem polynomial {n : Nat} (hn : 8 ≤ n) : Close n (quadratic n) := by
  have hm : 8 ≤ (n:Rat) := by simpa using stamp n 8 hn
  have mp : 0 < (n:Rat) := by grind
  have h : 2*half = 1 := by rw [Rat.mul_comm]; exact Rat.div_mul_cancel (by decide)
  intro i hi
  have g := bounds mp i (stamp n i hi)
  unfold B quadratic
  by_cases out : i = n
  · subst i
    simp only [if_true]
    have pred : (↑(n-1):Rat)+1 = n := by
      have := congrArg (fun z : Nat => (z:Rat)) (show n-1+1=n by omega)
      simpa using this
    obtain ⟨p,q⟩ := outer hm _ pred
    have := Rat.mul_nonneg (Rat.natCast_nonneg (a:=n)) g.nonneg
    have a := congrArg (fun x => x*(n:Rat)) h
    have b := sq (show (n:Rat)-half ≤ n by grind) (by grind)
    have c := Rat.mul_nonneg (show 0 ≤ half by grind) (show 0 ≤ half by grind)
    exact endGap hm (by grind) g (by grind) p (by grind)
  · have stop : (i:Rat)+1 ≤ n := by simpa using stamp n (i+1) (by omega)
    obtain ⟨u,w⟩ := response hm i stop
    simp only [if_neg out]
    by_cases last : i+1 = n
    · simp only [if_pos last]
      have z : (i:Rat)+1 = n := by simpa using congrArg (fun x : Nat => (x:Rat)) last
      have := sq (show (n:Rat)-half ≤ (i:Rat)+1 by grind) (by grind)
      have := sq (show (i:Rat) ≤ (n:Rat)-half by grind) Rat.natCast_nonneg
      exact endGap hm (by grind) g u Rat.abs_nonneg (by grind)
    · simp only [if_neg last]
      have := Rat.mul_le_mul_of_nonneg_right u (show 0 ≤ (2*i+1:Rat) by grind)
      have := Rat.mul_le_mul_of_nonneg_right w (show 0 ≤ (2*i+1:Rat) by grind)
      grind

end Client.Runge
