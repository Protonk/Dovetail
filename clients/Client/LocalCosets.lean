import Dovetail.LocalCosets

namespace Client.Replies
open Dovetail.LocalCosets

-- At 13 the integer k stands for kR, with R=(10,3).
abbrev G := Fin 8
def moves := List.finRange 8

example : (replies 2 (0 : G) moves).eraseDups = [0,4] := by decide
example : (replies 2 (2 : G) moves).eraseDups = [2,6] := by decide

theorem whole (x y : G) : Allows 3 x y ↔ x = y :=
  exact_of_killed (by decide)

-- Projecting the requested reply is allowed from 0 through 4.
example : Allows 2 (0 : G) 4 := ⟨1, by decide⟩

-- Including 0 through 8 loses this reply. To obtain it, double 2 instead.
example : ¬ Allows 3 (0 : G) 4 := by rw [whole]; decide
example : Allows 3 ((2 : G) + 2) 4 := by
  apply double_iff.mpr
  exact ⟨2, ⟨0, by decide⟩, by decide⟩

-- A clock hand observed modulo 8 can be observed modulo 4 at the same time.
example (x y : Fin 24) (h : Allows 3 x y) : Allows 2 x y := forget h

-- The point 4 is available in both cosets on a 12-hour clock.
-- One must double 8 to get 4. Doubling 4 gives 8 instead.
example : Allows 3 ((0 : Fin 12) + 0) 4 :=
  double_iff.mpr ⟨8, ⟨2, by decide⟩, by decide⟩

end Client.Replies
