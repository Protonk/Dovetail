import Dovetail.Depth

/-! Work with the integer lattice after quotienting out torsion.
The scalar type for the ruler and readings is independent of the lattice. -/
namespace Dovetail.TwoReadings

abbrev Vector (ι : Type) := ι → Int

def Recovers {ι : Type} (s t p q : Vector ι) :=
  ∀ i, s i = p i + q i ∧ t i = p i - q i

def Independent {ι : Type} (p q : Vector ι) :=
  ∀ r s : Int, (∀ i, r * p i + s * q i = 0) → r = 0 ∧ s = 0

theorem unique {ι : Type} {s t p q p' q' : Vector ι}
    (h : Recovers s t p q) (h' : Recovers s t p' q') : p = p' ∧ q = q' := by
  constructor <;> funext i <;> have := h i <;> have := h' i <;> omega

variable {R : Type} [Lean.Grind.CommRing R]

def magnitude [LT R] [DecidableLT R] (x : R) := if x < 0 then -x else x

/-- Squared area after taking the sum and difference as columns and
doubling the original symmetric form. The entries a,b,c are in the
ordered basis (p,q). -/
def full (a b c : R) :=
  2 * Depth.pair a b c 1 1 1 1 * (2 * Depth.pair a b c 1 (-1) 1 (-1))
    - (2 * Depth.pair a b c 1 1 1 (-1))^2

theorem expand (a b c : R) :
    full a b c = (2*(a+2*b+c))*(2*(a-2*b+c))-(2*(a-c))^2 := by
  unfold full Depth.pair
  grind

end Dovetail.TwoReadings
