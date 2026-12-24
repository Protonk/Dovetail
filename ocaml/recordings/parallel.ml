(* The cache service sets the scope independently of the build machines.
   Jobs share a key when they use the same source bundle. *)
open Observation
open Recording

let same x y = String.equal (String.lowercase_ascii x) (String.lowercase_ascii y)
let jobs = { members = ["cli"; "gui"; "lib"; "cli"]; same }
let ok = function Ok x -> x | Error _ -> failwith "rejected submission"

(* Monday. The two workers know only their own job names and a key reader.
   Join in submission order, regardless of which domain finishes first. *)
let monday calls =
  let read h =
    Atomic.incr calls;
    match h with
    | "cli" | "gui" -> 17
    | "lib" -> 42
    | _ -> failwith "unknown build"
  in
  let source = { read; equal = Int.equal } in
  let other = Domain.spawn (fun () -> take source ["gui"; "cli"]) in
  let local = take source ["cli"; "lib"] in
  local @ Domain.join other

(* Tuesday. Independent contributors use a different spelling and order. *)
let publish read =
  take { read; equal = String.equal } ["LIB"; "GUI"; "CLI"; "GUI"]

let bundle = function
  | "CLI" | "GUI" -> "tools.tar"
  | "LIB" -> "library.tar"
  | _ -> failwith "unknown bundle request"

let executable = function
  | "CLI" -> "terminal"
  | "GUI" -> "desktop"
  | "LIB" -> "library"
  | _ -> failwith "unknown executable request"

(* The recipient rebuilds the experiment with its own comparisons and data.
   It can check either answer without accepting the worker's choice of jobs. *)
let recipient keys targets =
  let input = ok (replay jobs ~equal:Int.equal keys) in
  let output = ok (replay jobs ~equal:String.equal targets) in
  experiment jobs input output

let receive keys targets answer =
  let e = recipient keys targets in
  ok (Recovery.check e answer);
  match answer with
  | Recovery.Decoder rows ->
      let cache = ok (Decoder.validate e rows) in
      (match Decoder.lookup cache 17 with
       | Some "tools.tar" -> ()
       | _ -> failwith "wrong cached bundle")
  | Recovery.Conflict (x,y) ->
      if jobs.same x y then failwith "expected distinct builds"

let propose solver keys bundles executables =
  let input = ok (replay jobs ~equal:Int.equal keys) in
  let answer rows =
    let target = ok (replay jobs ~equal:String.equal rows) in
    let proposal = refines solver jobs input target in
    receive keys rows proposal;
    proposal
  in
  match answer bundles, answer executables with
  | Recovery.Decoder _, Recovery.Conflict _ -> ()
  | _ -> failwith "the two cache questions should give different verdicts"

let controls keys bundles =
  let e = recipient keys bundles in
  (match Recovery.check e (Recovery.Decoder [17,"wrong.tar"; 42,"library.tar"]) with
   | Error (Recovery.Wrong_target _) -> ()
   | _ -> failwith "accepted a substituted bundle");
  (match Recovery.check e (Recovery.Conflict ("CLI", "GUI")) with
   | Error (Recovery.Equal_targets _) -> ()
   | _ -> failwith "accepted the executable conflict for the bundle");
  let drop_lib rows = List.filter (fun (h,_) -> not (same h "lib")) rows in
  (match replay jobs ~equal:Int.equal (drop_lib keys),
         replay jobs ~equal:String.equal (drop_lib bundles) with
   | Error (Missing "lib"), Error (Missing "lib") -> ()
   | _ -> failwith "both workers lost the library build");
  (match replay jobs ~equal:Int.equal (keys @ ["CLI",42]) with
   | Error (Disagree (("cli",17), ("CLI",42))) -> ()
   | _ -> failwith "inconsistent retry");
  let slots = { members = ["cli",0; "cli",1];
                same = (fun (a,i) (b,j) -> same a b && Int.equal i j) } in
  let retries = [("cli",0),17; ("cli",0),17] in
  (match replay slots ~equal:Int.equal retries with
   | Error (Missing ("cli",1)) -> ()
   | _ -> failwith "a retry concealed an omitted slot")

let () =
  let calls = Atomic.make 0 in
  let keys = monday calls in
  let bundles = publish bundle and executables = publish executable in
  propose (module Recovery.Reference) keys bundles executables;
  propose (module Recovery.Extracted) keys bundles executables;
  controls keys bundles;
  if Atomic.get calls <> 4 then failwith "unexpected source measurement count";
  print_endline "Four key reads. Both solvers recovered the bundle.";
  print_endline "Key 17 confuses terminal and desktop. The recipient checked both answers.";
  print_endline "Caught a lost library build, a changed key and an omitted slot."
