(* A library indexed its holdings twice. Which report can a visitor
   recover from either catalogue without opening the boxes? *)
open Observation

type item = { accession : int; box : string; batch : string }

let holdings = {
  members = [
    { accession = 1; box = "A"; batch = "red" };
    { accession = 2; box = "A"; batch = "blue" };
    { accession = 3; box = "B"; batch = "blue" };
    { accession = 4; box = "B"; batch = "green" };
    { accession = 5; box = "C"; batch = "gold" }
  ];
  same = (fun x y -> Int.equal x.accession y.accession)
}

let box = { read = (fun h -> h.box); equal = String.equal }
let batch = { read = (fun h -> h.batch); equal = String.equal }
let member id = List.find_opt (fun h -> Int.equal h.accession id) holdings.members
let agree a h k = a.equal (a.read h) (a.read k)

(* A contributor proposes two tables and links between accession numbers.
   Anyone who can read either index must agree across every verified link,
   hence along any path. Require such a path within each report class. *)
let audit report boxes batches links =
  let check source rows =
    Result.is_ok (Recovery.check (experiment holdings source report) (Recovery.Decoder rows))
  in
  if not (check box boxes && check batch batches) then Error "undecodable"
  else
    let resolve (a,b) =
      match member a, member b with
      | Some x, Some y when agree box x y || agree batch x y -> Some (x,y)
      | _ -> None
    in
    let edges = List.filter_map resolve links in
    if List.length edges <> List.length links then Error "false link"
    else
      let connected h =
        let rec visit seen = function
          | [] -> List.for_all (fun k -> not (agree report h k) ||
                      List.exists (holdings.same k) seen) holdings.members
          | x :: rest when List.exists (holdings.same x) seen -> visit seen rest
          | x :: rest ->
              let add todo (u,v) =
                if holdings.same x u then v :: todo
                else if holdings.same x v then u :: todo
                else todo
              in
              visit (x :: seen) (List.fold_left add rest edges)
        in
        visit [] [h]
      in
      if List.for_all connected holdings.members then Ok () else Error "unlinked class"

let () =
  let report = { read = (fun h -> if h.accession = 5 then "east" else "west");
                 equal = String.equal } in
  let boxes = ["A","west"; "B","west"; "C","east"] in
  let batches = ["blue","west"; "red","west"; "green","west"; "gold","east"] in
  let links = [1,2; 3,2; 3,4] in
  (match audit report boxes batches links with
   | Ok () -> ()
   | _ -> failwith "rejected the shared report");
  (* One label passes both table checks but cannot link item 5 to item 1. *)
  let coarse = { report with read = (fun _ -> "all") } in
  let collapse = List.map (fun (k,_) -> k,"all") in
  (match audit coarse (collapse boxes) (collapse batches) links with
   | Error "unlinked class" -> ()
   | _ -> failwith "accepted a less informative report");
  (match audit coarse (collapse boxes) (collapse batches) ((4,5) :: links) with
   | Error "false link" -> ()
   | _ -> failwith "accepted an invented bridge");
  let fine = { report with read = (fun h -> if h.accession = 1 then "north" else report.read h) } in
  let listed id = Option.get (member id) in
  match audit fine boxes batches links,
        Recovery.check (experiment holdings box fine) (Recovery.Conflict (listed 1, listed 2)) with
  | Error "undecodable", Ok () -> print_endline "Both catalogues preserve exactly two shared groups."
  | _ -> failwith "expected a checked conflict within box A"
