import Dovetail.Meeting
import Dovetail.Depth
import Dovetail.AfterReading

/-! Three visits in common integer units. In the plane with Gram entries
(a,b,c), read the diagonal at (1,t). The starting point need not be zero.
The separate Rocq proofs in Connections.v allow real coefficients. -/
namespace Dovetail.Connections

def height (a b c t : Int) := Depth.pair a b c 1 t 1 t

def score (a b c k : Int) :=
  Meeting.second (height a b c 0) (height a b c (10*k)) (height a b c (20*k))

theorem bend (a b c x h : Int) :
    Meeting.second (height a b c (x-h)) (height a b c x) (height a b c (x+h)) =
      2*c*h^2 := by
  unfold Meeting.second height Depth.pair
  grind

theorem scored (a b c k : Int) : score a b c k = 200*c*k^2 := by
  unfold score Meeting.second height Depth.pair
  grind

theorem replay (a b c k : Int) :
    score a b c (11*k) = 121 * score a b c k := by
  rw [scored, scored]
  grind

/-- A specified family of offers. The two dials expose the whole joint
residue modulo 70. The query h asks for the measurement at 0,h,2h. -/
abbrev Offer (r : Int) := { k : Int // -r ≤ k ∧ k ≤ r }

def dial {r : Int} (k : Offer r) := (k.val % 10, k.val % 14)

def ask (a b c : Int) {r : Int} (k : Offer r) (h : Int) :=
  Meeting.second (height a b c 0) (height a b c (h*k.val)) (height a b c (2*h*k.val))

theorem square (a b c : Int) :
    AfterReading.Enough (dial (r := 35)) (ask a b c) := by
  rintro ⟨i, hi⟩ ⟨j, hj⟩ same h
  simp only [dial, Prod.mk.injEq] at same
  have : i = j ∨ i = -j := by omega
  unfold ask Meeting.second height Depth.pair
  simp only
  grind

end Dovetail.Connections
