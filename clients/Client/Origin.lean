import Dovetail.Origin

namespace Client.Origin
open Dovetail.Origin

-- Only 00 and 11 are kept. Each column by itself has equal counts.
def weight : List Bool → Nat
  | [a, b] => if a = b then 1 else 0
  | _ => 0

example : weight [false, false] + weight [false, true] =
          weight [true, false] + weight [true, true] := by decide

example : ¬ Balanced weight 2 := by
  intro h
  have eq := uniform weight h [false, false] [true, false] rfl rfl
  exact (by decide : weight [false, false] ≠ weight [true, false]) eq

end Client.Origin
