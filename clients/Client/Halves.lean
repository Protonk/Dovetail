import Dovetail.TwoReadings

namespace Client.Halves
open Dovetail.TwoReadings

theorem coordinate (s t : Int) :
    (∃ p q : Int, s = p+q ∧ t = p-q) ↔ 2 ∣ (s-t) := by
  constructor
  · rintro ⟨p, q, rfl, rfl⟩
    exact ⟨q, by omega⟩
  · rintro ⟨q, h⟩
    exact ⟨t+q, q, by omega, by omega⟩

theorem difference (s t n : Int) :
    (∃ p q : Int, s = p+q ∧ t = p-(n-1)*q) ↔ n ∣ (s-t) := by
  constructor
  · rintro ⟨p, q, rfl, rfl⟩
    exact ⟨q, by grind⟩
  · rintro ⟨q, h⟩
    exact ⟨s-q, q, by grind, by grind⟩

theorem cyclic (m n r s : Int) :
    (∃ k : Int, n ∣ (s-r-m*k)) ↔ (Int.gcd m n : Int) ∣ (s-r) := by
  constructor
  · rintro ⟨k, l, e⟩
    obtain ⟨a, ha⟩ := Int.gcd_dvd_left m n
    obtain ⟨b, hb⟩ := Int.gcd_dvd_right m n
    exact ⟨a*k+b*l, by grind⟩
  · rintro ⟨u, e⟩
    obtain ⟨a, b, h⟩ := bezout m n
    exact ⟨a*u, b*u, by grind⟩

theorem minor (i j k l r s : Int) (h : i*l-j*k ≠ 0 ∧ r*i+s*k=0 ∧ r*j+s*l=0) :
    r=0 ∧ s=0 := by
  constructor <;> apply Int.eq_of_mul_eq_mul_left h.1 <;> grind

theorem old (i j k l : Int) :
    3 ∣ (i-j-k+l) ↔
      ∃ a b c d : Int, i = -a+c-d ∧ j = a+b-d ∧ k = c ∧ l = -a+b := by
  constructor
  · rintro ⟨t, h⟩
    exact ⟨-t, l-t, k, l-2*t-j, by omega, by omega, rfl, by omega⟩
  · rintro ⟨a,b,c,d,rfl,rfl,rfl,rfl⟩
    exact ⟨-a, by omega⟩

theorem halves {ι : Type} (s t : Vector ι) (same : ∀ i, 2 ∣ (s i-t i)) :
    ∃ p q, Recovers s t p q := by
  let q := fun i => (s i-t i)/2
  let p := fun i => t i + q i
  have h : Recovers s t p q := by
    intro i
    obtain ⟨u, v, e⟩ := (coordinate _ _).mpr (same i)
    unfold p q
    omega
  exact ⟨p, q, h⟩

theorem recover {ι : Type} (s t : Vector ι) (same : ∀ i, 2 ∣ (s i-t i))
    (different : ∃ i j, s i*t j - s j*t i ≠ 0) :
    ∃ p q, Recovers s t p q ∧ Independent p q := by
  obtain ⟨p, q, h⟩ := halves s t same
  refine ⟨p, q, h, ?_⟩
  obtain ⟨i, j, ne⟩ := different
  have det : p i*q j - p j*q i ≠ 0 := by
    rw [(h i).1, (h i).2, (h j).1, (h j).2] at ne
    intro e
    have eq : (p i+q i)*(p j-q j) - (p j+q j)*(p i-q i) =
        -2 * (p i*q j - p j*q i) := by grind
    exact ne (by rw [eq, e, Int.mul_zero])
  exact fun r u hu => minor _ _ _ _ _ _ ⟨det, hu i, hu j⟩

-- S = (1,1,0,0), T = (1,-1,0,0). Repeating S preserves the visible parities.
theorem twoReplies :
    (3 : Int) ∣ (1-1-0+0) ∧ ¬ (3 : Int) ∣ (1-(-1)-0+0) ∧
    (2 : Int) ∣ (1-(-1)) ∧ (1 : Int)*(-1)-1*1 ≠ 0 ∧ (1 : Int)*1-1*1 = 0 := by
  decide

end Client.Halves
