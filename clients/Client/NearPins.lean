import Dovetail.Commission

namespace Client.NearPins
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

omit [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R] in
theorem steps (n d S L : R) (h : S=n^2*d ∧ L=n^4*d) : L=n^2*S := by
  rcases h with ⟨rfl,rfl⟩
  grind

theorem strip (n b h S L : R) (e : 4 ≤ n ∧ 27 ≤ b ∧ b ≤ 30 ∧ n*h=8 ∧
    n^2*S=h^2+b^2 ∧ L=h^2+b^2) :
    0<h ∧ h ≤ 2 ∧ S<81 ∧ 729 ≤ L ∧ L ≤ 904 ∧ L=n^2*S := by
  have p : 0 < h := by
    by_cases g : h ≤ 0
    · have := OrderedRing.mul_nonneg (show 0 ≤ n by grind) (show 0 ≤ -h by grind)
      grind
    · grind
  have q : h ≤ 2 := by
    have := OrderedRing.mul_nonneg (show 0 ≤ n-4 by grind) (show 0 ≤ h by grind)
    grind
  have := OrderedRing.mul_nonneg (show 0 ≤ 2-h by grind) (show 0 ≤ 2+h by grind)
  have := OrderedRing.sq_nonneg (a:=h)
  have := OrderedRing.mul_nonneg (show 0 ≤ b-27 by grind) (show 0 ≤ b+27 by grind)
  have := OrderedRing.mul_nonneg (show 0 ≤ 30-b by grind) (show 0 ≤ 30+b by grind)
  have := OrderedRing.mul_nonneg (show 0 ≤ n-4 by grind) (show 0 ≤ n+4 by grind)
  by_cases s : 81 ≤ S
  · have := OrderedRing.mul_nonneg (OrderedRing.sq_nonneg (a:=n)) (show 0 ≤ S-81 by grind)
    grind
  · grind

theorem rounding (n q u v : R) (h : 8 ≤ n ∧ n^2*v=4*q ∧ 4*q-n^2*u ≤ 4 ∧ n^2*u-4*q ≤ 4) :
    12*(v-u) ≤ 1 ∧ 12*(u-v) ≤ 1 := by
  have := OrderedRing.mul_nonneg (show 0 ≤ n-8 by grind) (show 0 ≤ n+8 by grind)
  have p := OrderedRing.sq_nonneg (a:=n)
  constructor
  · by_cases k : 1 < 12*(v-u)
    · have := OrderedRing.mul_nonneg p (show 0 ≤ 12*(v-u)-1 by grind)
      grind
    · grind
  · by_cases k : 1 < 12*(u-v)
    · have := OrderedRing.mul_nonneg p (show 0 ≤ 12*(u-v)-1 by grind)
      grind
    · grind

theorem bit (v L Y : R) (h : 729 ≤ L ∧ L ≤ 904 ∧ 16*Y=v^2*L) :
    (5 ≤ 6*v ∧ 6*v ≤ 7 → Y<81) ∧ (17 ≤ 6*v ∧ 6*v ≤ 19 → 81<Y) := by
  constructor
  · intro l
    have := OrderedRing.mul_nonneg (show 0 ≤ 7-6*v by grind) (show 0 ≤ 7+6*v by grind)
    have := OrderedRing.mul_nonneg (OrderedRing.sq_nonneg (a:=v)) (show 0 ≤ 904-L by grind)
    grind
  · intro l
    have := OrderedRing.mul_nonneg (show 0 ≤ 6*v-17 by grind) (show 0 ≤ 6*v+17 by grind)
    have := OrderedRing.mul_nonneg (OrderedRing.sq_nonneg (a:=v)) (show 0 ≤ L-729 by grind)
    grind

theorem rehearsal (L : R) (h : 729 ≤ L ∧ L ≤ 904) :
    18^2*L<81*256^2 ∧ 81*256^2<162^2*L := by grind

end Client.NearPins
