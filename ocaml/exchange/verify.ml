(* Check the supplied evidence with no call to a recovery solver. *)
open Observation

let ok = function Ok d -> d | Error _ -> failwith "rejected evidence"
let conflict p a b x y = ok (Recovery.check (experiment p a b) (Conflict (x,y)))

let walls () =
  let open Room in
  let w = West.instrument and s = South.instrument in
  let bay = West.coarse and column = South.coarse in
  let origin = 0,0,0 in
  conflict positions w floor origin (1,0,0);
  conflict positions s floor origin (0,1,0);
  conflict positions bay floor origin (1,0,0);
  conflict positions column floor origin (0,1,0);
  conflict positions bay w origin (0,0,1);
  conflict positions column s origin (0,0,1);
  conflict positions (pair w reflected) floor origin (2,0,0);
  (* One row per ground site for the coarsened pair, two for the full pair. *)
  let ground = List.init 9 (fun i -> (i / 3, i mod 3, 0)) in
  let verify a sites =
    let entries = List.map (fun h -> a.read h, floor.read h) sites in
    ok (Recovery.check (experiment positions a floor) (Decoder entries))
  in
  verify (pair w s) positions.members;
  verify (pair w column) positions.members;
  verify (pair bay s) positions.members;
  verify (pair bay column) ground;
  let inverse = List.map (fun (x,y,_) -> (x,y), (y,x)) ground in
  ok (Recovery.check (experiment positions floor (pair bay column)) (Decoder inverse));
  conflict positions floor (pair w s) origin (0,0,1)

let necklaces () =
  let open Necklaces in
  let p2 = photo 2 and p3 = photo 3 and p4 = photo 4 in
  let a,b,c,d = "AAABBB","AABABB","AABBAB","ABABAB" in
  let witness key target seeds =
    let rows = List.map (fun h -> key.read h, target.read h) seeds in
    ok (Decoder.validate (experiment six key target) rows)
  in
  let first = witness p4 rotation [a;b;c;d] in
  let second = witness rotation reflection [a;b;c;d] in
  let third = witness reflection aperture [a;b;d] in
  let join x y target = ok (Decoder.compose (experiment six p4 target) x y) in
  let mirrored = join first second reflection in
  let widths = join mirrored third aperture in
  let proposed = Decoder.rows widths in
  if List.length proposed <> 4 then failwith "lost a record class";
  ok (Recovery.check (experiment six p4 aperture) (Decoder proposed));
  List.iter (fun h ->
    match Decoder.lookup widths (List.rev (p4.read h)) with
    | Some value when aperture.equal value (aperture.read h) -> ()
    | _ -> failwith "lookup after reordering") six.members;
  conflict six reflection rotation b c;
  conflict six (pair p3 aperture) rotation b c;
  let short = witness p2 aperture [a;b;d] in
  let enlarged = experiment more p2 aperture in
  if Result.is_ok (Decoder.validate enlarged (Decoder.rows short)) then
    failwith "old table validated on the enlarged population";
  conflict more p2 aperture "AAABABBB" "AABBAABB";
  conflict more aperture p2 "AAABBB" "AAABABBB";
  let restricted = ok (restrict enlarged six.members) in
  ok (Recovery.check restricted (Decoder (Decoder.rows short)))

let () =
  walls (); necklaces ();
  print_endline "Checked the wall and necklace evidence without running a solver."
