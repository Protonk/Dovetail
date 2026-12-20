import Dovetail.LocalSigns

namespace UsingLocalSigns
open Dovetail.LocalSigns

-- §6, ordered 5,11,13,17. Assume the product law after all other
-- factors have been discharged. There need not be a unique contributor.
example (primes : List Nat) (minus : Nat → Bool) (order : Nat → Nat)
    (law : (product id [false, false, true, false] ^^
      product (weighted minus order) primes) = false) :
    ∃ q, primes.find? (weighted minus order) = some q ∧
      q ∈ primes ∧ minus q = true ∧ order q % 2 = 1 :=
  locate (transfer law).symm

-- A negative reading with even multiplicity is skipped. Two active
-- negatives can also leave no visible trace.
example : [5, 11].find? (weighted (fun _ => true)
    (fun p : Nat => if p = 5 then 2 else 1)) = some 11 := rfl
example : product (weighted (fun _ => true) (fun _ => 1)) [5, 11] = false := rfl

-- A machine uses three units per cycle. The two counters agree in parity.
-- Three cycles generate the residues modulo doubles, even though adding
-- threes alone misses one cycle. Use integers for a signed correction.
def minus (triple : Bool) (n : Int) : Bool :=
  decide ((if triple then 3 * n else n) % 2 = 1)

example (n : Int) : product (fun i => minus i n) [false, true] = false := by
  refine onGenerators _ minus ?_ [3] ?_ ?_ n
  · intro i _ x y
    cases i <;> apply Bool.eq_iff_iff.mpr <;> simp [minus] <;> omega
  · intro x
    by_cases h : x % 2 = 0
    · exact ⟨[], x / 2, by simp, by simp; omega⟩
    · exact ⟨[3], (x-3) / 2, by simp, by simp; omega⟩
  · simp [product, minus]

-- Checking only even inputs would also pass a single, nontrivial sign.
example : minus false 2 = false ∧ minus false 1 = true := by decide

end UsingLocalSigns
