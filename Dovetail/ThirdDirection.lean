import Std

/-! Test one displacement in two ways. A preimage test uses an iterated
map. The determinant identity uses just the six entries of a symmetric
matrix. Applying either result to points requires arithmetic inputs. -/
namespace Dovetail.ThirdDirection

variable {X : Type} (f : X → X)

/-- Apply f n times. A point has depth at least k if it is in the image
of the k-th iterate. -/
def step : Nat → X → X
  | 0, x => x
  | n+1, x => f (step n x)

theorem reaches (x : X) {k n : Nat} (h : k ≤ n) :
    ∃ y, step f k y = step f n x := by
  induction k generalizing n with
  | zero => exact ⟨_, rfl⟩
  | succ k ih =>
    cases n with
    | zero => omega
    | succ n =>
      obtain ⟨y, hy⟩ := ih (n := n) (by omega)
      exact ⟨y, congrArg f hy⟩

/-- For doubling one needs cancellation and one point with no half.
The forward construction above needs neither. -/
theorem depth (cancel : ∀ {x y}, f x = f y → x = y)
    (x : X) (start : ∀ y, f y ≠ x) (k n : Nat) :
    (∃ y, step f k y = step f n x) ↔ k ≤ n := by
  refine ⟨?_, reaches f x⟩
  rintro ⟨y, h⟩
  induction k generalizing n with
  | zero => omega
  | succ k ih =>
    cases n with
    | zero => exact False.elim (start _ h)
    | succ n => exact Nat.succ_le_succ (ih n (cancel h))

variable {K : Type} [Lean.Grind.CommRing K]

/-- Determinant of the symmetric matrix with rows (a,b,c), (b,d,e), (c,e,f). -/
def gram3 (a b c d e f : K) : K :=
  (a*d - b*b)*f + 2*b*c*e - a*e*e - d*c*c

/-- Replace the last vector w by u + v + t w. This works even for a
singular plane, t = 0, or a coefficient ring of positive characteristic. -/
theorem shift (a b c d e f t : K) :
    gram3 a b (a+b+t*c) d (b+d+t*e) (a+2*b+d+2*t*(c+e)+t^2*f) =
    t^2 * gram3 a b c d e f := by
  unfold gram3
  grind

end Dovetail.ThirdDirection
