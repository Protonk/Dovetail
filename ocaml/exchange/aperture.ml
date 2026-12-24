(* On a nonempty binary ring with fewer than 2*k of each colour, at most
   one run of each colour can fill a width-k photograph. Both colours
   must occur. Use only the photographs, with their multiplicities. *)
let from_photos = function
  | [] -> invalid_arg "empty deck"
  | first :: _ as deck ->
      let k = String.length first in
      if k = 0 then invalid_arg "zero width";
      let count ch =
        let pure = String.make k ch in
        List.fold_left (fun n shot -> if String.equal pure shot then n + 1 else n) 0 deck
      in
      let longest_prefix shot =
        let rec loop i =
          if i < k && Char.equal shot.[i] shot.[0] then loop (i+1) else i
        in
        loop 1
      in
      let most = max (count 'A') (count 'B') in
      if most > 0 then k + most
      else 1 + List.fold_left (fun best shot -> max best (longest_prefix shot)) 0 deck

(* Balance n beads of each colour between two runs per colour. Move one
   A from the shorter A run to the longer one. For k = 1 a run may vanish. *)
let collision n =
  let u = n / 2 and v = n - n / 2 in
  let word shift =
    String.make (v + shift) 'A' ^ String.make v 'B' ^
    String.make (u - shift) 'A' ^ String.make u 'B'
  in
  word 0, word 1

let () =
  let open Observation in
  let open Necklaces in
  for n = 1 to 6 do
    let population = { six with members = Experiment.strings n n } in
    let k = n / 2 + 1 in
    let read = photo k in
    List.iter (fun word ->
      if Some (from_photos (read.read word)) <> aperture.read word then
        failwith "window predicted by photographs") population.members;
    for width = 1 to k - 1 do
      let x,y = collision n in
      let e = experiment population (photo width) aperture in
      if Result.is_error (Recovery.check e (Conflict (x,y))) then
        failwith "claimed collision did not survive"
    done
  done;
  (* Validate the ten-row table on the actual enlarged population. *)
  let a = photo 3 in
  let keys = List.fold_left (fun seen h ->
    let key = a.read h in
    if List.exists (a.equal key) seen then seen else key :: seen) [] more.members in
  let rows = List.map (fun key -> key, Some (from_photos key)) keys in
  match Decoder.validate (experiment more a aperture) rows with
  | Ok d when List.length (Decoder.rows d) = 10 ->
      print_endline "Aperture checked from the photographs on all 90 rings."
  | _ -> failwith "invalid aperture table"
