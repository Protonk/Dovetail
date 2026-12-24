(* The recipient uses just the measurements, conventions and raw proposals. *)
open Observation
open Strip_evidence

let require b msg = if not b then failwith msg
let ok = function Ok x -> x | Error _ -> failwith "rejected strip evidence"
let population n = { members = Experiment.strings n n; same = String.equal }
let rotation = Optics.rotation
let stock = Stock.instrument
let face = Face.instrument
let both = pair stock face
let p = population 4

let small_orders () =
  let check n words =
    let rows = List.map (fun word -> both.read word, rotation.read word) words in
    ok (Recovery.check (experiment (population n) both rotation) (Decoder rows))
  in
  check 1 ["AB"];
  check 2 ["AABB"; "ABAB"];
  List.iter (fun (word, pieces) ->
    require (stock.equal (stock.read word) pieces) "cut across the seam")
    ["", ([],[]); "AAA", ([3],[]); "AABBA", ([3],[2]); "ABABA", ([1;2],[1;1])];
  List.iter (fun word ->
    require (face.equal (face.read word) Face.Tie) "uniform face")
    [""; "AAAA"; "BBBB"]

let check_proposals () =
  let check a answer = ok (Recovery.check (experiment p a rotation) answer) in
  check stock stock_alone;
  check face face_alone;
  check (pair stock Face.coarse) stock_alone;
  check (pair Stock.coarse face) face_alone;
  let identify = experiment p both rotation in
  let d = match Decoder.validate identify four with
    | Error (Recovery.Wrong_target _) -> failwith "wrong target in four"
    | result -> ok result
  in
  let inverse = List.map (fun (key, word) -> word, key) four in
  ok (Recovery.check (experiment p rotation both) (Decoder inverse));
  (* A change of convention must be caught even if all keys are present. *)
  let flip = function Face.Keep -> Face.Turn | Turn -> Keep | Tie -> Tie in
  let swapped = List.map (fun ((pieces,side),word) -> (pieces, flip side), word) four in
  (match Decoder.validate identify swapped with
   | Error (Recovery.Wrong_target _) -> ()
   | _ -> failwith "accepted reversed face convention");
  ok (Recovery.check (experiment (population 3) both rotation) (Decoder three));
  let more = { p with members = p.members @ (population 5).members } in
  (match Recovery.check (experiment more both rotation) five with
   | Error (Recovery.Equal_targets _) -> failwith "equal targets in five"
   | result -> ok result);
  d

(* The submitted words encode two microscope tables. Deliberately
   change both the order of rows and the order within each deck. *)
let use_photos d =
  let photo = Optics.photo 4 in
  let piles = List.map (fun ((pieces,_),Experiment.Necklace h) ->
    photo.read h, pieces) four in
  let faces = List.rev_map (fun ((_,side),Experiment.Necklace h) ->
    List.rev (photo.read h), side) four in
  let a = ok (Decoder.validate (experiment p photo stock) piles) in
  let b = ok (Decoder.validate (experiment p photo face) faces) in
  let joint = ok (Decoder.pair (experiment p photo both) a b) in
  let e = experiment p photo rotation in
  let full = ok (Decoder.compose e joint d) in
  let ties = List.filter (fun h -> face.equal (face.read h) Face.Tie) p.members in
  let smaller = ok (restrict e ties) in
  let trimmed = ok (Decoder.restrict smaller full) in
  require (List.length (Decoder.rows trimmed) = 6) "six tied classes";
  require (Option.is_none (Decoder.lookup trimmed (photo.read "AAABABBB")))
    "key outside the restriction";
  List.iter (fun h ->
    match Decoder.lookup trimmed (List.rev (photo.read h)) with
    | Some x when rotation.equal x (rotation.read h) -> ()
    | _ -> failwith "restricted lookup") ties

let recode pop rows cuts sides =
  let a = forget stock ~map:cuts ~equal:stock.equal in
  let b = forget face ~map:sides ~equal:face.equal in
  let recoded = List.map (fun ((key,side),word) -> (cuts key,sides side), word) rows in
  ok (Recovery.check (experiment pop (pair a b) rotation) (Decoder recoded))

let compress () =
  (* These two cutting lists never occur with the same face on eight beads. *)
  let merge = function [1;3], [1;3] -> [4], [4] | key -> key in
  let shorter = forget stock ~map:merge ~equal:stock.equal in
  ok (Recovery.check (experiment p shorter stock) (Conflict ("AAAABBBB","AAABABBB")));
  recode p four merge Fun.id;
  (* On six beads either reduction works alone. Together they lose a class. *)
  let six = population 3 in
  let cuts = function [1;2], [1;2] -> [3], [3] | key -> key in
  let sides = function Face.Tie -> Face.Keep | x -> x in
  recode six three cuts Fun.id;
  recode six three Fun.id sides;
  let reduced = pair (forget stock ~map:cuts ~equal:stock.equal)
                     (forget face ~map:sides ~equal:face.equal) in
  ok (Recovery.check (experiment six reduced rotation) (Conflict ("AAABBB","AABABB")))

let () =
  small_orders ();
  use_photos (check_proposals ());
  compress ();
  print_endline "Checked the strip evidence, paired photographs and six-class restriction."
