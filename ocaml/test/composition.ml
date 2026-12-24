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
        match solve a b, solve b c with
        | Some ab, Some bc ->
            let ac = experiment p a c in
            let joined = ok (Decoder.compose ac ab bc) in
            require (accepted ac (Decoder (Decoder.rows joined))) "transitive composition"
        | _ -> ())))

let () =
  comparisons (); populations (); laws ();
  List.iter algebra Solvers.all
