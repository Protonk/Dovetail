type 'h population = { members : 'h list; same : 'h -> 'h -> bool }
type ('h, 'a) t = { read : 'h -> 'a; equal : 'a -> 'a -> bool }

module Witness = Witness

module Split = Split

module Alternatives = Alternatives

let experiment p a b = {
  Recovery.histories = p.members;
  equal_history = p.same;
  observe = a.read;
  equal_record = a.equal;
  target = b.read;
  equal_target = b.equal;
}

let refines (module Solver : Recovery.RECOVERY) p a b =
  Solver.recover (experiment p a b)

let equivalent solver p a b =
  let forward = refines solver p a b in
  let backward = refines solver p b a in
  forward, backward

let pair a b = {
  read = (fun h -> a.read h, b.read h);
  equal = (fun (x, y) (u, v) -> a.equal x u && b.equal y v);
}

let restrict (e : (_, _, _) Recovery.experiment) requests =
  let rec select members = function
    | [] -> Ok { e with histories = List.rev members }
    | x :: rest ->
        match List.find_opt (e.equal_history x) e.histories with
        | None -> Error x
        | Some h -> select (h :: members) rest
  in
  select [] requests

let forget a ~map ~equal = { read = (fun h -> map (a.read h)); equal }

type 'a violation =
  | Not_reflexive of 'a
  | Not_symmetric of 'a * 'a
  | Not_transitive of 'a * 'a * 'a

let check_equivalence equal sample =
  let rec all test = function
    | [] -> Ok ()
    | x :: rest ->
        match test x with
        | Ok () -> all test rest
        | Error _ as failure -> failure
  in
  let ( let* ) = Result.bind in
  let* () = all (fun x ->
    if equal x x then Ok () else Error (Not_reflexive x)) sample in
  let* () = all (fun x -> all (fun y ->
    if equal x y && not (equal y x) then Error (Not_symmetric (x, y))
    else Ok ()) sample) sample in
  all (fun x -> all (fun y ->
    if not (equal x y) then Ok ()
    else all (fun z ->
      if equal y z && not (equal x z) then Error (Not_transitive (x, y, z))
      else Ok ()) sample) sample) sample

module Decoder = struct
  type ('a, 'b) t = { rows : ('a * 'b) list; decode : 'a -> 'b option }

  let validate e rows =
    Result.map (fun () -> { rows; decode = Recovery.lookup e rows })
      (Recovery.check e (Recovery.Decoder rows))

  let rows d = d.rows
  let lookup d = d.decode

  type ('h, 'a, 'b, 'c) composition_error =
    | Missing_middle of 'b
    | Invalid_result of ('h, 'a, 'c) Recovery.error

  let restrict e d =
    (* A destination comparison can merge old keys. Mark every matching
       row so that validation still sees any duplicates, in proposal order. *)
    let pending = List.rev_map (fun row -> row, ref false) (rows d) in
    let remaining = ref (List.length pending) in
    let rec mark = function
      | [] -> ()
      | _ when !remaining = 0 -> ()
      | h :: rest ->
          let reading = e.Recovery.observe h in
          List.iter (fun ((key, _), seen) ->
            if not !seen && e.equal_record reading key then begin
              seen := true;
              decr remaining
            end) pending;
          mark rest
    in
    mark e.histories;
    let retained = List.fold_left (fun acc (row, seen) ->
      if !seen then row :: acc else acc) [] pending in
    validate e retained

  let join destination first combine =
    let rec visit acc = function
      | [] ->
          Result.map_error (fun error -> Invalid_result error)
            (validate destination (List.rev acc))
      | (x, y) :: rest ->
          match combine x y with
          | Error _ as failure -> failure
          | Ok z -> visit ((x, z) :: acc) rest
    in
    visit [] (rows first)

  let compose ac ab bc =
    join ac ab (fun _ y ->
      match lookup bc y with
      | None -> Error (Missing_middle y)
      | Some z -> Ok z)

  let pair destination ab ac =
    join destination ab (fun x y ->
      match lookup ac x with
      | None -> Error (Missing_middle x)
      | Some z -> Ok (y, z))
end

module Recording = struct
  type ('h, 'a) rows = ('h * 'a) list

  type ('h, 'a) error =
    | Missing of 'h
    | Disagree of ('h * 'a) * ('h * 'a)

  let take a histories =
    List.rev (List.rev_map (fun h -> h, a.read h) histories)

  let replay p ~equal rows =
    let same = p.same in
    let matches h (k, _) = same h k in
    let rec audit accepted = function
      | [] ->
          let read h =
            match List.find_opt (matches h) accepted with
            | Some (_, value) -> value
            | None -> invalid_arg "Observation.Recording.replay: history outside population"
          in
          Ok { read; equal }
      | h :: rest when List.exists (matches h) accepted -> audit accepted rest
      | h :: rest ->
          match List.find_opt (matches h) rows with
          | None -> Error (Missing h)
          | Some ((_, x) as first) ->
              let differs ((_, y) as row) = matches h row && not (equal x y) in
              match List.find_opt differs rows with
              | Some other -> Error (Disagree (first, other))
              | None -> audit ((h, x) :: accepted) rest
    in
    audit [] p.members
end
