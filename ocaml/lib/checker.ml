open Contract

type ('r, 't) row = { key : 'r; reply : 't; mutable used : bool }

let check_decoder experiment entries =
  (* Marks belong to this check alone. A hit proves the row occurs, but
     another history with the same record still needs its own target check. *)
  let check_rows rows =
    let rec visit = function
      | [] ->
          (match List.find_opt (fun row -> not row.used) rows with
           | None -> Ok ()
           | Some row -> Error (Unobserved_record row.key))
      | h :: rest -> search h (experiment.observe h) rest rows
    and search h record rest = function
      | [] -> Error (Uncovered_history h)
      | row :: later ->
          if not (experiment.equal_record record row.key)
          then search h record rest later
          else if not (experiment.equal_target (experiment.target h) row.reply)
          then Error (Wrong_target (h, row.reply))
          else (row.used <- true; visit rest)
    in
    visit experiment.histories
  in
  (* Compare each pair of keys once. Restoring the proposed order lets
     clients put frequent records first. No history list is copied. *)
  let rec prepare reversed = function
    | [] -> check_rows (List.rev reversed)
    | (key, reply) :: rest ->
        if List.exists (fun (other, _) -> experiment.equal_record key other) rest
        then Error (Duplicate_record key)
        else prepare ({ key; reply; used = false } :: reversed) rest
  in
  prepare [] entries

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
