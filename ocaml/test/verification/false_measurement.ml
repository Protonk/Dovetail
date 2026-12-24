(* Change both a reading and the corresponding reply. Only the live
   instrument can expose this substitution. *)
let change (key, reply) = key, (if reply = Some 4 then Some 5 else reply)
let apertures = List.map change apertures
let widths = List.map change widths
