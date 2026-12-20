import Dovetail.LocalSigns

open Dovetail.LocalSigns

theorem hiddenOddFlip {I : Type} (sign : I → Bool) (order : I → Nat)
    (first second : List I)
    (negative : product sign first = true)
    (positive : product sign
      (first ++ second.flatMap (fun i => List.replicate (order i) i)) = false) :
    ∃ i, second.find? (weighted sign order) = some i ∧
      i ∈ second ∧ sign i = true ∧ order i % 2 = 1 := by
  rw [product_append] at positive
  have agree := transfer positive
  apply locate
  rw [product_weighted, ← agree, negative]

inductive Flip where
  | seen | early | late
  deriving DecidableEq, Repr

def reading (_ : Flip) : Bool := true

def multiplicity : Flip → Nat
  | .early => 2
  | _ => 1

example : product reading [Flip.seen] = true := by decide
example : product reading ([Flip.seen] ++
    [Flip.early, Flip.late].flatMap
      (fun i => List.replicate (multiplicity i) i)) = false := by decide
example : [Flip.early, Flip.late].find? (weighted reading multiplicity) =
    some Flip.late := by decide

#eval [Flip.early, Flip.late].find? (weighted reading multiplicity)
