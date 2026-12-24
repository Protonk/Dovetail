(* A clockwise microscope photographs a necklace from every bead.
   Can the unordered pile of photographs identify the necklace?
   Try Experiment.run (module Recovery.Reference) or any RECOVERY. *)
open Recovery

type necklace = Necklace of string

let rec strings a b =
  let prepend bead = List.map (fun tail -> bead ^ tail) in
  if a = 0 then [String.make b 'B']
  else if b = 0 then [String.make a 'A']
  else prepend "A" (strings (a - 1) b) @ prepend "B" (strings a (b - 1))

let rotations word =
  let n = String.length word in
  let twice = word ^ word in
  List.init n (fun start -> String.sub twice start n)

let reverse word =
  let n = String.length word in
  String.init n (fun i -> word.[n - 1 - i])

let microscope ~width ~allow_mirror =
  let photograph word = String.sub word 0 (min width (String.length word)) in
  let sorted = List.sort String.compare in
  let same x y = String.equal x y || List.mem y (rotations x) in
  { histories = strings 3 3;
    observe = (fun word -> List.map photograph (rotations word));
    target = (fun word -> Necklace word);
    equal_history = String.equal;
    equal_record = (fun left right -> sorted left = sorted right);
    equal_target = (fun (Necklace x) (Necklace y) ->
      same x y || (allow_mirror && same (reverse x) y)) }

let run (module Solver : RECOVERY) =
  let test width allow_mirror expected_rows =
    let e = microscope ~width ~allow_mirror in
    let answer = Solver.recover e in
    if check e answer <> Ok () then failwith "Invalid evidence";
    match answer, expected_rows with
    | Conflict (x, y), None ->
        Printf.printf "Width %d cannot distinguish %s and %s.\n" width x y
    | Decoder rows, Some count when List.length rows = count ->
        let try_deck word =
          match lookup e rows (List.rev (e.observe word)) with
          | Some t when e.equal_target t (e.target word) -> ()
          | _ -> failwith "Reordering the photographs broke recovery"
        in
        List.iter try_deck e.histories;
        if lookup e rows [] <> None then failwith "Unexpected empty deck";
        Printf.printf "Width %d recovers %d necklaces%s.\n" width count
          (if allow_mirror then " up to reflection" else " up to rotation")
    | _ -> failwith "Unexpected recovery result"
  in
  test 2 true (Some 3);
  test 3 false None;
  test 4 false (Some 4)
