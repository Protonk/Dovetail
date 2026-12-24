(* The two clocks in Client.UsingJointImage. Recover the actual time. *)
open Recovery

let clocks count = {
  histories = List.init count Fun.id;
  observe = (fun t -> t mod 6, t mod 4);
  target = Fun.id;
  equal_history = Int.equal;
  equal_record = (fun (a, b) (c, d) -> Int.equal a c && Int.equal b d);
  equal_target = Int.equal;
}

let run (module Solver : RECOVERY) count =
  let e = clocks count in
  let answer = Solver.recover e in
  match check e answer, answer with
  | Error _, _ -> failwith "Invalid clock evidence"
  | Ok (), Decoder entries when count = 12 ->
      (match lookup e entries (5, 3), lookup e entries (0, 1) with
       | Some 11, None -> print_endline "Ticks 0 through 11. (5,3) gives 11. (0,1) never occurs."
       | _ -> failwith "Unexpected readings")
  | Ok (), Conflict (x, y) when count = 24 ->
      let a, b = e.observe x in
      Printf.printf "Ticks 0 through 23. Both %d and %d give (%d,%d).\n" x y a b
  | _ -> failwith "Unexpected clock verdict"

let () =
  List.iter (fun count ->
    run (module Reference) count;
    run (module Extracted) count) [12; 24]
