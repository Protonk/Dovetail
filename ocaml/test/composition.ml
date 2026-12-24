open Observation

let require b msg = if not b then failwith msg
let ok = function Ok v -> v | Error _ -> failwith "unexpected rejection"
let accepted e a = Result.is_ok (Recovery.check e a)
let table e rows = ok (Decoder.validate e rows)
let int = { read = Fun.id; equal = Int.equal }
let parity x y = x mod 2 = y mod 2
let mod2 = { int with equal = parity }
let all members = { members; same = Int.equal }

let comparisons () =
  let file = all [0;1] in
  let exact = experiment file int int and coarse = experiment file mod2 int in
  let rows = [0,0; 1,1] in
  let narrow = table exact rows and wide = table coarse rows in
  require (Decoder.lookup narrow 2 = None && Decoder.lookup wide 2 = Some 0)
    "same rows, different validated comparisons";
  require (Recovery.lookup coarse (Decoder.rows narrow) 2 = Some 0)
    "raw lookup permits a change of convention";
  require (Result.is_error (Decoder.validate exact [0,1; 1,0])) "unvalidated decoder";
  let aliases = table (experiment file int mod2) [0,2; 1,3] in
  let joined = ok (Decoder.compose exact aliases wide) in
  require (Decoder.lookup joined 1 = Some 1) "equivalent middle readings";
  (match Decoder.compose exact aliases narrow with
   | Error (Decoder.Missing_middle 2) -> ()
   | _ -> failwith "incompatible middle convention");
  let reversed = { int with read = (fun h -> 1 - h) } in
  let other = table (experiment file reversed int) [0,1; 1,0] in
  (match Decoder.compose exact narrow other with
   | Error (Decoder.Invalid_result (Recovery.Wrong_target _)) -> ()
   | _ -> failwith "a total join gave the wrong answers");
  let empty = experiment (all []) int int in
  let none = table empty [] in
  require (Decoder.rows (ok (Decoder.compose empty none none)) = []) "empty join"

let transport () =
  let file = all [0;1] in
  let exact = experiment file int int and coarse = experiment file mod2 int in
  let source = table exact [1,1; 0,0] and aliases = table coarse [2,0; 3,1] in
  let joined = ok (Decoder.compose coarse source source) in
  require (Decoder.lookup joined 2 = Some 0) "destination comparison";
  let small = ok (restrict exact [0]) and large = experiment (all [0;1;2]) int int in
  let one = table small [0,0] in
  (match Decoder.compose small source one with
   | Error (Decoder.Missing_middle 1) -> ()
   | _ -> failwith "lookup precedes destination validation");
  ignore (ok (Decoder.compose small (ok (Decoder.restrict small source)) one));
  (match Decoder.compose small source source with
   | Error (Decoder.Invalid_result (Recovery.Unobserved_record 1)) -> ()
   | _ -> failwith "extra joined key");
  (match Decoder.compose large source source with
   | Error (Decoder.Invalid_result (Recovery.Uncovered_history 2)) -> ()
   | _ -> failwith "missing joined key");
  require (Decoder.rows (ok (Decoder.restrict (ok (restrict coarse [1])) aliases)) = [3,1])
    "retain an equivalent key";
  require (Decoder.rows (ok (Decoder.restrict coarse source)) = [1,1; 0,0])
    "retain order";
  (match Decoder.restrict large source with
   | Error (Recovery.Uncovered_history 2) -> ()
   | _ -> failwith "enlarged domain");
  let joint = experiment file mod2 (pair int int) in
  let paired = ok (Decoder.pair joint source aliases) in
  require (Decoder.rows paired = [1,(1,1); 0,(0,0)] &&
           Decoder.lookup paired 3 = Some (1,1)) "pair by equivalent key";
  (match Decoder.pair joint aliases source with
   | Error (Decoder.Missing_middle 2) -> ()
   | _ -> failwith "missing shared key");
  let reversed = { int with read = (fun h -> 1 - h) } in
  let destination = experiment file int (pair int reversed) in
  (match Decoder.pair destination source source with
   | Error (Decoder.Invalid_result (Recovery.Wrong_target (h, (y,z)))) ->
       let b,c = destination.target h in
       require (int.equal b y && not (reversed.equal c z)) "second half disagrees"
   | _ -> failwith "wrong paired target");
  let empty = experiment (all []) int int in
  let none = ok (Decoder.restrict empty source) in
  require (Decoder.rows (ok (Decoder.pair (experiment (all []) int (pair int int)) none none)) = [])
    "empty restriction and pair"

