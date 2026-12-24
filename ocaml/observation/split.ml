type ('h, 'r, 't) raw = {
  settled : ('r * 't) list;
  conflicts : ('h * 'h) list;
}

let ( let* ) = Result.bind

(* Recovery.check accepts aliases. Resolve against this particular file
   before using a witness as an input to a measurement. *)
let conflict_key e x y =
  let* () = Recovery.check e (Recovery.Conflict (x, y)) in
  match List.find_opt (e.Recovery.equal_history x) e.histories with
  | None -> Error (Recovery.Missing_history x)
  | Some member -> Ok (e.observe member)

let propose (module Solver : Recovery.RECOVERY) e =
  let rec search conflicts file =
    match Solver.recover file with
    | Recovery.Decoder settled as answer ->
        let* () = Recovery.check file answer in
        Ok { settled; conflicts = List.rev conflicts }
    | Recovery.Conflict (x, y) ->
        let* key = conflict_key file x y in
        let keep h = not (file.equal_record (file.observe h) key) in
        let histories = List.filter keep file.histories in
        search ((x,y) :: conflicts) { file with histories }
  in
  search [] e

type 't status = Settled of 't | Open | Unseen

type ('h, 'r, 't) t = {
  classify : 'r -> 't status;
  outstanding : 'h list;
}

let validate e { settled; conflicts } =
  let rec collect keys = function
    | [] -> Ok keys
    | (x,y) :: rest ->
        let* key = conflict_key e x y in
        collect (key :: keys) rest
  in
  let* keys = collect [] conflicts in
  let equal_record = e.Recovery.equal_record in
  let is_open key = List.exists (equal_record key) keys in
  let outstanding, histories =
    List.partition (fun h -> is_open (e.observe h)) e.histories in
  let* () = Recovery.check { e with histories } (Recovery.Decoder settled) in
  let lookup = Recovery.lookup e settled in
  let classify key =
    if is_open key then Open
    else match lookup key with
      | Some reply -> Settled reply
      | None -> Unseen
  in
  Ok { classify; outstanding }

let classify d = d.classify
let outstanding d = d.outstanding
