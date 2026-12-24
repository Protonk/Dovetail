(* For small finite inputs build the mathematical relation explicitly.
   Quantify over all pairs, independently of each solver and the checker. *)
open Recovery

(* Negative control. This solver ignores every disagreement on targets. *)
module Credulous : RECOVERY = struct
  let recover e = Reference.recover { e with equal_target = (fun _ _ -> true) }
end

let require condition msg = if not condition then failwith msg

let cross xs ys =
  List.concat_map (fun x -> List.map (fun y -> x, y) ys) xs

let rec words alphabet n use =
  if n = 0 then use []
  else words alphabet (n - 1) (fun tail ->
    List.iter (fun head -> use (head :: tail)) alphabet)

let enumeration () =
  let files = ref 0 and proposals = ref 0 and rejected = ref 0 in
  let labels = [0; 1; 2] in
  let entries = cross labels labels in
  let inspect rows =
    incr files;
    let e = {
      histories = rows; observe = fst; target = snd;
      equal_history = (fun (r, a) (s, b) -> r = s && a = b);
      equal_record = Int.equal; equal_target = Int.equal
    } in
    let conflicts =
      List.filter (fun ((r,a), (s,b)) -> r = s && a <> b) (cross rows rows) in
    let possible = conflicts = [] in
    (* Here all values are integers. The graph is just the set of distinct
       (key, answer) pairs. A table cannot repeat even an identical entry. *)
    let graph = List.sort_uniq Stdlib.compare rows in
    let valid = function
      | Conflict (x,y) -> List.mem (x,y) conflicts
      | Decoder table -> possible && List.sort Stdlib.compare table = graph
    in
    let n = List.length rows in
    let u = List.length (List.sort_uniq Int.compare (List.map fst rows)) in
    let test ~bounded (module S : RECOVERY) =
      let calls = ref 0 in
      let count x y = incr calls; Int.equal x y in
      let result = S.recover { e with equal_record = count } in
      if bounded then require (!calls <= n * u) "record comparison bound exceeded";
      require (valid result) "answer differs from graph";
      require (Result.is_ok (check e result)) "checker rejected solver";
      match result with
      | Conflict _ -> ()
      | Decoder table ->
          List.iter (fun r ->
            require (lookup e table r = List.assoc_opt r graph) "lookup differs from graph")
            (3 :: labels)
    in
    List.iter (test ~bounded:true) Solvers.supplied;
    List.iter (test ~bounded:false) Solvers.candidates;
    if not possible then begin
      let answer = Credulous.recover e in
      require (not (valid answer)) "graph accepted a false decoder";
      require (Result.is_error (check e answer)) "checker accepted a false decoder";
      incr rejected
    end;
    if n <= 3 then begin
      let inspect_answer answer =
        incr proposals;
        require (Result.is_ok (check e answer) = valid answer) "checker disagrees with graph"
      in
      for n = 0 to 3 do
        words entries n (fun table -> inspect_answer (Decoder table))
      done;
      List.iter (fun (x,y) -> inspect_answer (Conflict (x,y))) (cross entries entries)
    end
  in
  for n = 0 to 5 do words entries n inspect done;
  require (!files = 66430 && !proposals = 738820) "incomplete enumeration";
  (* Each word of keys admits three target choices per distinct key.
     Across lengths 0..5 this gives 1 + 9 + 63 + 333 + 1359 + 4869 good lists. *)
  require (!rejected = 59796) "missed negative control";
  Printf.printf "%d solvers on %d lists, checker on %d proposals. Rejected %d false decoders.\n"
    (List.length Solvers.all) !files !proposals !rejected

(* Histories use the canonical labels 0 and 1. Proposals can also use
   2 and 3 for either coordinate. Reduce to the canonical graph, retaining
   every proposed row so that even equivalent duplicates must fail. *)
