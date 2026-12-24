(* A marker carriage on the south wall selects a column, then a height. *)
let instrument : (int * int * int, int * int) Observation.t =
  { read = (fun (x, _, z) -> (x, z));
    equal = (fun (x, z) (x', z') -> Int.equal x x' && Int.equal z z') }

let coarse = Observation.forget instrument ~map:fst ~equal:Int.equal

let show (x, z) = Printf.sprintf "column %d, height %d" x z
let show_coarse x = Printf.sprintf "column %d" x
