(* Compare the packet with live readings. Each contributor supplies a
   private list of accepted spellings. *)
open Observation

let camera_jobs = ["AAABBB"; "AABABB"; "AABBAB"; "ABABAB"]
let bench_jobs = ["ababab"; "aabbab"; "aababb"; "aaabbb"]
let same x y = String.equal (String.lowercase_ascii x) (String.lowercase_ascii y)
let jobs members = { members; same }
let ok = function Ok x -> x | Error _ -> failwith "unexpected rejection"

let record members instrument =
  let read h =
    if not (List.exists (String.equal h) members) then failwith "outside provider list";
    instrument.read h
  in
  Recording.take { instrument with read } members

(* Check coverage separately before checking agreement. Concatenation
   alone could let one list fill holes in the other. *)
let compare_live p members instrument submitted =
  let live = record members instrument in
  let replay rows = ok (Recording.replay p ~equal:instrument.equal rows) in
  let measured = replay live in
  ignore (replay submitted);
  (match Recording.replay p ~equal:instrument.equal (submitted @ live) with
   | Ok _ -> ()
   | Error (Recording.Disagree ((h,_),_)) -> failwith ("live disagreement for " ^ h)
   | Error (Recording.Missing _) -> failwith "lost a covered class");
  measured

let local_row solver e members h =
  let part = ok (restrict e members) in
  let module Solver = (val solver : Recovery.RECOVERY) in
  match Solver.recover part with
  | Recovery.Conflict _ -> failwith "local table expected"
  | Recovery.Decoder rows ->
      let witnessed = ok (Witness.attach part rows) in
      List.find (fun row -> same row.Witness.history h) witnessed

let () =
  let p = jobs camera_jobs in
  let photo = compare_live p camera_jobs (Optics.photo 3) Packet.photographs in
  let width = compare_live p bench_jobs Rings.instrument Packet.apertures in
  let face = forget Face.instrument ~map:Face.show ~equal:String.equal in
  let face = compare_live p bench_jobs face Packet.faces in
  ok (Recovery.check (experiment p photo width) (Recovery.Decoder Packet.widths));
  let e = experiment p photo face in
  let left = local_row (module Recovery.Reference) e ["AAABBB"; "AABABB"] "AABABB" in
  let right = local_row (module Recovery.Extracted) e ["AABBAB"; "ABABAB"] "AABBAB" in
  let check_row produced submitted =
    if not (same produced.Witness.history submitted.Witness.history &&
            photo.equal produced.key submitted.key && face.equal produced.reply submitted.reply)
    then failwith "witnessed row changed"
  in
  check_row left Packet.left;
  check_row right Packet.right;
  ok (Recovery.check e (ok (Witness.conflict e left right)));
  print_endline "Live measurements agree with the packet. Both local face tables passed."
