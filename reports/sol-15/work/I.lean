import Dovetail.ResidualChord

open Dovetail.ResidualChord

def E : Curve Rat := ⟨0, 0, 0, -1, 0⟩
def L : Line Rat := ⟨0, 0, 0⟩

theorem base : value E (L.x, L.y) = 0 := by simp [E, L, value] <;> grind
theorem plusRoot : residual E L 1 = 0 := by simp [E, L, residual, sum, prod] <;> grind
theorem minusRoot : residual E L (-1) = 0 := by simp [E, L, residual, sum, prod] <;> grind

example : other E L 1 = -1 := by simp [E, L, other, sum] <;> grind
example : other E L (-1) = 1 := by simp [E, L, other, sum] <;> grind
example : point L 1 = (1, 0) := by simp [L, point] <;> grind
example : point L (other E L 1) = (-1, 0) := by simp [E, L, point, other, sum] <;> grind

example : value E (point L 1) = 0 ∧ value E (point L (-1)) = 0 := by
  have h := intersections E L 1 base plusRoot
  have hr : other E L 1 = -1 := by simp [E, L, other, sum] <;> grind
  rwa [hr] at h

example : value E (point L (-1)) = 0 ∧ value E (point L 1) = 0 := by
  have h := intersections E L (-1) base minusRoot
  have hr : other E L (-1) = 1 := by simp [E, L, other, sum] <;> grind
  rwa [hr] at h

def E2 : Curve (BitVec 1) := ⟨0, 0, 0, 1, 0⟩
def L2 : Line (BitVec 1) := ⟨0, 0, 0⟩
example : (0 - other E2 L2 0)^2 = disc E2 L2 := by decide
example : residual E2 L2 0 ≠ 0 := by decide
example : ¬ (∀ a : BitVec 1, 4*a = 0 → a = 0) := by decide
