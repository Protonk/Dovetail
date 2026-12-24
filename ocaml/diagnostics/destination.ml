(* Client experiment. The destination supplies query keys, including every
   spelling. Each lookup uses the comparison stored by its own decoder. *)
open Observation

type ('h, 'a, 'b) failure =
  | Missing_first of 'h
  | Missing_second of 'h
  | Disagreement of 'h * 'h
  | Rejected of ('h, 'a, 'b) Recovery.error

let ( let* ) = Result.bind

let propose e answer =
  let rec visit rows = function
    | [] ->
        Result.map_error (fun error -> Rejected error)
          (Decoder.validate e (List.rev_map snd rows))
    | h :: rest ->
        let key = e.Recovery.observe h in
        let* reply = answer h key in
        match List.find_opt (fun (_, (old, _)) -> e.equal_record key old) rows with
        | None -> visit ((h, (key, reply)) :: rows) rest
        | Some (first, (_, prior)) ->
            if e.equal_target reply prior then visit rows rest
            else Error (Disagreement (first,h))
  in
  visit [] e.histories

let ask missing d key = Option.to_result ~none:missing (Decoder.lookup d key)

let pair_on e ab ac =
  propose e (fun h key ->
    let* b = ask (Missing_first h) ab key in
    let* c = ask (Missing_second h) ac key in
    Ok (b,c))

let compose_on e ab bc =
  propose e (fun h key ->
    let* b = ask (Missing_first h) ab key in
    ask (Missing_second h) bc b)

let ok = function Ok value -> value | Error _ -> failwith "unexpected rejection"
let check e d = ok (Recovery.check e (Recovery.Decoder (Decoder.rows d)))
let int = { read = Fun.id; equal = Int.equal }
let parity = { int with equal = (fun a b -> a mod 2 = b mod 2) }
let file members = { members; same = Int.equal }

let pairing () =
  let p = file [0;1] in
  let exact = ok (Decoder.validate (experiment p int int) [0,0; 1,1]) in
  let aliases = ok (Decoder.validate (experiment p parity int) [2,0; 3,1]) in
  let dest = experiment (file [1;0;1]) parity (pair int int) in
  (match Decoder.pair dest aliases exact with
   | Error (Decoder.Missing_middle 2) -> ()
   | _ -> failwith "left-key join should miss alias 2");
  let both = ok (pair_on dest aliases exact) in
  check dest both;
  check dest (ok (pair_on dest exact aliases));
  if Decoder.rows both <> [1,(1,1); 0,(0,0)] then failwith "destination order";
  (* The first key already covers the last history under parity. Exact
     lookup still has to answer on its spelling before we collapse rows. *)
  let more = experiment (file [0;1;2]) parity (pair parity parity) in
  (match pair_on more aliases exact with
   | Error (Missing_second 2) -> ()
   | _ -> failwith "skipped a destination alias");
  (match pair_on more exact aliases with
   | Error (Missing_first 2) -> ()
   | _ -> failwith "missed the missing first input");
  let extended = ok (Decoder.validate (experiment (file [0;1;2]) int int)
                       [0,0; 1,1; 2,2]) in
  check more (ok (pair_on more aliases extended));
  (* Disagreement of the supplied tables only suggests a conflict. Check
     the two histories against the actual destination before reporting one. *)
  let strict = { more with equal_target = (pair int int).equal } in
  let constant = { strict with target = (fun _ -> 0,0) } in
  match pair_on strict aliases extended, pair_on constant aliases extended with
  | Error (Disagreement (0,2)), Error (Disagreement (0,2)) ->
      let candidate = Recovery.Conflict (0,2) in
      ok (Recovery.check strict candidate);
      (match Recovery.check constant candidate with
       | Error (Recovery.Equal_targets _) -> ()
       | _ -> failwith "disagreement alone cannot establish a conflict")
  | _ -> failwith "different replies at equivalent destination keys"

let sequence () =
  let full = experiment (file [0;1]) int int in
  let first = ok (Decoder.validate full [0,0; 1,1]) in
  let empty = experiment (file []) int int in
  check empty (ok (compose_on empty first first));
  let small = experiment (file [0;0]) int int in
  let second = ok (Decoder.validate small [0,0]) in
  (match Decoder.compose small first second with
   | Error (Decoder.Missing_middle 1) -> ()
   | _ -> failwith "expected irrelevant middle query");
  check small (ok (compose_on small first second));
  (match compose_on full first second with
   | Error (Missing_second 1) -> ()
   | _ -> failwith "required middle reading missing");
  let via = ok (Decoder.validate (experiment (file [0;1]) int parity) [0,2; 1,3]) in
  (match compose_on full via first with
   | Error (Missing_second 0) -> ()
   | _ -> failwith "exact middle rejected equivalent reply 2");
  let flexible = ok (Decoder.validate (experiment (file [0;1]) parity int) [0,0; 1,1]) in
  check full (ok (compose_on full via flexible));
  let reversed = { int with read = (fun x -> 1 - x) } in
  let incompatible = ok (Decoder.validate (experiment (file [0;1]) int reversed) [0,1; 1,0]) in
  match compose_on full first incompatible with
  | Error (Rejected (Recovery.Wrong_target (0,1))) -> ()
  | _ -> failwith "a total join bypassed destination validation"

let () =
  pairing ();
  sequence ();
  print_endline "Checked destination pairing and composition using supplied tables."
