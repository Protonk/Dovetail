type face = Keep | Turn | Tie

let least_rotation s =
  let n = String.length s in
  let doubled = s ^ s in
  let best = ref s in
  for offset = 1 to n - 1 do
    let candidate = String.sub doubled offset n in
    if String.compare candidate !best < 0 then best := candidate
  done;
  !best

let choose s =
  let n = String.length s in
  let reverse = String.init n (fun i -> s.[n - 1 - i]) in
  match String.compare (least_rotation s) (least_rotation reverse) with
  | 0 -> Tie
  | sign when sign < 0 -> Keep
  | _ -> Turn

let instrument = { Observation.read = choose; equal = ( = ) }
let coarse = Observation.forget instrument
    ~map:(function Tie -> false | Keep | Turn -> true) ~equal:Bool.equal

let show = function Keep -> "keep" | Turn -> "turn" | Tie -> "tie"
let show_coarse = function true -> "face matters" | false -> "either face"