let quotient () =
  let proposals = ref 0 and decoders = ref 0 and conflicts = ref 0 in
  let labels = [0; 1] and representatives = [0; 1; 2; 3] in
  let entries = cross representatives representatives in
  let same x y = x mod 2 = y mod 2 in
  let reduce (r, a) = r mod 2, a mod 2 in
  let inspect rows =
    let e = {
      histories = rows; observe = fst; target = snd;
      equal_history = (fun (r, a) (s, b) -> same r s && same a b);
      equal_record = same; equal_target = same
    } in
    let check_verdict answer valid =
      incr proposals;
      require (Result.is_ok (check e answer) = valid) "checker disagrees with quotient"
    in
    let graph = List.sort_uniq Stdlib.compare rows in
    let ambiguous r = List.mem (r, 0) graph && List.mem (r, 1) graph in
    let possible = not (List.exists ambiguous labels) in
    let table entries =
      let valid = possible && List.sort Stdlib.compare (List.map reduce entries) = graph in
      check_verdict (Decoder entries) valid;
      (match Observation.Witness.attach e entries with
       | Error _ -> require (not valid) "rejected valid witness table"
       | Ok rows ->
           require valid "witnesses attached to an invalid table";
           List.iter2 (fun (key,reply) (row : (_,_,_) Observation.Witness.row) ->
             require ((row.key,row.reply) = (key,reply) &&
                      row.history = reduce (key,reply)) "wrong row representative";
             require (Observation.Witness.check_row e row = Ok row.history)
               "witness did not check on its file") entries rows);
      if valid then begin
        incr decoders;
        List.iter (fun key ->
          let reply = Option.map (fun a -> a mod 2) (lookup e entries key) in
          require (reply = List.assoc_opt (key mod 2) graph) "lookup disagrees with quotient")
          representatives
      end
    in
    for n = 0 to 3 do words entries n table done;
    List.iter (fun (x, y) ->
      let r, a = reduce x and s, b = reduce y in
      let valid = r = s && a <> b && ambiguous r in
      check_verdict (Conflict (x, y)) valid;
      let row (key,reply) = { Observation.Witness.history = key,reply; key; reply } in
      require (Result.is_ok (Observation.Witness.conflict e (row x) (row y)) = valid)
        "witnessed conflict disagrees with quotient";
      if valid then incr conflicts) (cross entries entries)
  in
  for n = 0 to 3 do words (cross labels labels) n inspect done;
  (* 85 lists, each with 1 + 16 + 256 + 4096 tables and 256 witness pairs.
     Good lists have 0, 1 or 2 keys in 1, 12 or 32 cases, respectively.
     The other 40 lists have one ambiguous key, each with 2*4*4 witnesses. *)
  require (!proposals = 393125 && !decoders = 1073 && !conflicts = 1280)
    "incomplete quotient enumeration";
  Printf.printf "Modulo two, %d proposals yielded %d decoders and %d conflicts.\n"
    !proposals !decoders !conflicts

(* Deliberately opaque histories. The comparison laws ignore the extra
   bit in each record and target. Functional values cannot be compared
   by structural equality. *)
let opaque () =
  let wrap n () = n in
  let equal n x y = x () mod n = y () mod n in
  let run histories target classes =
    let e = {
      histories = List.map wrap histories;
      observe = (fun h -> wrap (h () mod 4));
      target = (fun h -> wrap (target (h ())));
      equal_history = equal 8; equal_record = equal 2; equal_target = equal 2
    } in
    List.iter (fun (module S : RECOVERY) ->
      let result = S.recover e in
      require (Result.is_ok (check e result)) "bad opaque evidence";
      let open Observation in
      let split = Result.get_ok (Split.propose (module S) e) in
      let d = Result.get_ok (Split.validate e split) in
      let rows = Result.get_ok (Alternatives.propose (module S) e) in
      let report = Result.get_ok (Alternatives.validate e rows) in
      List.iter (fun h ->
        let key = wrap (h () + 2) in
        match Split.classify d key, Alternatives.lookup report key with
        | Split.Settled x, [row] when e.equal_target x row.reply -> ()
        | Split.Open, [a;b] when not (e.equal_target a.reply b.reply) -> ()
        | _ -> failwith "opaque split and alternatives disagree") e.histories;
      match result, classes with
      | Conflict _, None -> ()
      | Decoder t, Some n when List.length t = n ->
          List.iter (fun h ->
            match lookup e t (wrap (h () + 2)) with
            | Some answer when e.equal_target answer (e.target h) -> ()
            | _ -> failwith "opaque lookup failed") e.histories
      | _ -> failwith "opaque verdict") Solvers.all
  in
  run [] Fun.id (Some 0);
  run [0; 2; 8; 2] (fun _ -> 5) (Some 1);
  run [0; 2; 1; 3; 8] Fun.id (Some 2);
  run [0; 2; 1; 8] (fun h -> h / 2) None;
  run [0; 2; 1; 3; 8] (fun h -> h / 2) None

let constant () =
  let e = {
    histories = [1; 1; 2]; observe = (fun _ -> ()); target = Fun.id;
    equal_history = Int.equal; equal_record = Unit.equal; equal_target = Int.equal
  } in
  List.iter (fun (module S : RECOVERY) ->
    let expect x n =
      let out = S.recover x in
      require (Result.is_ok (check x out)) "bad constant evidence";
      match out, n with
      | Decoder table, Some k when List.length table = k -> ()
      | Conflict _, None -> ()
      | _ -> failwith "constant verdict"
    in
    expect e None;
    expect { e with histories = [1; 1] } (Some 1);
    expect { e with target = (fun _ -> 0) } (Some 1)) Solvers.all

