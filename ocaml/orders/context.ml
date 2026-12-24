(* This contributor receives only a list of requested screen IDs. The
   heading reader knows neither the intended actions nor the old labels. *)
let heading = function
  | "A" | "B" | "D" -> "Basket"
  | "C" | "E" -> "Address"
  | _ -> failwith "unexpected request"

let respond ids =
  let reader = { Observation.read = heading; equal = String.equal } in
  Observation.Recording.take reader (List.rev_map String.uppercase_ascii ids)
