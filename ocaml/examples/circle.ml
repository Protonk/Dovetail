(* When May I Stop?, pp. 6–7. The first visit tests [53,55). *)
open Recovery

let visited x = x >= 53 && x < 55

let first = {
  histories = [0; 1; 53; 54];
  observe = visited;
  target = Fun.id;
  equal_history = Int.equal;
  equal_record = Bool.equal;
  equal_target = Int.equal;
}

let with_parity = {
  first with
  observe = (fun x -> visited x, x mod 2);
  equal_record = (fun (b, p) (c, q) -> Bool.equal b c && Int.equal p q);
}

module Run (Solver : RECOVERY) = struct
  let solve e =
    let answer = Solver.recover e in
    match check e answer with
    | Ok () -> answer
    | Error _ -> failwith "Invalid circle evidence"

  let run () =
    (match solve first with
     | Conflict (x, y) ->
         Printf.printf "%d and %d both gave %b.\n" x y (visited x)
     | Decoder _ -> failwith "The first visit loses the position");
    match solve with_parity with
    | Conflict _ -> failwith "Parity separates both pairs"
    | Decoder entries ->
        List.iter (fun ((b, p), x) ->
          Printf.printf "Accepted %b, parity %d gives %d.\n" b p x) entries
end

module A = Run (Reference)
module B = Run (Extracted)
let () = A.run (); B.run ()