(* The recipient asks for classes of histories. An independent oracle
   records which bits were reported for each class, ignoring repetitions. *)
let recordings () =
  let count = ref 0 in
  let values = [0;1;2;3] in
  let same h k = h mod 2 = k mod 2 in
  let inspect rows =
    let bits = List.map (fun (h,x) -> h mod 2, x mod 2) rows in
    let covered h = List.mem (h,0) bits <> List.mem (h,1) bits in
    let request members =
      incr count;
      let p = { Observation.members; same } in
      let result = Observation.Recording.replay p ~equal:same rows in
      require (Result.is_ok result = List.for_all covered members)
        "replay disagrees with submitted bits";
      match result with
      | Ok a ->
          List.iter (fun h ->
            let expected = snd (List.find (fun (k,_) -> same h k) rows) in
            require (a.read (h + 2) = expected) "wrong first reading") members
      | Error (Missing h) ->
          require (List.mem h members && not (List.mem_assoc h bits)) "false omission"
      | Error (Disagree (((h,x) as left), ((k,y) as right))) ->
          require (List.mem left rows && List.mem right rows && List.mem (h mod 2) members
                   && same h k && not (same x y)) "false disagreement"
    in
    for n = 0 to 3 do words [0;1] n request done
  in
  for n = 0 to 3 do words (cross values values) n inspect done;
  require (!count = 65535) "incomplete recording enumeration";
  Printf.printf "Checked %d combinations of recordings and requests.\n" !count

(* Here a history is its own (key, reply) pair. Build the expected
   relation as a set before consulting the two evidence checkers. *)
let partial () =
  let open Observation in
  let files = ref 0 and splits = ref 0 and alternatives = ref 0 in
  let cells = cross [0;1] [0;1] in
  let proposals = cross cells cells in
  let every alphabet bound f =
    for n = 0 to bound do words alphabet n f done
  in
  let inspect histories =
    incr files;
    let e = { histories; observe = fst; target = snd; equal_history = (=);
              equal_record = Int.equal; equal_target = Int.equal } in
    let graph = List.sort_uniq compare histories in
    let ambiguous k = List.mem (k,0) graph && List.mem (k,1) graph in
    let todo (k,_) = ambiguous k in
    let settled = List.filter (fun h -> not (todo h)) graph in
    let conflict (((k,x) as h), ((l,y) as g)) =
      List.mem h graph && List.mem g graph && k = l && x <> y
    in
    let test_split raw =
      let valid = List.sort compare raw.Split.settled = settled &&
        List.for_all conflict raw.conflicts &&
        List.for_all (fun k -> not (ambiguous k) ||
          List.exists (fun ((r,_),_) -> k = r) raw.conflicts) [0;1] in
      let result = Split.validate e raw in
      require (Result.is_ok result = valid) "split disagrees with graph";
      match result with
      | Error _ -> ()
      | Ok d ->
          require (Split.outstanding d = List.filter todo histories) "wrong work order";
          List.iter (fun k ->
            let status = if ambiguous k then Split.Open else
              match List.assoc_opt k graph with
              | None -> Split.Unseen | Some v -> Split.Settled v in
            require (Split.classify d k = status) "wrong status") [0;1;2]
    in
    let test_answers raw =
      let valid = List.for_all (fun r -> r.Witness.history = (r.key,r.reply)) raw &&
        List.sort compare (List.map (fun r -> r.Witness.history) raw) = graph in
      let result = Alternatives.validate e raw in
      require (Result.is_ok result = valid) "alternatives disagree with graph";
      match result with
      | Error _ -> ()
      | Ok d -> List.iter (fun key ->
          let expected = List.filter (fun r -> r.Witness.key = key) raw in
          require (Alternatives.lookup d key = expected) "lost an alternative") [0;1;2]
    in
    every cells 2 (fun settled -> every proposals 2 (fun conflicts ->
      incr splits; test_split { Split.settled; conflicts }));
    every proposals 3 (fun rows ->
      incr alternatives;
      test_answers (List.map (fun (history,(key,reply)) ->
        { Witness.history; key; reply }) rows));
    List.iter (fun solver ->
      let split = Result.get_ok (Split.propose solver e) in
      let answers = Result.get_ok (Alternatives.propose solver e) in
      require (Result.is_ok (Split.validate e split)) "solver split rejected";
      require (Result.is_ok (Alternatives.validate e answers)) "solver report rejected";
      test_split split; test_answers answers) Solvers.all
  in
  every cells 4 inspect;
  require (!files = 341 && !splits = 1954953 && !alternatives = 1489829)
    "incomplete partial recovery enumeration";
  Printf.printf "Checked %d splits and %d alternative reports on %d files.\n"
    !splits !alternatives !files

let () = enumeration (); quotient (); opaque (); constant (); recordings (); partial ()
