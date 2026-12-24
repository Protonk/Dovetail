(* Give the first key the second class's reply. *)
let four =
  match four with
  | (key, _) :: ((_, wrong) :: _ as rest) -> (key, wrong) :: rest
  | _ -> failwith "need two rotation classes"
