(* Which reading should the printer request next? *)
open Observation

let ok = function Ok x -> x | Error _ -> failwith "rejected evidence"
let file n = { members = Experiment.strings n n; same = String.equal }
let stock = Stock.instrument and face = Face.instrument and photo = Optics.photo 4

type action = Stop | Cuts | Side | Camera
type reading = S of (int list * int list) | F of Face.face | C of string list

let same_reading a b =
  match a,b with
  | S x, S y -> stock.equal x y
  | F x, F y -> face.equal x y
  | C x, C y -> photo.equal x y
  | _ -> false

let rec same_trace xs ys =
  match xs,ys with
  | [],[] -> true
  | x::xs,y::ys -> same_reading x y && same_trace xs ys
  | _ -> false

(* The chooser sees only previous replies, in request order. Only the
   measuring function has access to the physical strip. *)
let execute choose measure =
  let rec loop trace =
    match choose trace with
    | Stop -> trace
    | reader -> loop (trace @ [measure reader])
  in
  loop []

let measure s f c h = function
  | Cuts -> S (s.read h)
  | Side -> F (f.read h)
  | Camera -> C (c.read h)
  | Stop -> invalid_arg "stop has no reading"

let settled d key =
  match Split.classify d key with
  | Split.Settled _ -> true
  | Split.Open -> false
  | Split.Unseen -> failwith "unseen training reading"

(* Learn on a labelled file. Subsequent passes use only saved readings. *)
let freeze p a = ok (Recording.replay p ~equal:a.equal (Recording.take a p.members))

let learn solver p target =
  let s = freeze p stock and f = freeze p face and c = freeze p photo in
  let split population a =
    let e = experiment population a target in
    ok (Split.validate e (ok (Split.propose solver e)))
  in
  let cuts = split p s and pictures = split p c in
  let residual = { p with members = Split.outstanding cuts } in
  let sides = split residual (pair s f) and zoom = split residual (pair s c) in
  (* One unresolved side keeps the whole cutting list open. *)
  let hard = List.map s.read (Split.outstanding sides) in
  let after_stock next = function
    | [] -> Cuts
    | [S key] -> if settled cuts key then Stop else next key
    | [S key; F side] -> if settled sides (key,side) then Stop else Camera
    | [S key; C deck] -> if settled zoom (key,deck) then Stop else Side
    | _ -> Stop
  in
  let first_photo = function
    | [] -> Camera
    | [C deck] when not (settled pictures deck) -> Side
    | _ -> Stop
  in
  let adaptive key = if List.exists (s.equal key) hard then Camera else Side in
  let plan choose h = execute choose (measure s f c h) in
  plan (after_stock (fun _ -> Side)), plan first_photo, plan (after_stock adaptive)

(* Recover the next request from each prefix, including the stop decision.
   No lookup at stage n receives the reply to request n+1. *)
let rec prefix n = function
  | x :: rest when n > 0 -> x :: prefix (n-1) rest
  | _ -> []

let rec next n = function
  | [] -> Stop
  | S _ :: _ when n = 0 -> Cuts
  | F _ :: _ when n = 0 -> Side
  | C _ :: _ when n = 0 -> Camera
  | _ :: rest -> next (n-1) rest

let decision trace n =
  forget trace ~map:(prefix n) ~equal:same_trace,
  forget trace ~map:(next n) ~equal:( = )

let checked (module Solver : Recovery.RECOVERY) e =
  let answer = Solver.recover e in
  ok (Recovery.check e answer);
  answer

let stage_count p trace =
  1 + List.fold_left (fun longest h -> max longest (List.length (trace.read h)))
        0 p.members

(* The contributor publishes a list of decision tables and one answer table. *)
let propose solver p trace target =
  let table a b =
    match checked solver (experiment p a b) with
    | Recovery.Decoder rows -> rows
    | Recovery.Conflict _ -> failwith "insufficient transcript"
  in
  let stages = List.init (stage_count p trace) (fun n ->
    let before, request = decision trace n in
    table before request)
  in
  stages, table trace target

(* The recipient determines the required number of stages independently. *)
type failure = Stage_count | Bad_request of int | Bad_answer

