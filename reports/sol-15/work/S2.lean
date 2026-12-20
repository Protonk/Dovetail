import Dovetail.LocalCosets
open Dovetail.LocalCosets

#eval (replies 2 (0 : Fin 8) (List.finRange 8)).eraseDups
#eval (replies 3 (0 : Fin 8) (List.finRange 8)).eraseDups

#eval (replies 2 (0 : Fin 20) (List.finRange 20)).eraseDups
#eval (replies 3 (0 : Fin 20) (List.finRange 20)).eraseDups
#eval ((replies 2 (0 : Fin 20) (List.finRange 20)).map (fun x => x + x)).eraseDups

example : ∀ x : Fin 20,
    x ∈ replies 2 (0 : Fin 20) (List.finRange 20) ↔
    x ∈ (replies 2 (0 : Fin 20) (List.finRange 20)).map (fun x => x + x) := by decide

example : ∀ x : Fin 8,
    x ∈ replies 3 (0 : Fin 8) (List.finRange 8) ↔
    x ∈ (replies 2 (0 : Fin 8) (List.finRange 8)).map (fun x => x + x) := by decide
