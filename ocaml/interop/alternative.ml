open Recovery

let recover experiment =
  (* Each class seen so far has one representative. All histories seen
     in that class agree with its target. *)
  let rec scan classes = function
    | [] ->
        Decoder (List.rev_map (fun (_, record, target) -> record, target) classes)
    | history :: rest ->
        let record = experiment.observe history in
        let target = experiment.target history in
        let matches (_, key, _) = experiment.equal_record key record in
        match List.find_opt matches classes with
        | None -> scan ((history, record, target) :: classes) rest
        | Some (first, _, expected) ->
            if experiment.equal_target expected target then scan classes rest
            else Conflict (first, history)
  in
  scan [] experiment.histories
