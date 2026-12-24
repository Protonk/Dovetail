(* A separate recipient. Neither a measuring instrument nor a solver is
   needed here. In particular, the packet does not choose our job list. *)
open Observation

let same x y = String.equal (String.lowercase_ascii x) (String.lowercase_ascii y)
let jobs = { members = ["aaabbb"; "aababb"; "aabbab"; "ababab"; "aababb"]; same }

let same_deck a b =
  List.sort String.compare a = List.sort String.compare b

let column equal rows =
  match Recording.replay jobs ~equal rows with
  | Ok a -> a
  | Error (Recording.Missing h) -> failwith ("missing reading for " ^ h)
  | Error (Recording.Disagree ((x,_),(y,_))) -> failwith ("disagreement " ^ x ^ "/" ^ y)

let () =
  let photo = column same_deck Packet.photographs in
  let width = column (Option.equal Int.equal) Packet.apertures in
  let face = column String.equal Packet.faces in
  let e = experiment jobs photo width in
  let decoder = match Decoder.validate e Packet.widths with
    | Ok d -> d
    | Error _ -> failwith "invalid aperture table"
  in
  (match Decoder.lookup decoder (List.rev Packet.mixed) with
   | Some (Some 3) -> ()
   | _ -> failwith "expected an aperture of three");
  let e = experiment jobs photo face in
  match Witness.conflict e Packet.left Packet.right with
  | Error _ -> failwith "invalid face witnesses"
  | Ok (Recovery.Decoder _) -> failwith "expected a conflict"
  | Ok (Recovery.Conflict (x,y) as evidence) ->
      (match Recovery.check e evidence with
       | Error _ -> failwith "could not verify conflict"
       | Ok () -> Printf.printf "Three aperture rows. Face conflict on %s and %s.\n" x y)
