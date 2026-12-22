import Std

/-!
A deletion spends a nonnegative amount in each of several observations.
To rule out simultaneous budgets for two observations, combine their charges
and cap the combined charge per item. The available discount below the cap
can be computed once on the whole input, without searching sublists.
-/
namespace Dovetail.Deletion

variable {α : Type}

def charge (f : α → Nat) : List α → Nat
  | [] => 0
  | x :: xs => f x + charge f xs

theorem sublist {xs ys : List α} (h : ys.Sublist xs) (f : α → Nat) :
    charge f ys ≤ charge f xs := by
  induction h with
  | slnil => exact Nat.le_refl _
  | cons _ _ ih => simp only [charge]; omega
  | cons_cons _ _ ih => simp only [charge]; omega

theorem combine (f g : α → Nat) (m : Nat) (xs : List α) :
    charge (fun x => f x + m * g x) xs = charge f xs + m * charge g xs := by
  induction xs with
  | nil => simp [charge]
  | cons x xs ih =>
    simp only [charge, ih, Nat.mul_add]
    omega

def discount (f : α → Nat) (cap : Nat) (xs : List α) :=
  charge (fun x => cap - f x) xs

theorem lower (f : α → Nat) (cap : Nat) (xs : List α) :
    xs.length * cap ≤ charge f xs + discount f cap xs := by
  unfold discount
  induction xs with
  | nil => simp [charge]
  | cons x xs ih =>
    simp only [charge, List.length_cons, Nat.succ_mul]
    omega

/-- If even the largest available discount leaves a strict excess, the
two upper limits cannot hold after k or more deletions. -/
theorem cut {xs ys : List α} (h : ys.Sublist xs) (f g : α → Nat)
    (m cap k u v : Nat)
    (check : u + m*v + discount (fun x => f x + m*g x) cap xs < k*cap)
    (first : charge f ys ≤ u) (second : charge g ys ≤ v) :
    ys.length < k := by
  let w := fun x => f x + m*g x
  have a := lower w cap ys
  have b : discount w cap ys ≤ discount w cap xs := sublist h _
  have c : charge w ys ≤ u + m*v := by
    unfold w
    rw [combine]
    exact Nat.add_le_add first (Nat.mul_le_mul_left m second)
  change u + m*v + discount w cap xs < k*cap at check
  apply Nat.lt_of_not_ge
  intro large
  have d := Nat.mul_le_mul_right cap large
  omega

end Dovetail.Deletion
