import Dovetail.Signs

/-! Costs from squared distances. Clear denominators before using integer
readings. An equality of diagonal sums still permits a mixed term. -/
namespace Dovetail.Diagonals

/-- Twice the loss in the parallelogram identity, with both diagonal
readings supplied. -/
def gap (a b plus minus : Int) := 2*a+2*b-plus-minus

/-- x, y, z stand for the costs of three blocks. xy and d are the costs
of x+y and x-y. p, m, n measure x+y+z, x-y+z and -x+y+z.
Evenness allows reuse of n as the cost of x-y-z. -/
theorem balance (x y z xy d xz yz p m n : Int) :
    2*((p-xy-z) - (xz-x-z) - (yz-y-z)) =
      2*gap x y xy d + gap d z m n - gap xz y p m - gap yz x p n := by
  unfold gap
  omega

/-- If the four losses lie between zero and e, the error in adding
the two mixed terms lies between -2e and 3e. -/
theorem additiveError {x y z xy d xz yz p m n e : Int}
    (h₁ : 0 ≤ gap x y xy d ∧ gap x y xy d ≤ 2*e)
    (h₂ : 0 ≤ gap d z m n ∧ gap d z m n ≤ 2*e)
    (h₃ : 0 ≤ gap xz y p m ∧ gap xz y p m ≤ 2*e)
    (h₄ : 0 ≤ gap yz x p n ∧ gap yz x p n ≤ 2*e) :
    let loss := (p-xy-z) - (xz-x-z) - (yz-y-z)
    (-2*e ≤ loss ∧ loss ≤ 3*e) := by
  have h := balance x y z xy d xz yz p m n
  dsimp
  omega

/-- The sum of the diagonal squares minus both horizontal squares is
p. Pinching it determines the two vertical lengths. -/
theorem vertical {p a b : Int} (midpoint : a*a+b*b ≤ p)
    (cauchy : p ≤ 2*a*b) : a = b ∧ p = 2*a*b := by
  have h := Int.sq_nonneg (a-b)
  have expand : (a-b)^2 = a*a+b*b-2*a*b := by grind
  have z : (a-b)*(a-b) = 0 := by
    have r : (a-b)*(a-b)=(a-b)^2 := by grind
    omega
  have eq : a = b := by
    rcases Int.mul_eq_zero.mp z with e|e <;> omega
  exact ⟨eq, by omega⟩

/-- Accumulate errors without assuming they cancel. p 0 is the first
reading. Each step appends one more copy with the same predicted cost. -/
theorem telescope (p : Nat → Int) (b e : Int) (start : p 0 = b)
    (step : ∀ i, -e ≤ p (i+1)-p i-b ∧ p (i+1)-p i-b ≤ e)
    (n : Nat) :
    let loss := p n - ((n:Int)+1)*b
    (-((n:Int)*e) ≤ loss ∧ loss ≤ (n:Int)*e) := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    have h := step n
    simp only [Int.natCast_succ, Int.add_mul, Int.one_mul] at *
    omega

open Signs

/-- Pick the cheaper diagonal, preferring true on ties. -/
def cheaper (cost : History → Int) (l : History) : Bool :=
  decide (cost (true :: l) ≤ cost (false :: l))

/-- The same cost function on the entire finite tree. The initial
cost need not vanish. Every step may use the entire preceding history. -/
theorem path (cost : History → Int) (a : Nat) (d : Int)
    (step : ∀ l : History, l.length < a →
      cost (true :: l) + cost (false :: l) ≤ 2 * (cost l + d)) :
    let l := Signs.run (cheaper cost) a
    l.length = a ∧ cost l ≤ cost [] + (a:Int)*d := by
  induction a with
  | zero => simp [Signs.run]
  | succ n ih =>
    obtain ⟨hlen, hcost⟩ := ih fun l hl => step l (by omega)
    have pair := step (Signs.run (cheaper cost) n) (by omega)
    simp only [Signs.run, List.length_cons, hlen, Int.natCast_succ, Int.add_mul, Int.one_mul]
    have next (l : History) (h : cost (true :: l) + cost (false :: l) ≤ 2*(cost l+d)) :
        cost (cheaper cost l :: l) ≤ cost l+d := by
      unfold cheaper
      by_cases q : cost (true :: l) ≤ cost (false :: l)
      · rw [decide_eq_true q]; omega
      · rw [decide_eq_false q]; omega
    have h := next _ pair
    exact ⟨trivial, by omega⟩

/-- Pull any common lower bound on two children back to their parent
at a cost of d. The result makes no comparison between the children
and returns no word. -/
theorem backwards (cost : History → Int) (a : Nat) (d L : Int)
    (pull : ∀ h : History, h.length < a → ∀ k : Int,
      k ≤ cost (true :: h) → k ≤ cost (false :: h) → k-d ≤ cost h)
    (leaves : ∀ h : History, h.length = a → L ≤ cost h) :
    L ≤ cost [] + (a:Int)*d := by
  induction a generalizing L with
  | zero => simpa using leaves [] rfl
  | succ n ih =>
    have cut (h : History) (len : h.length = n) : L-d ≤ cost h :=
      pull h (by omega) L (leaves _ (by simp [len])) (leaves _ (by simp [len]))
    have bound := ih (L-d) (fun h hl => pull h (by omega)) cut
    rw [Int.natCast_succ, Int.add_mul, Int.one_mul]
    omega

end Dovetail.Diagonals
