(* The recipient knows the intended screen states. Check all submissions
   without running a solver or trusting a contributor's list of jobs. *)
open Observation

let same a b = String.equal (String.lowercase_ascii a) (String.lowercase_ascii b)
let screens = { members = ["a";"b";"c";"d";"e";"f";"a"]; same }
let column entries =
  { read = (fun h -> List.assoc h entries); equal = String.equal }

let label = column [
  "a","Continue"; "b","Continue"; "c","Continue";
  "d","Cancel"; "e","Cancel"; "f","Help"]
let action = column [
  "a","pay"; "b","pay"; "c","confirm";
  "d","discard"; "e","back"; "f","manual"]

let ok = function Ok x -> x | Error _ -> failwith "unexpected rejection"

let () =
  let e = experiment screens label action in
  let split = match Split.validate e Evidence.split with
    | Ok d -> d
    | Error _ -> failwith "invalid split"
  in
  let all = match Alternatives.validate e Evidence.alternatives with
    | Ok d -> d
    | Error _ -> failwith "incomplete or invalid alternatives"
  in
  let pending = { screens with members = Split.outstanding split } in
  let rows = Context.respond pending.members in
  let headings = ok (Recording.replay pending ~equal:String.equal rows) in
  let combined = experiment pending (pair label headings) action in
  let follow = ok (Decoder.validate combined Evidence.joint) in
  List.iter (fun h ->
    let key = label.read h in
    let reply = match Split.classify split key with
      | Split.Settled value -> value
      | Split.Open -> Option.get (Decoder.lookup follow (combined.observe h))
      | Split.Unseen -> failwith "unseen label on a scheduled screen"
    in
    if not (action.equal reply (action.read h)) then failwith "wrong action")
    screens.members;
  (* A heading alone loses the distinction between Continue and Cancel. *)
  ok (Recovery.check (experiment pending headings action) (Conflict ("A","D")));

  (* One witness per distinct answer omits b. A contributor who measured
     only those witnesses would appear to resolve every submitted example. *)
  let examples key =
    List.map (fun row -> row.Witness.history) (Alternatives.lookup all key)
  in
  let small = examples "Continue" @ examples "Cancel" in
  let partial = Context.respond small in
  (match Recording.replay pending ~equal:String.equal partial with
   | Error (Recording.Missing "b") -> ()
   | _ -> failwith "accepted an incomplete work order");
  let changed = List.map (fun (h,x) -> h, if same h "b" then "Address" else x) rows in
  let weaker = ok (Recording.replay pending ~equal:String.equal changed) in
  let attempt = experiment pending (pair label weaker) action in
  ok (Recovery.check (ok (restrict attempt small)) (Decoder Evidence.joint));
  ok (Recovery.check attempt (Conflict ("b","c")));
  Printf.printf "Checked %d follow-ups. Testing only the examples missed the b/c conflict.\n"
    (List.length pending.members)
