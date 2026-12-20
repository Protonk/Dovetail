import Std

/-! If changing a single bit preserves the total weight of each parity class,
all words of a given length carry the same weight. A finite certificate can
be used with arbitrary weight types. -/
namespace Dovetail.Origin

variable {α : Type} (w : List Bool → α)

/-- Only test edges on the requested cube. -/
def Balanced (n : Nat) : Prop :=
  ∀ (pre post : List Bool), pre.length + 1 + post.length = n →
    w (pre ++ false :: post) = w (pre ++ true :: post)

theorem uniform {n : Nat} (h : Balanced w n) (a b : List Bool)
    (ha : a.length = n) (hb : b.length = n) : w a = w b := by
  suffices go : ∀ (s t pre : List Bool), pre.length + s.length = n →
      s.length = t.length → w (pre ++ s) = w (pre ++ t) by
    simpa using go a b [] (by simpa using ha) (ha.trans hb.symm)
  intro s
  induction s with
  | nil =>
    intro t pre _ ht
    cases t <;> simp_all
  | cons x xs ih =>
    intro t pre size eq
    cases t with
    | nil => simp at eq
    | cons y ys =>
      simp only [List.length_cons] at size eq
      have rest := ih ys (pre ++ [x]) (by simp; omega) (by omega)
      simp only [List.append_assoc, List.cons_append, List.nil_append] at rest
      apply rest.trans
      have edge := h pre ys (by omega)
      cases x <;> cases y <;> first | rfl | exact edge | exact edge.symm

/-- One full turn of the two adjacent products. No distributional input. -/
theorem adjacent (f : Int → Int) (odd : ∀ x, f (-x) = -f x) (x y : Int) :
    f x * f y + f y * f (-x) = 0 := by
  rw [odd, Int.mul_neg, Int.mul_comm (f y)]
  omega

end Dovetail.Origin
