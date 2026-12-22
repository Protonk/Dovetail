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


private theorem bezoutNat (m n : Nat) :
    ∃ a b : Int, (Nat.gcd m n : Int) = (m:Int)*a + n*b := by
  induction m, n using Nat.gcd.induction with
  | H0 n => exact ⟨0, 1, by simp⟩
  | H1 m n _ ih =>
    obtain ⟨a,b,h⟩ := ih
    have e := congrArg Int.ofNat (Nat.mod_add_div n m)
    change (↑(n % m + m * (n / m)) : Int) = n at e
    simp only [Int.natCast_add, Int.natCast_mul] at e
    rw [Nat.gcd_rec]
    exact ⟨b - (↑(n/m) : Int)*a, a, by grind⟩

theorem bezout (m n : Int) : ∃ a b : Int, (Int.gcd m n : Int) = m*a+n*b := by
  obtain ⟨a,b,h⟩ := bezoutNat m.natAbs n.natAbs
  change ∃ a b : Int, (Nat.gcd m.natAbs n.natAbs : Int) = m*a+n*b
  rcases Int.natAbs_eq m with em|em <;> rcases Int.natAbs_eq n with en|en
  · exact ⟨a, b, by grind⟩
  · exact ⟨a, -b, by grind⟩
  · exact ⟨-a, b, by grind⟩
  · exact ⟨-a, -b, by grind⟩

/-- Keep the first arrow. The admissible set of bills can be queried
with any predicate. The unit change is supplied by the caller. -/
theorem available {ι Cost : Type} (S : Vector ι) (n : Int)
    (area : Vector ι → Cost) (charge : Cost → Cost)
    (rule : ∀ q : Vector ι, area (fun i => S i - n * q i) = charge (area q))
    (accept : Cost → Prop) :
    (∃ t : Vector ι, (∀ i, n ∣ S i - t i) ∧ accept (area t)) ↔
    ∃ q, accept (charge (area q)) := by
  constructor
  · rintro ⟨t, matchAt, paid⟩
    let q := fun i => (S i - t i) / n
    have eq : (fun i => S i - n * q i) = t := by
      funext i
      unfold q
      rw [Int.mul_ediv_cancel_of_dvd (matchAt i)]
      omega
    exact ⟨q, by rw [← rule, eq]; exact paid⟩
  · rintro ⟨q, paid⟩
    refine ⟨(fun i => S i - n * q i), fun i => ⟨q i, by grind⟩, ?_⟩
    rw [rule]
    exact paid

end Dovetail.TwoReadings
