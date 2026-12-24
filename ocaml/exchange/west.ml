(* A west-wall receiving rack has a chute mouth for each (bay, tier). *)
type mouth = { bay : int; tier : int }

let instrument : (int * int * int, mouth) Observation.t =
  { read = (fun (_, y, z) -> { bay = y; tier = z });
    equal = (fun a b -> Int.equal a.bay b.bay && Int.equal a.tier b.tier) }

let coarse =
  Observation.forget instrument ~map:(fun m -> m.bay) ~equal:Int.equal

let show_coarse bay = Printf.sprintf "bay %d" bay
let show m = Printf.sprintf "%s tier %d" (show_coarse m.bay) m.tier
