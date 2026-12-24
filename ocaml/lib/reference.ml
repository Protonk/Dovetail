open Contract

let recover experiment =
  (* Keep the first witness of each record class, newest class first.
     Every history seen so far agrees with its witness on the target. *)
  let rec visit classes = function
    | [] ->
        Decoder (List.rev_map (fun (_, record, target) -> record, target) classes)
    | history :: rest ->
        let record = experiment.observe history in
        let target = experiment.target history in
        let matches (_, other, _) = experiment.equal_record record other in
        match List.find_opt matches classes with
        | None -> visit ((history, record, target) :: classes) rest
        | Some (witness, _, earlier) ->
            if experiment.equal_target target earlier then visit classes rest
            else Conflict (witness, history)
  in
  visit [] experiment.histories
