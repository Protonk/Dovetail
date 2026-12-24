(* Hold the photographs fixed and vary what counts as the same necklace.
   Distinct observable decks can give the same target. *)
open Recovery

let necklaces (module S : RECOVERY) =
  let examine width allow_mirror classes targets =
    let e = Experiment.microscope ~width ~allow_mirror in
    let answer = S.recover e in
    match check e answer, answer with
    | Ok (), Decoder table ->
        let add seen (_, value) =
          if List.exists (e.equal_target value) seen then seen else value :: seen
        in
        let different = List.fold_left add [] table in
        if List.length table <> classes || List.length different <> targets then
          failwith "Row count and target count"
    | _ -> failwith "Expected a valid necklace decoder"
  in
  examine 2 true 3 3;
  examine 4 true 4 3;
  examine 4 false 4 4

(* The caller's equality laws do real work. With a nontransitive target
   test a single representative can pass each comparison independently. *)
let broken_equality () =
  let e = {
    histories = [1; 0; 2]; observe = (fun _ -> ()); target = Fun.id;
    equal_history = Int.equal; equal_record = Unit.equal;
    equal_target = (fun x y -> x = y || x = 1 || y = 1)
  } in
  let guess = Decoder [(), 1] and rival = Conflict (0, 2) in
  match check e guess, check e rival with
  | Ok (), Ok () -> print_endline "Outside the contract, a nontransitive test admits both answers."
  | _ -> failwith "Expected both local checks to pass with this broken comparison"

let () =
  List.iter necklaces [(module Reference); (module Extracted); (module Alternative)];
  broken_equality ()
