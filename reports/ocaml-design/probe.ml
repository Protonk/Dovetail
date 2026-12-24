(* Independent client of the public interfaces. Run with assertions enabled. *)
open Observation

let ok = function Ok x -> x | Error _ -> failwith "unexpected rejection"
let pop members = { members; same = Int.equal }
let exact = { read = Fun.id; equal = Int.equal }
let parity = { exact with equal = fun a b -> Int.equal (a land 1) (b land 1) }
let table p a b rows = ok (Decoder.validate (experiment p a b) rows)

let () =
  let p = pop [0;1] in
  let a = table p exact exact [0,0; 1,1] in
  let b = table p parity exact [2,0; 3,1] in
  let dst = experiment p parity (pair exact exact) in
  let ab = ok (Decoder.pair dst a b) in
  assert (Decoder.lookup ab 3 = Some (1,1));
  (match Decoder.pair dst b a with
   | Error (Decoder.Missing_middle 2) -> ()
   | _ -> failwith "expected a missing right key");
  (* Both answer on the actual listed keys. *)
  let rows = List.map (fun h ->
    let key = dst.observe h in
    key, (Option.get (Decoder.lookup b key), Option.get (Decoder.lookup a key))
  ) p.members in
  ok (Recovery.check dst (Recovery.Decoder rows));
  let moved = ok (Decoder.restrict (experiment p parity exact) a) in
  ignore (ok (Decoder.pair dst b moved));
  print_endline "pair forward accepted, reverse missed 2, listed keys accepted"

let () =
  let p = pop [0;2] in
  let source = { read = (fun _ -> ()); equal = Unit.equal } in
  let d = table p source parity [(),2] in
  let reread h = Option.get (Decoder.lookup d (source.read h)) in
  assert (parity.equal (reread 0) (parity.read 0));
  assert (not (exact.equal (reread 0) (exact.read 0)));
  ok (Recovery.check (experiment p source exact) (Recovery.Conflict (0,2)));
  let f = { read = (fun h x -> if x < 2 then x else x + h);
            equal = (fun g h -> Int.equal (g 0) (h 0) && Int.equal (g 1) (h 1)) } in
  let d = table p source f [(),f.read 2] in
  let g = Option.get (Decoder.lookup d ()) in
  assert (g 10 = 12 && f.read 0 10 = 10);
  print_endline "checked callback returned 12, original returned 10"

let () =
  let replies = { read = (fun _ -> None); equal = Option.equal Int.equal } in
  let d = table (pop [0]) exact replies [0,None] in
  (match Decoder.lookup d 0, Decoder.lookup d 1 with
   | Some None, None -> () | _ -> failwith "unexpected lookup");
  print_endline "known absent and unknown key distinguished"

(* The optional layer alone cannot make a lookup respect new aliases. *)
let () =
  let same x y = String.equal (String.lowercase_ascii x) (String.lowercase_ascii y) in
  let a = { read = Fun.id; equal = String.equal } in
  let b = { read = (fun _ -> 1); equal = Int.equal } in
  let d = table { members = ["A"]; same = String.equal } a b ["A",1] in
  let alias = { a with equal = same } in
  let p = { members = ["A";"a"]; same } in
  let adapter d = { read = (fun h -> Decoder.lookup d (alias.read h));
                    equal = Option.equal b.equal } in
  let agrees obs = obs.equal (obs.read "A") (obs.read "a") in
  assert (p.same "A" "a" && agrees alias && not (agrees (adapter d)));
  let moved = ok (Decoder.restrict (experiment p alias b) d) in
  assert (agrees (adapter moved));
  print_endline "optional lookup split aliases until destination revalidation"

let () =
  let rows = [0,0; 1,1] in
  let check members = Decoder.validate (experiment (pop members) exact exact) rows in
  let worker = Domain.spawn (fun () -> for _ = 1 to 10_000 do
      match check [0] with
      | Error (Recovery.Unobserved_record 1) -> ()
      | _ -> failwith "stray key missed"
    done) in
  for _ = 1 to 10_000 do ignore (ok (check [0;1])) done;
  Domain.join worker;
  print_endline "shared rows, two domains, 10000 expected outcomes each"

let () =
  let run second =
    let colour = { read = (function 0 -> "red" | _ -> second); equal = String.equal } in
    let one h = table (pop [h]) parity colour [h, colour.read h] in
    let e = experiment (pop [0;2]) parity colour in
    let left = Decoder.rows (one 0) and right = Decoder.rows (one 2) in
    let rejected = Recovery.check e (Recovery.Decoder (left @ right)) in
    rejected, Recovery.check e (Recovery.Decoder left), Recovery.check e (Recovery.Conflict (0,2))
  in
  (match run "red", run "blue" with
   | (Error (Recovery.Duplicate_record _), Ok (), Error (Recovery.Equal_targets _)),
     (Error (Recovery.Wrong_target _), Error (Recovery.Wrong_target _), Ok ()) -> ()
   | _ -> failwith "unexpected worker combination");
  print_endline "red/red accepted one row, red/blue accepted a conflict"

