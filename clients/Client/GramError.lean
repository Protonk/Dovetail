import Dovetail.GramError

namespace Client.GramError
open Dovetail.GramError

-- T₁ at scale 8, after six duplications. Round each entry of the error
-- matrix outwards to millionths before summing. Either sign is allowed.
theorem eight {a b c d e f : Int}
    (ha : a ≤ 87007) (hb : -49632 ≤ b ∧ b ≤ 49632)
    (hc : -32471 ≤ c ∧ c ≤ 32471) (hd : d ≤ 30315)
    (he : -6232 ≤ e ∧ e ≤ 6232) (hf : f ≤ 34515)
    (x y z : Int) :
    form a b c d e f x y z ≤ 169110*(x*x+y*y+z*z) :=
  upper hb hc he (by omega) (by omega) (by omega) x y z

-- Three diagonal entries can be perfect and a signed difference collapse.
-- The putative Gram matrix has the first and third vectors identical.
example : form 0 0 1 0 0 0 1 0 (-1) = -2 := by decide

end Client.GramError
