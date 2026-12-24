open Observation
open Alternatives

let ok = function Ok x -> x | Error _ -> failwith "unexpected rejection"
let modulo n x y = Int.equal (x mod n) (y mod n)
let file = {
  Recovery.histories = [0;1;3;6;1;0];
  equal_history = modulo 10;
  observe = (function (0|1|3|6) as h -> h | _ -> failwith "unlisted alias");
  equal_record = modulo 3;
  target = Fun.id;
  equal_target = modulo 10;
}

let supplied solver =
  let rows = ok (propose solver file) in
  let d = ok (validate file rows) in
  if List.length (lookup d 9) <> 3 || List.length (lookup d 4) <> 1 ||
     List.length (lookup d 8) <> 0 then failwith "alternative counts";
  let empty = { file with histories = [] } in
  ignore (ok (validate empty (ok (propose solver empty))))

module Bogus = struct
  let recover e = match e.Recovery.histories with
    | x :: _ -> Recovery.Conflict (x,x)
    | [] -> Recovery.Decoder []
end

let () =
  supplied (module Recovery.Reference);
  supplied (module Recovery.Extracted);
  (match propose (module Bogus) file with
   | Error (Recovery.Equal_targets (0,0)) -> ()
   | _ -> failwith "accepted a conflict for a constant target");
  let row h = { Witness.history = h + 10; key = h + 3; reply = h + 10 } in
  let short = [row 3; row 1; row 0] in
  (* A checked split needs only two conflicting replies at record 0. *)
  ignore (ok (Split.validate file { settled = [1,1]; conflicts = [10,13] }));
  (match validate file short with
   | Error (Invalid_table (Recovery.Uncovered_history 6)) -> ()
   | _ -> failwith "lost third alternative");
  let all = row 6 :: short in
  let d = ok (validate file all) in
  (match lookup d 12 with
   | [{ history = 6; key = 9; reply = 16 }; { history = 3; _ }; { history = 0; _ }] -> ()
   | _ -> failwith "expected resolved members in submission order");
  (match validate file (all @ [{ Witness.history = 0; key = 0; reply = 0 }]) with
   | Error (Invalid_table (Recovery.Duplicate_record (0,0))) -> ()
   | _ -> failwith "equivalent pair submitted twice");
  (match validate file ({ (row 6) with history = 9 } :: short) with
   | Error (Invalid_row (Recovery.Missing_history 9)) -> ()
   | _ -> failwith "accepted unlisted witness");
  match validate file ({ (row 6) with history = 3 } :: short) with
  | Error (Invalid_row (Recovery.Wrong_target (3,16))) -> ()
  | _ -> failwith "complete set of pairs with a false witness"
