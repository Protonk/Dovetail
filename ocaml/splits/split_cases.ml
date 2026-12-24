open Observation.Split

let ok = function Ok x -> x | Error _ -> failwith "unexpected rejection"
let require b msg = if not b then failwith msg
let modulo n x y = Int.equal (x mod n) (y mod n)

(* Class 0 has three replies, class 1 has two, and class 2 has equivalent
   replies. Only listed spellings may be measured. *)
let file members =
  let listed h =
    if not (List.mem h members) then failwith "measured an unlisted alias";
    h
  in
  { Recovery.histories = members; equal_history = modulo 10;
    observe = listed; equal_record = modulo 3;
    target = (fun h -> if listed h = 5 then 12 else h);
    equal_target = modulo 10 }

let full = file [4;2;6;3;5;0;4;1;6]
let pending = [4;6;3;0;4;1;6]

let supplied solver =
  let raw = ok (propose solver full) in
  let d = ok (validate full raw) in
  require (List.length raw.conflicts = 2 && List.length raw.settled = 1)
    "remove each entire open class";
  require (outstanding d = pending) "work list order and multiplicities";
  require (classify d 9 = Open && classify d 7 = Open) "open aliases";
  (match classify d 11 with
   | Settled x when full.equal_target x 2 -> ()
   | _ -> failwith "settled alias");
  let small = file [5;2] in
  let simple = ok (validate small (ok (propose solver small))) in
  require (outstanding simple = [] && classify simple 0 = Unseen)
    "a file with no conflicts";
  let only = file [0;3;6] in
  let open_file = ok (validate only (ok (propose solver only))) in
  require (outstanding open_file = only.histories && classify open_file 1 = Unseen)
    "one conflict class leaves no decoder rows";
  let empty = file [] in
  let none = ok (validate empty (ok (propose solver empty))) in
  require (classify none 0 = Unseen && outstanding none = []) "empty file"

let submissions () =
  let raw = { settled = [8,22]; conflicts = [10,13; 14,11; 16,10] } in
  let d = ok (validate full raw) in
  require (outstanding d = pending && classify d 2 = Settled 22)
    "retain reply representative and accept two witnesses for one key";
  (match validate full { raw with conflicts = [10,13] } with
   | Error (Recovery.Uncovered_history 4) -> ()
   | _ -> failwith "a hidden open class");
  (match validate full { raw with settled = [8,22; 9,0] } with
   | Error (Recovery.Unobserved_record 9) -> ()
   | _ -> failwith "settled and open overlap");
  (match validate full { raw with settled = [8,23] } with
   | Error (Recovery.Wrong_target (2,23)) -> ()
   | _ -> failwith "accepted incorrect reply");
  (match validate full { raw with conflicts = (0,1) :: raw.conflicts } with
   | Error (Recovery.Different_records (0,1)) -> ()
   | _ -> failwith "accepted conflict across keys");
  (match validate full { raw with conflicts = (2,5) :: raw.conflicts } with
   | Error (Recovery.Equal_targets (2,5)) -> ()
   | _ -> failwith "accepted equivalent replies as different");
  (match validate (file [2;5]) raw with
   | Error (Recovery.Missing_history 10) -> ()
   | _ -> failwith "trusted a witness after restriction");
  let smaller = file [0;3;2;5] in
  let local = ok (propose (module Recovery.Reference) smaller) in
  match validate full local with
  | Error (Recovery.Uncovered_history 4) -> ()
  | _ -> failwith "trusted the contributor's smaller population"

module False_conflict = struct
  let recover e =
    match e.Recovery.histories with
    | x :: _ -> Recovery.Conflict (x,x)
    | [] -> Recovery.Decoder []
end

module Stops_early = struct
  let recover e =
    if List.length e.Recovery.histories < List.length full.histories
    then Recovery.Decoder []
    else Recovery.Reference.recover e
end

let () =
  List.iter supplied [(module Recovery.Reference); (module Recovery.Extracted)];
  submissions ();
  (match propose (module False_conflict) full with
   | Error (Recovery.Equal_targets (4,4)) -> ()
   | _ -> failwith "peeled an unchecked conflict");
  match propose (module Stops_early) full with
  | Error (Recovery.Uncovered_history 4) -> ()
  | _ -> failwith "failed to check the final decoder"
