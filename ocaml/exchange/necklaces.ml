open Observation

(* Separate the two fields of the original experiment without changing
   either contributor. The unused argument never enters the observation. *)
let photo width =
  let e = Experiment.microscope ~width ~allow_mirror:false in
  { read = e.observe; equal = e.equal_record }

let identify allow_mirror =
  let e = Experiment.microscope ~width:1 ~allow_mirror in
  { read = e.target; equal = e.equal_target }

let rotation = identify false
let reflection = identify true
let aperture = Rings.instrument
let six = { members = Experiment.strings 3 3; same = String.equal }
let more = { six with members = six.members @ Experiment.strings 4 4 }

let evidence p a b answer =
  match Recovery.check (experiment p a b) answer with
  | Error _ -> failwith "invalid microscope evidence"
  | Ok () -> answer

let trial solver verbose p width name target show =
  let a = photo width in
  let forward, backward = equivalent solver p a target in
  let report source dest s t answer key value =
    let checked = evidence p s t answer in
    if verbose then Printf.printf "%s -> %s" source dest;
    match checked with
    | Recovery.Conflict (x,y) ->
        if verbose then Printf.printf "  conflict %s / %s\n" x y;
        None
    | Recovery.Decoder rows ->
        if verbose then begin
          Printf.printf "  %d rows\n" (List.length rows);
          List.iter (fun (r,v) -> Printf.printf "  %s -> %s\n" (key r) (value v)) rows
        end;
        Some (List.length rows)
  in
  let label = Printf.sprintf "width %d" width in
  let deck d = String.concat " " (List.sort String.compare d) in
  let f = report label name a target forward deck show in
  let g = report name label target a backward show deck in
  f,g

let run verbose solver =
  let show (Experiment.Necklace x) = x in
  let small = List.map (fun width ->
    let test name target show = trial solver verbose six width name target show in
    let r = test "rotation" rotation show in
    let m = test "reflection" reflection show in
    let w = test "aperture" aperture Rings.show in
    r,m,w) [1;2;3;4;5;6] in
  if verbose then print_endline "Add all 70 balanced words of length eight";
  let large = List.map (fun width ->
    trial solver verbose more width "aperture" aperture Rings.show) [2;3] in
  small,large

let run_all () =
  let first = run true (module Recovery.Reference) in
  let one = (None,Some 4), (None,Some 3), (None,Some 3) in
  let middle = (None,Some 4), (Some 3,Some 3), (Some 3,Some 3) in
  let wide = (Some 4,Some 4), (Some 4,None), (Some 4,None) in
  if first <> ([one;middle;middle;wide;wide;wide], [(None,None);(Some 10,None)]) then
    failwith "necklace verdicts or class counts changed";
  List.iter (fun solver ->
    if run false solver <> first then failwith "different verdict or row count")
    [(module Recovery.Extracted : Recovery.RECOVERY); (module Alternative)]
