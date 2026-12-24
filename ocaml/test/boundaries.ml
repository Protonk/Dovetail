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

(* Equivalent records must stay in the same part. Two locally correct
   singletons can hide a conflict if partitioned by raw record value. *)
let partition () =
  let e = {
    histories = [0; 2; 1]; observe = Fun.id; target = Fun.id;
    equal_history = Int.equal;
    equal_record = (fun x y -> x mod 2 = y mod 2);
    equal_target = Int.equal
  } in
  let part histories = { e with histories } in
  let singleton h = Result.is_ok (check (part [h]) (Decoder [h, h])) in
  let conflict file = Result.is_ok (check file (Conflict (0, 2))) in
  if not (List.for_all singleton e.histories && conflict e && conflict (part [0; 2]))
  then failwith "Partition lost a conflict";
  let by_parity = { e with target = (fun x -> x mod 2) } in
  let valid histories rows =
    Result.is_ok (check { by_parity with histories } (Decoder rows))
  in
  if not (valid [0; 2] [0, 0] && valid [1] [1, 1] &&
          valid e.histories [0, 0; 1, 1])
  then failwith "Partition lost a decoder"

let exceptions () =
  let exception Callback in
  let stop _ = raise Callback in
  let expect f =
    match f () with
    | exception Callback -> ()
    | _ -> failwith "Callback exception did not propagate"
  in
  let e = {
    histories = [0; 1]; observe = (fun _ -> ()); target = Fun.id;
    equal_history = Int.equal; equal_record = Unit.equal; equal_target = Int.equal
  } in
  let unreadable = { e with equal_record = stop } in
  List.iter (fun broken ->
    List.iter (fun (module S : RECOVERY) ->
      expect (fun () -> S.recover broken)) Solvers.supplied;
    expect (fun () -> check broken (Decoder [(), 0])))
    [{ e with observe = stop }; { e with target = stop };
     unreadable; { e with equal_target = stop }];
  expect (fun () -> check { e with equal_history = stop } (Conflict (0, 1)));
  expect (fun () -> lookup unreadable [(), 0] ())

(* Regression for the current checker outside the contract. A stricter
   checker could reject this nontransitive comparison. *)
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
  List.iter necklaces Solvers.all;
  partition ();
  exceptions ();
  broken_equality ()
