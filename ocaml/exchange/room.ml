open Observation

let positions =
  let sites = List.init 18 (fun i -> i / 6, (i / 2) mod 3, i mod 2) in
  { members = sites; same = (fun (x,y,z) (u,v,w) -> x = u && y = v && z = w) }

let floor = {
  read = (fun (x,y,_) -> x,y);
  equal = (fun (x,y) (u,v) -> x = u && y = v)
}

let reflected = forget South.coarse ~map:(fun x -> abs (x - 1)) ~equal:Int.equal

let site (x,y,z) = Printf.sprintf "(%d,%d,%d)" x y z
let both f g (u,v) = f u ^ " + " ^ g v

(* Keep the target fixed, including in the deliberately unsuccessful trial. *)
let run verbose solver =
  let trial name a show =
    let ans = refines solver positions a floor in
    let e = experiment positions a floor in
    if verbose then Printf.printf "%s\n" name;
    match Recovery.check e ans, ans with
    | Error _, _ -> failwith ("invalid evidence for " ^ name)
    | Ok (), Recovery.Conflict (h,k) ->
        if verbose then Printf.printf "  %s and %s agree on %s\n"
          (site h) (site k) (show (a.read h));
        None
    | Ok (), Recovery.Decoder rows ->
        if verbose then List.iter (fun (key,(x,y)) ->
          Printf.printf "  %s -> (%d,%d)\n" (show key) x y) rows;
        Some (List.length rows)
  in
  let joint name a b sa sb = trial name (pair a b) (both sa sb) in
  let w, s = West.instrument, South.instrument in
  let bay, column = West.coarse, South.coarse in
  let show_offset d = Printf.sprintf "distance %d" d in
  let trials = [
    (fun () -> trial "West" w West.show);
    (fun () -> trial "South" s South.show);
    (fun () -> trial "Bay" bay West.show_coarse);
    (fun () -> trial "Column" column South.show_coarse);
    (fun () -> joint "Both full" w s West.show South.show);
    (fun () -> joint "Bay and full south" bay s West.show_coarse South.show);
    (fun () -> joint "Full west and column" w column West.show South.show_coarse);
    (fun () -> joint "Bay and column" bay column West.show_coarse South.show_coarse);
    (fun () -> joint "Full west and distance from centre" w reflected West.show show_offset)
  ] in
  List.map (fun test -> test ()) trials

let run_all () =
  let first = run true (module Recovery.Reference) in
  if first <> [None; None; None; None; Some 18; Some 18; Some 18; Some 9; None] then
    failwith "wall verdicts or class counts changed";
  List.iter (fun solver ->
    if run false solver <> first then failwith "different verdict or row count")
    [(module Recovery.Extracted : Recovery.RECOVERY); (module Alternative)]
