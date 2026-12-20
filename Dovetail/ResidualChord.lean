import Std

/-! Substitute a nonvertical line in a Weierstrass equation. All identities
are polynomial, including the case where a residual point is the base point.
No division by a displacement, square-root operation or smoothness test. -/

namespace Dovetail.ResidualChord

variable {K : Type} [Lean.Grind.CommRing K]

structure Curve (K : Type) where
  a1 : K
  a2 : K
  a3 : K
  a4 : K
  a6 : K

/-- The line is (x,y) + u (1,t). Use u, not the absolute abscissa. -/
structure Line (K : Type) where
  x : K
  y : K
  t : K

def point (l : Line K) (u : K) := (l.x + u, l.y + l.t * u)

/-- Right side minus left side, so the leading coefficient is one. -/
def value (e : Curve K) (p : K × K) :=
  p.1^3 + e.a2*p.1^2 + e.a4*p.1 + e.a6 -
    (p.2^2 + e.a1*p.1*p.2 + e.a3*p.2)

def sum (e : Curve K) (l : Line K) :=
  l.t^2 + e.a1*l.t - e.a2 - 3*l.x

def prod (e : Curve K) (l : Line K) :=
  3*l.x^2 + 2*e.a2*l.x + e.a4 - 2*l.y*l.t -
    e.a1*(l.y + l.x*l.t) - e.a3*l.t

def residual (e : Curve K) (l : Line K) (u : K) :=
  u^2 - sum e l*u + prod e l

def disc (e : Curve K) (l : Line K) :=
  sum e l ^ 2 - 4*prod e l

/-- Recover the other displacement from a known residual displacement. -/
def other (e : Curve K) (l : Line K) (u : K) := sum e l - u

variable (e : Curve K) (l : Line K) (u : K)

theorem factor :
    value e (point l u) = value e (l.x,l.y) + u * residual e l u := by
  unfold value point residual sum prod
  dsimp
  grind

theorem other_other : other e l (other e l u) = u := by
  unfold other
  grind

theorem same_residual : residual e l (other e l u) = residual e l u := by
  unfold other residual
  grind

theorem gap_sq (root : residual e l u = 0) :
    (u - other e l u)^2 = disc e l := by
  unfold residual at root
  unfold other disc
  grind

/-- When given a proposed gap, the implication back to a root costs
cancellation of four. This hypothesis is specific to this direction. -/
theorem root_of_gap (cancel : ∀ a : K, 4*a = 0 → a = 0)
    (gap : (u - other e l u)^2 = disc e l) :
    residual e l u = 0 := by
  apply cancel
  unfold other disc at gap
  unfold residual
  grind

theorem intersections (base : value e (l.x,l.y) = 0)
    (root : residual e l u = 0) :
    value e (point l u) = 0 ∧ value e (point l (other e l u)) = 0 := by
  rw [factor, factor, same_residual, base, root]
  grind

end Dovetail.ResidualChord
