open Observation

let ok = function Ok x -> x | Error _ -> failwith "unexpected rejection"

(* Workers can name jobs by aliases. Only the recipient's listed spellings
   are in the domain of its measurements. *)
let same x y = String.equal (String.lowercase_ascii x) (String.lowercase_ascii y)
let source = { read = (fun h -> if same h "w" then "u" else h); equal = same }
let reply = { read = Fun.id; equal = same }
let file members = { members; same }

let () =
  let left = experiment (file ["u";"v";"u"]) source reply in
  let right = experiment (file ["w"]) source reply in
  let first = ok (Witness.attach left ["V","v"; "U","U"]) in
  let v,u = match first with
    | [({ history = "v"; key = "V"; reply = "v" } as other);
       ({ history = "u"; key = "U"; reply = "U" } as row)] -> other,row
    | _ -> failwith "lost witnesses, row order or proposed representatives"
  in
  let w = List.hd (ok (Witness.attach right ["u","W"])) in
  (match Witness.conflict left u v with
   | Error (Recovery.Different_records _) -> ()
   | _ -> failwith "unequal replies at different keys");
  let guarded = function ("U" | "W") as h -> h | _ -> failwith "unlisted spelling" in
  let recipient = experiment (file ["U";"W"])
      { source with read = (fun h -> source.read (guarded h)) }
      { reply with read = guarded } in
  let evidence = ok (Witness.conflict recipient u w) in
  (match evidence with
   | Recovery.Conflict ("U","W") -> ok (Recovery.check recipient evidence)
   | _ -> failwith "expected listed representatives");
  (match Witness.conflict recipient u { w with history = "absent" } with
   | Error (Recovery.Missing_history "absent") -> ()
   | _ -> failwith "witness outside recipient population");
  (match Witness.conflict recipient u { w with reply = "forged" } with
   | Error (Recovery.Wrong_target ("W","forged")) -> ()
   | _ -> failwith "right histories concealed a forged reply");
  (match Witness.conflict recipient u { w with key = "forged" } with
   | Error (Recovery.Uncovered_history "W") -> ()
   | _ -> failwith "unrelated key");
  (match Witness.conflict recipient u u with
   | Error (Recovery.Equal_targets _) -> ()
   | _ -> failwith "duplicate submission");
  (match Witness.attach left ["U","u"] with
   | Error (Recovery.Uncovered_history "v") -> ()
   | _ -> failwith "sampling before whole table validation");
  ignore (ok (Witness.attach (experiment (file []) source reply) []))
