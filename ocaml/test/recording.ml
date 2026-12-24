open Observation
open Recording

let require b reason = if not b then failwith reason
let ok = function Ok x -> x | Error _ -> failwith "unexpected recording defect"
let parity x y = Int.equal (x mod 2) (y mod 2)

let capture () =
  let calls = ref [] in
  let read h =
    calls := h :: !calls;
    match h with 0 | 1 -> h + 10 | _ -> failwith "outside contributor scope"
  in
  let source = { read; equal = Int.equal } in
  let rows = take source [0;1;1] in
  require (rows = [0,10; 1,11; 1,11] && List.rev !calls = [0;1;1]) "capture order";
  let file = { members = [3;2;3]; same = parity } in
  let saved = ok (replay file ~equal:source.equal rows) in
  let e = experiment file saved saved in
  require (e.histories = [3;2;3] && saved.read 3 = 11 && saved.read 2 = 10)
    "recipient representatives";
  ignore (ok (Decoder.validate e [10,10; 11,11]));
  require (List.length !calls = 3) "replay remeasured the contributor"

let scope () =
  let file = { members = [2;2]; same = parity } in
  let rows = [1,91; 4,8; 1,92; 0,6] in
  let saved = ok (replay file ~equal:parity rows) in
  require (saved.read 2 = 8 && saved.equal 8 6) "first equivalent reading";
  let reverse = ok (replay file ~equal:parity (List.rev rows)) in
  require (reverse.read 2 = 6) "representative follows submission order";
  (match saved.read 1 with
   | exception Invalid_argument _ -> ()
   | _ -> failwith "stray class leaked through replay");
  (match replay file ~equal:Int.equal rows with
   | Error (Disagree ((4,8),(0,6))) -> ()
   | _ -> failwith "lost original disagreement");
  let larger = { file with members = [3;2] } in
  (match replay larger ~equal:Int.equal rows with
   | Error (Disagree ((1,91),(1,92))) -> ()
   | _ -> failwith "first intended class");
  (match replay larger ~equal:Int.equal [4,8; 0,6] with
   | Error (Missing 3) -> ()
   | _ -> failwith "missing recipient representative");
  let empty = { file with members = [] } in
  let none = ok (replay empty ~equal:Int.equal rows) in
  ignore (ok (Decoder.validate (experiment empty none none) []))

(* Neither histories nor readings admit polymorphic comparison. *)
let callbacks () =
  let at_zero f g = Int.equal (f 0) (g 0) in
  let file = { members = [Fun.id]; same = at_zero } in
  let rows = [(fun _ -> 0), Fun.id; Fun.id, (fun _ -> 0)] in
  let a = ok (replay file ~equal:at_zero rows) in
  require (a.read Fun.id 7 = 7) "first callback representative";
  let e = experiment file a a in
  ignore (ok (Decoder.validate e [Fun.id, Fun.id]))

let () =
  capture ();
  scope ();
  callbacks ()