let make_lookup captures =
  let payload = Bytes.make 1_000_000 'x' in
  let weak = Weak.create 1 in
  Weak.set weak 0 (Some payload);
  let p = { members = [payload]; same = Bytes.equal } in
  let equal =
    if captures then fun x y ->
      ignore (Sys.opaque_identity payload);
      Int.equal x y
    else Int.equal
  in
  let source = { read = Bytes.length; equal } in
  let d = table p source source [1_000_000,1_000_000] in
  weak, Decoder.lookup d

let () =
  let retained captures =
    let weak, lookup = make_lookup captures in
    Gc.full_major ();
    let live = Weak.check weak 0 in
    assert (lookup 1_000_000 = Some 1_000_000);
    live
  in
  let independent = retained false and captured = retained true in
  Printf.printf "payload live with independent comparison %b, capturing comparison %b\n"
    independent captured

let () =
  (* The same order is required even for a trusted positional summary. *)
  let rows = [0,0; 1,1] in
  let first_hit table = List.find_index (fun (k,_) -> Int.equal k 0) table in
  assert (first_hit rows = Some 0 && first_hit (List.rev rows) = Some 1);
  let check members = Recovery.check (experiment (pop members) exact exact)
                        (Recovery.Decoder rows) in
  (match check [0;0] with
   | Error (Recovery.Unobserved_record 1) -> ()
   | _ -> failwith "row 1 was never exercised");
  ok (check [0;1]);
  (* Even with the same order, every row can match before every input is seen. *)
  let target = { exact with read = (fun h -> if h = 2 then 99 else h) } in
  let check members = Recovery.check (experiment (pop members) parity target)
                        (Recovery.Decoder rows) in
  ok (check [0;1]);
  (match check [0;1;2] with
   | Error (Recovery.Wrong_target (2,0)) -> ()
   | _ -> failwith "omitted occurrence matters");
  print_endline "reversed hits cover both slots, common order still needs every input"

(* Fable's inconsistent readings. This violates the callback contract.
   These outcomes describe these implementations on that input alone. *)
let () =
  let observations = {
    Recovery.histories = [(0,0,0); (0,0,1)];
    observe = (fun (_,r,_) -> r);
    target = (fun (_,_,t) -> t);
    equal_history = (fun (h,_,_) (k,_,_) -> Int.equal h k);
    equal_record = Int.equal;
    equal_target = Int.equal;
  } in
  let check = Recovery.check observations in
  let test (module Solver : Recovery.RECOVERY) =
    match Solver.recover observations with
    | Recovery.Conflict _ as answer ->
        (match check answer with
         | Error (Recovery.Equal_targets _) -> ()
         | _ -> failwith "unexpected resolution")
    | _ -> failwith "expected a conflict proposal"
  in
  test (module Recovery.Reference);
  test (module Recovery.Extracted);
  (match check (Recovery.Decoder [0,0]) with
   | Error (Recovery.Wrong_target _) -> ()
   | _ -> failwith "unexpected table verdict");
  print_endline "inconsistent readings, both conflicts and the proposed row rejected"

(* Fable's second example. A first-match lookup can hide a disagreement. *)
let () =
  let same a b = String.equal (String.lowercase_ascii a) (String.lowercase_ascii b) in
  let monday = ["u",1; "v",2; "U",2] and tuesday = ["V",20; "U",10; "V",20] in
  let first rows h = snd (List.find (fun (k,_) -> same h k) rows) in
  let p = { members = List.map fst monday; same } in
  let live = { read = (fun h -> List.assoc h monday); equal = Int.equal } in
  let replay rows = { read = first rows; equal = Int.equal } in
  let proposed = Recovery.Decoder [1,10; 2,20] in
  ok (Recovery.check (experiment p (replay monday) (replay tuesday)) proposed);
  assert (same "u" "U" && live.read "u" <> live.read "U");
  assert (not (List.mem_assoc "v" tuesday));
  let precise = { p with same = String.equal } in
  let target = { read = (function "v" -> 20 | "u" | "U" -> 10 | _ -> failwith "unlisted");
                 equal = Int.equal } in
  ok (Recovery.check (experiment precise live target) (Recovery.Conflict ("U","v")));
  print_endline "first match hid the alias, exact conflict needs new target coverage"

(* The caller chooses the population but does not thereby extend a callback. *)
exception Unlisted of string

let () =
  let same a b = String.equal (String.lowercase_ascii a) (String.lowercase_ascii b) in
  let intended = { members = ["u";"v";"u"]; same } in
  let original = { members = ["V";"U";"V"]; same } in
  let key = { read = (fun _ -> 0); equal = Int.equal } in
  let artifact = { read = (function "U" -> 10 | "V" -> 20 | x -> raise (Unlisted x));
                   equal = Int.equal } in
  let answer = Recovery.Conflict ("U","V") in
  ok (Recovery.check (experiment original key artifact) answer);
  (match Recovery.check (experiment intended key artifact) answer with
   | exception Unlisted ("u" | "v") -> ()
   | _ -> failwith "expected an unlisted callback input");
  (* Resolve each service job in the instrument's own list before measuring.
     Here we have checked that every service job has a match. *)
  let local = ok (restrict (experiment original key artifact) intended.members) in
  let read h = artifact.read (List.find (same h) local.histories) in
  ok (Recovery.check (experiment intended key {artifact with read}) answer);
  print_endline "service spelling rejected live, provider resolution succeeded"