let validate p trace target (stages, answers) =
  let rec visit n acc = function
    | [] ->
        (match Decoder.validate (experiment p trace target) answers with
         | Ok d -> Ok (List.rev acc, d)
         | Error _ -> Error Bad_answer)
    | rows :: rest ->
        let before, request = decision trace n in
        match Decoder.validate (experiment p before request) rows with
        | Error _ -> Error (Bad_request n)
        | Ok d -> visit (n+1) (d :: acc) rest
  in
  if List.length stages <> stage_count p trace then Error Stage_count
  else visit 0 [] stages

let choose stages trace =
  match List.nth_opt stages (List.length trace) with
  | Some d -> Decoder.lookup d trace
  | None -> None

let tamper check (stages, answers) =
  let last = List.length stages - 1 in
  let changed = List.mapi (fun n rows ->
    if n = last then List.map (fun (key,_) -> key,Side) rows else rows) stages in
  match check (List.rev (List.tl (List.rev stages)), answers),
        check (changed, answers), check (stages, []) with
  | Error Stage_count, Error (Bad_request n), Error Bad_answer when n = last -> ()
  | _ -> failwith "expected rejection of incomplete or altered submissions"

let run solver p target name plan expected =
  let save read = ok (Recording.replay p ~equal:same_trace
      (Recording.take { read; equal = same_trace } p.members)) in
  let course = save plan in
  let submitted = propose solver p course target in
  let check = validate p course target in
  let stages, answers = ok (check submitted) in
  tamper check submitted;
  (match choose stages [F Face.Tie] with
   | None -> ()
   | Some _ -> failwith "unexpected reply to an unseen first reading");
  let request trace =
    match choose stages trace with Some x -> x | None -> failwith "unseen prefix"
  in
  (* Only the live pass below contributes to the counters. *)
  let count a =
    let calls = ref 0 in
    { a with read = (fun h -> incr calls; a.read h) }, calls
  in
  let cuts,ns = count stock and side,nf = count face and camera,nc = count photo in
  let actual = save (fun h -> execute request (measure cuts side camera h)) in
  List.iter (fun h ->
    let trace = actual.read h in
    if not (same_trace trace (course.read h) &&
            Option.equal target.equal (Decoder.lookup answers trace) (Some (target.read h))) then
      failwith "live route or identification changed") p.members;
  if (!ns,!nf,!nc) <> expected then failwith "unexpected measurement counts";
  Printf.printf "%s: Stock %d, Face %d, photo4 %d\n" name !ns !nf !nc

(* A dishonest scheduler encodes the answer by choosing whether to ask.
   Both readers always return the same respective values. *)
let cheating solver =
  let p = { members = [false;true]; same = Bool.equal } in
  let first _ = S ([],[]) and optional _ = F Face.Tie in
  let read h = if h then [first h; optional h] else [first h] in
  let trace = { read; equal = same_trace } in
  let final = experiment p trace { read = Fun.id; equal = Bool.equal } in
  let before,request = decision trace 1 in
  match checked solver final, checked solver (experiment p before request) with
  | Recovery.Decoder _, Recovery.Conflict _ -> ()
  | _ -> failwith "expected an answer leak in the optional request"

let twelve solver =
  let p = { members = ["AAAABABBABBB"; "AAAABABBBABB"]; same = String.equal } in
  match checked solver (experiment p (pair stock (pair face photo)) Optics.rotation) with
  | Recovery.Conflict _ -> ()
  | _ -> failwith "expected a twelve-bead collision"

let trial solver =
  cheating solver;
  twelve solver;
  let p = file 4 in
  let target = freeze p Optics.rotation in
  let short,_,_ = learn solver p target in
  run solver p target "eight beads" short (70,40,0);
  let p = file 5 in
  let target = freeze p Optics.rotation in
  let original,pictures,adaptive = learn solver p target in
  run solver p target "stock first" original (252,240,40);
  run solver p target "photo first" pictures (0,80,252);
  run solver p target "adaptive" adaptive (252,220,40)

let () =
  trial (module Recovery.Reference);
  trial (module Recovery.Extracted)
