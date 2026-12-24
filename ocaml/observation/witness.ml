type ('h, 'r, 't) row = { history : 'h; key : 'r; reply : 't }

let ( let* ) = Result.bind

let attach e rows =
  let* () = Recovery.check e (Recovery.Decoder rows) in
  let rec collect acc = function
    | [] -> Ok (List.rev acc)
    | (key, reply) :: rest ->
        let uses h = e.Recovery.equal_record (e.observe h) key in
        match List.find_opt uses e.histories with
        | Some history -> collect ({ history; key; reply } :: acc) rest
        | None -> Error (Recovery.Unobserved_record key)
  in
  collect [] rows

let check_row e { history; key; reply } =
  match List.find_opt (e.Recovery.equal_history history) e.histories with
  | None -> Error (Recovery.Missing_history history)
  | Some h ->
      let* () = Recovery.check { e with histories = [h] } (Recovery.Decoder [key, reply]) in
      Ok h

let conflict e left right =
  let* x = check_row e left in
  let* y = check_row e right in
  let answer = Recovery.Conflict (x, y) in
  let* () = Recovery.check e answer in
  Ok answer
