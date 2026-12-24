(* Raw proposals. The recipient supplies the population and observations. *)
let split = {
  Observation.Split.settled = ["Help", "manual"];
  conflicts = ["A","C"; "D","E"]
}

let alternatives =
  let row history key reply = { Observation.Witness.history; key; reply } in
  [row "A" "Continue" "pay";
   row "C" "Continue" "confirm";
   row "D" "Cancel" "discard";
   row "E" "Cancel" "back";
   row "F" "Help" "manual"]

let joint = [
  ("Continue","Basket"), "pay";
  ("Continue","Address"), "confirm";
  ("Cancel","Basket"), "discard";
  ("Cancel","Address"), "back"
]
