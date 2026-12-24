open Observation

let trial solver verbose p name source target show =
  let answer = refines solver p source target in
  if Result.is_error (Recovery.check (experiment p source target) answer) then
    failwith ("invalid evidence for " ^ name);
  match answer with
  | Recovery.Conflict (x,y) ->
      if verbose then Printf.printf "%s  conflict %s / %s\n" name x y;
      None
  | Recovery.Decoder rows ->
      if verbose then begin
        Printf.printf "%s  %d rows\n" name (List.length rows);
        Option.iter (fun display ->
          List.iter (fun (key, value) ->
            let label, word = display key value in
            Printf.printf "  %s -> %s\n" label word) rows) show
      end;
      Some (List.length rows)

let run solver verbose n =
  let p = { members = Experiment.strings n n; same = String.equal } in
  if verbose then Printf.printf "(%d,%d)  %d marked words\n" n n (List.length p.members);
  let identify name source show =
    trial solver verbose p (name ^ " -> rotation") source Necklaces.rotation show
  in
  let joint name a b left right =
    identify name (pair a b) (Some (fun (x,y) (Experiment.Necklace word) -> left x ^ " + " ^ right y, word))
  in
  let stock = identify "stock" Stock.instrument None in
  let face = identify "face" Face.instrument None in
  let cuts = identify "coarse stock" Stock.coarse None in
  let side = identify "coarse face" Face.coarse None in
  let full = joint "stock + face" Stock.instrument Face.instrument Stock.show Face.show in
  let left = joint "coarse stock + face" Stock.coarse Face.instrument Stock.show_coarse Face.show in
  let right = joint "stock + coarse face" Stock.instrument Face.coarse Stock.show Face.show_coarse in
  let both = joint "coarse stock + coarse face" Stock.coarse Face.coarse
      Stock.show_coarse Face.show_coarse in
  let mirror = trial solver verbose p "reflection -> coarse face"
      Necklaces.reflection Face.coarse None in
  let widths = List.init (2*n) (fun i ->
    let photo = Necklaces.photo (i+1) in
    let test name target =
      trial solver verbose p (Printf.sprintf "width %d -> %s" (i+1) name) photo target None
    in
    let a = test "stock" Stock.instrument in
    let b = test "face" Face.instrument in
    a,b)
  in
  [stock;face;cuts;side;full;left;right;both;mirror], widths

let check solver verbose (n, joint, reflections, stock_min, face_min) =
  let outcomes, widths = run solver verbose n in
  let expected = [None;None;None;None;joint;None;None;None;Some reflections] in
  if outcomes <> expected then failwith "strip verdict or class count changed";
  List.iteri (fun i (stock,face) ->
    if Option.is_some stock <> (i+1 >= stock_min) ||
       Option.is_some face <> (i+1 >= face_min) then
      failwith "strip width threshold changed") widths

let () =
  let cases = [4,Some 10,8,3,4; 3,Some 4,3,2,4; 5,None,16,3,6] in
  List.iter (fun case ->
    check (module Recovery.Reference) true case;
    check (module Recovery.Extracted) false case;
    check (module Alternative) false case) cases
