type ('h, 'r, 't) raw = ('h, 'r, 't) Witness.row list

let paired e =
  { Recovery.histories = e.Recovery.histories;
    equal_history = e.equal_history;
    observe = (fun h -> e.observe h, e.target h);
    equal_record = (fun (a,b) (x,y) -> e.equal_record a x && e.equal_target b y);
    target = (fun _ -> ());
    equal_target = Unit.equal }

let ( let* ) = Result.bind

let propose (module Solver : Recovery.RECOVERY) e =
  let file = paired e in
  match Solver.recover file with
  | Recovery.Decoder entries ->
      let* rows = Witness.attach file entries in
      let unpack { Witness.history; key = key,reply; reply = () } =
        { Witness.history; key; reply } in
      Ok (List.rev (List.rev_map unpack rows))
  | Recovery.Conflict (x,y) as proposal ->
      (* The target is constant. Even an observed pair cannot conflict. *)
      match Recovery.check file proposal with
      | Error _ as failure -> failure
      | Ok () -> Error (Recovery.Equal_targets (x,y))

type ('h, 'r, 't) t = { rows : ('h, 'r, 't) raw; equal : 'r -> 'r -> bool }

type ('h, 'r, 't) error =
  | Invalid_row of ('h, 'r, 't) Recovery.error
  | Invalid_table of ('h, 'r * 't, unit) Recovery.error

let validate e raw =
  let rec resolve rows entries = function
    | [] ->
        let* () = Result.map_error (fun err -> Invalid_table err)
          (Recovery.check (paired e) (Recovery.Decoder (List.rev entries))) in
        Ok { rows = List.rev rows; equal = e.equal_record }
    | row :: rest ->
        let* history = Result.map_error (fun err -> Invalid_row err)
          (Witness.check_row e row) in
        let entry = (row.key, row.reply), () in
        resolve ({ row with history } :: rows) (entry :: entries) rest
  in
  resolve [] [] raw

let lookup d key =
  List.filter (fun row -> d.equal row.Witness.key key) d.rows
