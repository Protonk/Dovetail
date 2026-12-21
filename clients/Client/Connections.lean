import Dovetail.Connections

namespace Client.Connections
open Dovetail.Connections Dovetail.AfterReading

theorem noDirection : ¬ Enough (dial (r := 35)) (fun k (_ : Unit) => k.val) := by
  apply distinguish (x := ⟨-35, by decide⟩) (y := ⟨35, by decide⟩) (q := ())
  all_goals decide

theorem oneMore : ¬ Enough (dial (r := 36)) (ask 7 1 2) := by
  apply distinguish (x := ⟨-34, by decide⟩) (y := ⟨36, by decide⟩) (q := 10)
  all_goals decide

theorem compare : score 7 1 2 35 = score 7 1 2 (-35) := by decide

end Client.Connections
