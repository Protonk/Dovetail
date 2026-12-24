(* A client experiment for the design visit. No solver or private modules. *)
open Observation

type ('h, 'a) defect =
  | Missing of 'h
  | Disagree of ('h * 'a) * ('h * 'a)

(* Audit one recording against the recipient's file. Keep both submissions
   on disagreement. Only the listed history classes are in scope. *)
let replay p equal rows =
  let rec collect acc = function
    | [] ->
        let read h = snd (List.find (fun (k,_) -> p.same h k) acc) in
        Ok { read; equal }
    | h :: rest ->
        match List.filter (fun (k,_) -> p.same h k) rows with
        | [] -> Error (Missing h)
        | ((_,x) as first) :: others ->
            match List.find_opt (fun (_,y) -> not (equal x y)) others with
            | Some other -> Error (Disagree (first, other))
            | None -> collect ((h,x) :: acc) rest
  in
  collect [] p.members

let ok = function Ok x -> x | Error _ -> failwith "unexpected rejection"
let folded x y = String.equal (String.lowercase_ascii x) (String.lowercase_ascii y)
let jobs = { members = ["u"; "v"; "u"]; same = folded }
let rows = [1,"A"; 2,"B"]

(* The recipient is given comparisons, data and a proposal.
   It never receives the original instruments. *)
let receive p keys artifacts =
  let a = ok (replay p Int.equal keys) in
  let b = ok (replay p String.equal artifacts) in
  let e = experiment p a b in
  ok (Recovery.check e (Recovery.Decoder rows));
  let d = ok (Decoder.validate e rows) in
  assert (Decoder.lookup d 2 = Some "B")

let () =
  let calls = Atomic.make 0 in
  let take read file = List.map (fun h -> Atomic.incr calls; h, read h) file in
  let key = function "u" -> 1 | "v" -> 2 | _ -> failwith "unlisted source" in
  let worker = Domain.spawn (fun () -> take key ["u"]) in
  let first = take key ["u";"v"] in
  let monday = first @ Domain.join worker in
  let artifact = function "V" -> "B" | "U" -> "A" | _ -> failwith "unlisted target" in
  let tuesday = take artifact ["V";"U";"V"] in
  assert (Atomic.get calls = 6);
  receive jobs monday tuesday;
  let rotate = function x :: xs -> xs @ [x] | [] -> failwith "missing submission" in
  receive jobs (rotate monday) (rotate tuesday);
  (* A second use for Monday. No change to its instrument or recordings. *)
  let a = ok (replay jobs Int.equal monday) in
  let licence = ok (replay jobs Bool.equal ["V",false; "U",true]) in
  ok (Recovery.check (experiment jobs a licence) (Recovery.Decoder [1,true; 2,false]));
  assert (Atomic.get calls = 6);
  print_endline "two targets accepted, zero new live calls";

  (* Losing v on both sides looks fine if workers choose the file. *)
  let lost_keys = ["u",1; "u",1] and lost_answers = ["U","A"] in
  let small = { jobs with members = ["u";"u"] } in
  let a = ok (replay small Int.equal lost_keys) in
  let b = ok (replay small String.equal lost_answers) in
  ok (Recovery.check (experiment small a b) (Recovery.Decoder [1,"A"]));
  (match replay jobs Int.equal lost_keys, replay jobs String.equal lost_answers with
   | Error (Missing "v"), Error (Missing "v") -> ()
   | _ -> failwith "lost job");
  (match replay jobs Int.equal (monday @ ["U",2]) with
   | Error (Disagree (("u",1), ("U",2))) -> ()
   | _ -> failwith "hidden disagreement");
  print_endline "smaller file passed, intended file missed v, unequal aliases exposed";

  let schedule = { members = ["u",0; "v",1; "u",2];
                   same = (fun (h,i) (k,j) -> folded h k && Int.equal i j) } in
  let retries = [("u",0),1; ("v",1),2; ("u",0),1] in
  ignore (ok (replay jobs Int.equal (List.map (fun ((h,_),x) -> h,x) retries)));
  (match replay schedule Int.equal retries with
   | Error (Missing ("u",2)) -> ()
   | _ -> failwith "retry mistaken for another job");
  print_endline "job coverage passed, slot 2 missing";

  let variants = ["U","A"; "U","a"; "V","B"] in
  let first order = (ok (replay jobs folded order)).read "u" in
  assert (first variants = "A" && first (List.rev variants) = "a");
  (match replay jobs String.equal variants with
   | Error (Disagree (("U","A"), ("U","a"))) -> ()
   | _ -> failwith "expected distinct bytes");
  print_endline "order changed bytes, exact comparison rejected the retries"
