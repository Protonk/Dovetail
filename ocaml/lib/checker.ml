open Contract

type ('r, 't) row = { key : 'r; reply : 't; mutable used : bool }

let check_decoder experiment entries =
  (* Private marks, in proposal order. Only the first row of each key
     class can be used. Keep conversion tail-recursive on older OCaml. *)
  let rows = List.rev_map (fun (key, reply) -> { key; reply; used = false })
      (List.rev entries) in
  let finish () =
    match List.find_opt (fun row -> not row.used) rows with
    | None -> Ok ()
    | Some row ->
        (* An observed key must have a used representative. It follows
           that this row duplicates one, or its key was never observed. *)
        let matches r = r.used && experiment.equal_record row.key r.key in
        if List.exists matches rows then Error (Duplicate_record row.key)
        else Error (Unobserved_record row.key)
  in
  let rec visit = function
    | [] -> finish ()
    | h :: rest ->
        let record = experiment.observe h in
        match List.find_opt (fun row -> experiment.equal_record record row.key) rows with
        | None -> Error (Uncovered_history h)
        | Some row ->
            if experiment.equal_target (experiment.target h) row.reply
            then (row.used <- true; visit rest)
            else Error (Wrong_target (h, row.reply))
  in
  visit experiment.histories

let check experiment = function
  | Conflict (left, right) ->
      (* A proposed witness can be another representative of a history.
         Only the listed representatives are inputs to the two measurements. *)
      let resolve candidate =
        List.find_opt (experiment.equal_history candidate) experiment.histories
      in
      (match resolve left, resolve right with
       | None, _ -> Error (Missing_history left)
       | _, None -> Error (Missing_history right)
       | Some h, Some k ->
           if not (experiment.equal_record (experiment.observe h) (experiment.observe k))
           then Error (Different_records (h, k))
           else if experiment.equal_target (experiment.target h) (experiment.target k)
           then Error (Equal_targets (h, k))
           else Ok ())
  | Decoder entries -> check_decoder experiment entries
