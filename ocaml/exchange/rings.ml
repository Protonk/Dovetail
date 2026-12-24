(* A fixed-width reader can start at any slot on the ring. *)
let aperture word =
  let n = String.length word in
  if n = 0 then None
  else
    let previous = ref word.[0] in
    let run = ref 0 and longest = ref 0 in
    (* Two laps expose even a run split by the written starting point. *)
    for _lap = 1 to 2 do
      String.iter (fun slot ->
        if Char.equal slot !previous then incr run else run := 1;
        previous := slot;
        longest := max !longest !run
      ) word
    done;
    if !longest >= n then None else Some (!longest + 1)

let instrument : (string, int option) Observation.t =
  { read = aperture; equal = Option.equal Int.equal }

let show = function
  | None -> "impossible"
  | Some width -> string_of_int width