let pruning () =
  (* Count source reads separately from target reads. Use the old filter as
     an oracle for both row representatives and the checker's error payload. *)
  let reads = ref 0 and targets = ref 0 in
  let source = { int with read = (fun x -> incr reads; x) } in
  let reply = { int with read = (fun x -> incr targets; x mod 2) } in
  let keys = List.init 512 Fun.id in
  let full = experiment (all keys) source reply in
  let d = table full (List.map (fun x -> x, x mod 2) keys) in
  let check e decoder old_reads expected_reads expected_targets =
    let rows = Decoder.rows decoder in
    let observed (key, _) =
      List.exists (fun h -> e.Recovery.equal_record (e.observe h) key) e.histories
    in
    reads := 0;
    let reference = Decoder.validate e (List.filter observed rows) in
    require (!reads = old_reads) "reference measurement count";
    reads := 0;
    targets := 0;
    let result = Decoder.restrict e decoder in
    require (!reads = expected_reads && !targets = expected_targets)
      "streaming measurement count";
    require (Result.map Decoder.rows result = Result.map Decoder.rows reference)
      "restriction differs from filter then validate";
    result
  in
  ignore (ok (check full d 131840 1024 512));
  ignore (ok (check (ok (restrict full [0;511])) d 1025 4 2));
  ignore (ok (check (ok (restrict full [])) d 0 0 0));
  let two = table (experiment (all [0;2]) int reply) [2,0; 0,0] in
  let merged = experiment (all [0]) { source with equal = parity } reply in
  (match check merged two 3 2 1 with
   | Error (Recovery.Duplicate_record 0) -> ()
   | _ -> failwith "destination merged both old keys");
  let aliases = table (experiment (all [0;1]) mod2 reply) [3,1; 2,0] in
  let repeated = { merged with histories = [0;0;1;0] } in
  let saved = ok (check repeated aliases 8 7 4) in
  require (Decoder.rows saved = [3,1; 2,0] && Decoder.lookup saved 5 = Some 1)
    "retain aliases in original order with destination comparison";
  (match check { repeated with equal_record = Int.equal } aliases 9 5 0 with
   | Error (Recovery.Uncovered_history 0) -> ()
   | _ -> failwith "destination distinguishes the old representatives");
  let wrong = { merged with target = (fun x -> incr targets; x + 1) } in
  match check wrong two 3 2 1 with
  | Error (Recovery.Wrong_target (0,0)) -> ()
  | _ -> failwith "first target error precedes duplicate diagnosis"

let populations () =
  let e = experiment (all [0;1;2]) mod2 int in
  let small = ok (restrict e [0;1]) and singleton = ok (restrict e [0;0]) in
  let rows = [0,0; 1,1] and rival = Recovery.Conflict (0,2) in
  require (accepted small (Decoder rows) && not (accepted e (Decoder rows)))
    "enlargement lost recovery";
  require (accepted e rival && not (accepted small rival)) "removed witness";
  require (not (accepted singleton (Decoder rows)) &&
           accepted singleton (Decoder [0,0])) "prune unobserved keys";
  let left = ok (restrict e [0;1]) and right = ok (restrict e [2]) in
  require (accepted left (Decoder rows) && accepted right (Decoder [2,2]) &&
           not (accepted e (Decoder ((2,2) :: rows)))) "bad partition";
  let guarded = { int with read = (function 0 | 1 as x -> x | _ -> failwith "unlisted") } in
  let p = { members = [0;1]; same = parity } in
  let old = experiment p guarded guarded in
  let sub = ok (restrict old [3;2;3]) in
  require (sub.histories = [1;0;1] && accepted sub (Decoder rows)) "resolve listed members";
  match restrict e [0;9;8] with
  | Error 9 -> ()
  | _ -> failwith "first missing history"

let laws () =
  let xs = [0;1;2] in
  let near x y = x = y || x = 1 || y = 1 in
  let constant = { read = (fun _ -> ()); equal = Unit.equal } in
  let e = experiment (all xs) constant { int with equal = near } in
  require (accepted e (Decoder [(),1]) && accepted e (Conflict (0,2))) "nontransitive";
  require (check_equivalence near [0;1] = Ok () &&
           check_equivalence near xs = Error (Not_transitive (0,1,2))) "finite audit";
  require (check_equivalence ( <> ) xs = Error (Not_reflexive 0)) "reflexivity";
  require (check_equivalence ( <= ) xs = Error (Not_symmetric (0,1))) "symmetry";
  require (check_equivalence parity xs = Ok () &&
           check_equivalence parity [] = Ok ()) "equivalence";
  let unlawful = forget mod2 ~map:Fun.id ~equal:Int.equal in
  require (accepted (experiment (all xs) mod2 unlawful) (Conflict (0,2))) "bad forgetting";
  let bit = forget mod2 ~map:(fun x -> x mod 2 = 1) ~equal:Bool.equal in
  require (accepted (experiment (all xs) mod2 bit) (Decoder [0,false; 1,true]) &&
           accepted (experiment (all xs) bit mod2) (Decoder [false,2; true,1]))
    "different representations of one partition"

(* All five partitions of three elements. Every history gets a different
   raw integer even when its reading agrees with another's. *)
let partitions =
  List.map (fun labels ->
    { read = (fun i -> List.nth labels i + 3*i); equal = (fun a b -> a mod 3 = b mod 3) })
    [[0;0;0]; [0;0;1]; [0;1;0]; [0;1;1]; [0;1;2]]

let algebra solver =
  let p = all [0;1;2] in
  let inspect a b answer =
    let e = experiment p a b in
    require (accepted e answer) "invalid refinement evidence";
    match answer with Recovery.Decoder rows -> Some (table e rows) | Conflict _ -> None
  in
  let solve a b = inspect a b (refines solver p a b) in
  let holds a b = Option.is_some (solve a b) in
  let mutual a b =
    let f,g = equivalent solver p a b in
    let forward = inspect a b f and backward = inspect b a g in
    Option.is_some forward && Option.is_some backward
  in
  let each f = List.iter f partitions in
  each (fun a ->
    require (holds a a && mutual (pair a a) a) "reflexivity and idempotence";
    each (fun b ->
      let same = List.for_all (fun i -> List.for_all (fun j ->
        a.equal (a.read i) (a.read j) = b.equal (b.read i) (b.read j)) p.members) p.members in
      require (mutual a b = same && mutual b a = same) "partition";
      require (holds (pair a b) a && holds (pair a b) b &&
               mutual (pair a b) (pair b a)) "projections and commutativity";
      each (fun c ->
        require (mutual (pair (pair a b) c) (pair a (pair b c))) "associativity";
        require (holds c (pair a b) = (holds c a && holds c b)) "joint sufficiency";
        (match solve a b, solve a c with
         | Some ab, Some ac ->
             let joint = experiment p a (pair b c) in
             let paired = ok (Decoder.pair joint ab ac) in
             let sub = ok (restrict joint [2;0;2]) in
             let trimmed = ok (Decoder.restrict sub paired) in
             require (accepted sub (Decoder (Decoder.rows trimmed))) "restricted pairing"
         | _ -> ());
        match solve a b, solve b c with
        | Some ab, Some bc ->
            let ac = experiment p a c in
            let joined = ok (Decoder.compose ac ab bc) in
            require (accepted ac (Decoder (Decoder.rows joined))) "transitive composition"
        | _ -> ())))

let () =
  comparisons (); transport (); pruning (); populations (); laws ();
  List.iter algebra Solvers.all
