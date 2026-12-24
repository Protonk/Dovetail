(* A job can admit several actions. The service supplies the population,
   measurements, complete menu and finite acceptance lists. An evaluator
   can detect a listed choice missing from the menu. Only the service
   can justify that the acceptance lists themselves are complete. *)
open Observation

type ('h, 'r, 'a) service = {
  jobs : 'h population;
  reader : ('h, 'r) Observation.t;
  menu : 'a list;
  same_action : 'a -> 'a -> bool;
  accepts : 'h -> 'a list;
}

type ('h, 'r, 'a) proposal =
  | Assignment of ('r * 'a) list
  | Excluded of 'r * ('a * 'h) list

let check service proposal =
  let { jobs; reader; menu; same_action; accepts } = service in
  let on_menu a = List.exists (same_action a) menu in
  let allowed h a = List.exists (same_action a) (accepts h) in
  let observes key h = reader.equal key (reader.read h) in
  let rec unique equal = function
    | [] -> true
    | x :: rest -> not (List.exists (equal x) rest) && unique equal rest
  in
  let exact_menu entries =
    List.for_all (fun (a,_) -> on_menu a) entries &&
    List.for_all (fun a -> List.exists (fun (b,_) -> same_action a b) entries) menu &&
    unique same_action (List.map fst entries)
  in
  unique same_action menu &&
  List.for_all (fun h -> List.for_all on_menu (accepts h)) jobs.members &&
  match proposal with
  | Assignment rows ->
      unique reader.equal (List.map fst rows) &&
      List.for_all (fun (key,a) ->
        on_menu a && List.exists (observes key) jobs.members) rows &&
      List.for_all (fun h ->
        List.exists (fun (key,a) -> observes key h && allowed h a) rows) jobs.members
  | Excluded (key, entries) ->
      let excludes (a, submitted) =
        match List.find_opt (jobs.same submitted) jobs.members with
        | None -> false
        | Some h -> observes key h && not (allowed h a)
      in
      (* Even when the action menu is empty the named class must occur. *)
      List.exists (observes key) jobs.members && exact_menu entries &&
      List.for_all excludes entries

let require b reason = if not b then failwith reason

let () =
  let same x y = String.equal (String.uppercase_ascii x) (String.uppercase_ascii y) in
  let accepts = function
    | "A" -> [1;2]
    | "B" -> [2;3]
    | "C" -> [1;3]
    | "D" -> [1]
    | _ -> failwith "outside the provider's list"
  in
  let read = function
    | "A" | "B" | "C" -> "red"
    | "D" -> "green"
    | _ -> failwith "unresolved alias"
  in
  let service = {
    jobs = { members = ["A";"B";"C";"D";"A"]; same };
    reader = { read; equal = same };
    menu = [1;2;3]; same_action = Int.equal; accepts
  } in
  let part members = { service with jobs = { members; same } } in
  List.iter (fun (members,a) ->
    let answers = Assignment ["RED",a; "green",1] in
    require (check (part ("D" :: members)) answers) "pair lost its common action";
    require (not (check service answers)) "a pair's action escaped to all jobs")
    [["A";"B"],2; ["B";"C"],3; ["A";"C"],1];
  let exclusions = [1,"b"; 2,"c"; 3,"a"] in
  let impossible = Excluded ("RED",exclusions) in
  require (check service impossible) "each candidate has a listed objection";
  require (not (check (part ["A";"B"]) impossible)) "missing witness still counted";
  let reject entries =
    require (not (check service (Excluded ("red",entries)))) "invalid objections"
  in
  reject [1,"b"; 2,"c"];
  reject [1,"b"; 2,"c"; 2,"c"];
  reject [1,"b"; 2,"c"; 3,"b"];
  reject [1,"b"; 2,"c"; 3,"d"];
  let extra = { service with accepts = (fun h -> 4 :: accepts h) } in
  require (not (check extra impossible)) "incomplete menu hid an allowed action";
  let extended = { extra with menu = 4 :: extra.menu } in
  require (not (check extended impossible)) "no objection to the new action";
  require (check extended (Assignment ["red",4; "green",1])) "fourth action works";
  require (not (check service (Assignment ["red",1; "RED",2; "green",1])))
    "two actions at one reading would let each job select its own";
  print_endline "Each pair accepts an action. Three listed objections rule out all three choices."
