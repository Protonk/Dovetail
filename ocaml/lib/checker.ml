open Contract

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
  | Decoder entries ->
      let observations =
        List.map (fun h -> h, experiment.observe h) experiment.histories
      in
      (* Check both directions of coverage. Even after finding an entry for
         one history, later histories in its class can contradict the reply. *)
      let rec check_histories = function
        | [] -> Ok ()
        | (h, record) :: rest ->
            let matches (key, _) = experiment.equal_record record key in
            (match List.find_opt matches entries with
             | None -> Error (Uncovered_history h)
             | Some (_, reply) ->
                 if experiment.equal_target (experiment.target h) reply
                 then check_histories rest
                 else Error (Wrong_target (h, reply)))
      in
      let rec check_entries = function
        | [] -> check_histories observations
        | (key, _) :: rest ->
            let same = experiment.equal_record key in
            if List.exists (fun (other, _) -> same other) rest
            then Error (Duplicate_record key)
            else if List.exists (fun (_, record) -> same record) observations
            then check_entries rest
            else Error (Unobserved_record key)
      in
      check_entries entries
