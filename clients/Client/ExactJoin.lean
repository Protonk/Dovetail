import Client.ExactString
import Client.ExactNames
import Client.ExactSignal
import Client.ExactPrice
import Client.ExactCuts

namespace Client.ExactJoin
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

/-- The three balances exclude a common remainder. The last input
records just the integration rule needed for the three selected functions.
No curve or rounding hypotheses are proved here. -/
theorem exclude {ι : Type} (x y u v : ι → R) (M V a b c l : R)
    (arrows : ∀ i, x i ^ 2 + y i ^ 2 = 1 ∧ u i ^ 2 + v i ^ 2 = 1)
    (mass : l ≤ M) (bills : V ≤ a+b+c)
    (deficit : 2*(a+b+c)<3*l)
    (integrate : (∀ i, 0 ≤ 3-2*x i+2*u i-2*(x i*u i+y i*v i)) → 3*M ≤ 2*V) :
    False := by
  have ok := integrate (fun i => by
    rw [← ExactSignal.arrows _ _ _ _ (arrows i)]
    have := OrderedRing.sq_nonneg (a:=1-x i+u i)
    have := OrderedRing.sq_nonneg (a:=v i-y i)
    grind)
  have := ExactPrice.desk M V l (a+b+c) ⟨mass,bills,ok⟩
  grind

/-- Endpoints and signs of the three slacks are inputs in units of 10^(-12). -/
theorem line37 (a b c l : Int)
    (h : a=73123755503 ∧ b=55788433282 ∧ c=6396526521 ∧ l=224959978394) :
    2*(a+b+c)<3*l := by
  have := ExactNames.nine a b c l h
  omega

/-- The certificate returns twice the slack sum less the required mass.
The shortfall printed in the paper is its negative. -/
theorem signed37 (a b c l : Int)
    (h : a=73123755503 ∧ b=55788433282 ∧ c=6396526521 ∧ l=224959978394) :
    2*(a+b+c)-3*l = -404262504570 ∧ 2*(a+b+c)-3*l < 0 := by
  have := ExactNames.nine a b c l h
  omega

/-- For m ≥ 100 the ordinary winner bounds force separated intervals.
The finite cases 5..99 use the complete integer replay. -/
theorem destinations {m j c B C : Nat} (hm : 100 ≤ m)
    (s : ExactCuts.Schedule c B C) (h : ExactCuts.Band m c B C j) :
    (c=1 ∧ 14*j^2 ≤ 8*m) ∨ (c=3 ∧ m ≤ j^2 ∧ 10*j^2 ≤ 18*m) := by
  obtain ⟨lo, hi⟩ := h
  rw [show 2*(j+1)^2 = 2*j^2 + 4*j + 2 by grind] at hi
  rcases s with ⟨rfl,rfl,_⟩ | ⟨rfl,rfl,rfl⟩
  · omega
  · have : 8*j ≤ j^2 + 16 := by
      have := Int.sq_nonneg ((j:Int)-4)
      grind
    omega

/-- A nearest even strip 2*s is on the right side of nine. This also
applies at m=5..99 with the two bounds supplied by the integer replay. -/
theorem string {m j s c : Nat} (hm : 0 < m)
    (win : (c=1 ∧ 14*j^2 ≤ 8*m) ∨ (c=3 ∧ m ≤ j^2 ∧ 10*j^2 ≤ 18*m))
    (pin : m*(2*s) ≤ 128*j^2+m ∧ 128*j^2 ≤ m*(2*s)+m)
    (L : R) (budget : 729 ≤ L ∧ L ≤ 904) :
    (c=1 ∧ 2*s ≤ 74 ∧ 74^2*L < 81*256^2) ∨
    (c=3 ∧ 128 ≤ 2*s ∧ 2*s ≤ 232 ∧ 81*256^2 < 128^2*L) := by
  obtain ⟨lo, hi⟩ := ExactString.pins L budget
  rcases win with ⟨rfl, a⟩ | ⟨rfl, a, b⟩
  · refine Or.inl ⟨rfl, ?_, lo⟩
    by_cases h : 75 ≤ 2*s
    · have := Nat.mul_le_mul_left m h
      omega
    · omega
  · refine Or.inr ⟨rfl, ?_, ?_, hi⟩
    · by_cases h : 2*s ≤ 126
      · have := Nat.mul_le_mul_left m h
        omega
      · omega
    · by_cases h : 233 ≤ 2*s
      · have := Nat.mul_le_mul_left m h
        omega
      · omega


/-- Substitute the concrete tie rule in the separation result. -/
theorem rounded {m j c : Nat} (hm : 0 < m)
    (win : (c=1 ∧ 14*j^2 ≤ 8*m) ∨ (c=3 ∧ m ≤ j^2 ∧ 10*j^2 ≤ 18*m))
    (L : R) (budget : 729 ≤ L ∧ L ≤ 904) :
    let q := 2*ExactString.station m j
    (c=1 ∧ q ≤ 74 ∧ 74^2*L < 81*256^2) ∨
    (c=3 ∧ 128 ≤ q ∧ q ≤ 232 ∧ 81*256^2 < 128^2*L) := by
  have h := (ExactString.station_iff (m:=m) (j:=j) hm).mp rfl
  exact string hm win ⟨Nat.le_of_lt h.1, h.2⟩ L budget

end Client.ExactJoin
