open Recovery

(* The four starts on the circle of circumference 55. Each role carries a
   closure, so a structural comparison of two such values would fail. *)
type history = Start of (unit -> int)
type reading = Visit of (unit -> int)
type target = Position of (unit -> int)

let start x = Start (fun () -> x)
let visit x = Visit (fun () -> x)
let position x = Position (fun () -> x)
let coordinate (Start f) = f () mod 55
let same_start h k = Int.equal (coordinate h) (coordinate k)
let same_visit (Visit f) (Visit g) = Int.equal (f () mod 2) (g () mod 2)
let same_position (Position f) (Position g) = Int.equal (f () mod 55) (g () mod 55)

(* Compare raw coordinates here. Equivalence alone would let a submitted
   alias masquerade as a listed member in a callback or a diagnostic. *)
let listed e (Start f) =
  List.exists (fun (Start g) -> Int.equal (f ()) (g ())) e.histories

let guarded e =
  let measure fn h =
    if not (listed e h) then failwith "measured an unlisted representative";
    fn h
  in
  { e with observe = measure e.observe; target = measure e.target }

(* All diagnostics below have a unique failing clause. For conflicts either
   ordering of the witnesses suffices. *)
let same_pair h k x y =
  (same_start h x && same_start k y) || (same_start h y && same_start k x)

let same_error expected actual =
  match expected, actual with
  | Missing_history h, Missing_history x
  | Uncovered_history h, Uncovered_history x -> same_start h x
  | Different_records (h, k), Different_records (x, y)
  | Equal_targets (h, k), Equal_targets (x, y) -> same_pair h k x y
  | Duplicate_record r, Duplicate_record s
  | Unobserved_record r, Unobserved_record s -> same_visit r s
  | Wrong_target (h, t), Wrong_target (x, u) -> same_start h x && same_position t u
  | (Missing_history _ | Uncovered_history _ | Different_records _ | Equal_targets _
    | Duplicate_record _ | Unobserved_record _ | Wrong_target _), _ -> false

let accept name experiment evidence =
  match check experiment evidence with
  | Ok () -> ()
  | Error _ -> failwith (name ^ ": rejected valid evidence")

let reject name experiment evidence expected =
  let member = listed experiment in
  let origin = function
    | Different_records (h,k) | Equal_targets (h,k) -> member h && member k
    | Uncovered_history h | Wrong_target (h,_) -> member h
    | Missing_history h -> not (member h)
    | Duplicate_record _ | Unobserved_record _ -> true
  in
  match check (guarded experiment) evidence with
  | Error actual when same_error expected actual && origin actual -> ()
  | Error _ -> failwith (name ^ ": incorrect counterexample")
  | Ok () -> failwith (name ^ ": accepted invalid evidence")

let () =
  let starts = [0; 1; 53; 54; 0] in
  let original = {
    histories = List.map start starts;
    observe = (fun h -> visit (if coordinate h < 53 then 0 else 1));
    target = (fun h -> position (coordinate h));
    equal_history = same_start;
    equal_record = same_visit;
    equal_target = same_position;
  } in
  let smaller = { original with
    target = (fun h -> position (if coordinate h < 53 then 0 else 53))
  } in
  let no = visit 0, position 0 and yes = visit 1, position 53 in
  let conflict x y = Conflict (start x, start y) in
  let accept name e = accept name (guarded e) in
  accept "two rejected starts" original (conflict 0 1);
  accept "reversed accepted starts" original (conflict 54 53);
  accept "other representatives of both starts" original (conflict 55 56);
  reject "absent first witness" original (conflict 2 1) (Missing_history (start 2));
  reject "absent second witness" original (conflict 0 57) (Missing_history (start 2));
  reject "different visits" original (conflict 56 108)
    (Different_records (start 1, start 53));
  reject "same start twice" original (conflict 55 0)
    (Equal_targets (start 0, start 0));
  reject "two starts with the same smaller answer" smaller (conflict 53 54)
    (Equal_targets (start 53, start 54));

  let empty = { smaller with histories = [] } in
  accept "no starts" empty (Decoder []);
  reject "no observed class" empty (Decoder [yes]) (Unobserved_record (visit 1));
  accept "repeated starts and repeated targets" smaller (Decoder [no; yes]);
  accept "reordered classes and equivalent replies" smaller
    (Decoder [visit 3, position 108; visit 2, position 55]);
  reject "equivalent extra key" smaller
    (Decoder [no; yes; visit 2, position 55]) (Duplicate_record (visit 0));
  let one = { smaller with histories = [start 1] } in
  reject "unused class beside a valid entry" one (Decoder [no; yes])
    (Unobserved_record (visit 1));
  reject "no reply for the only start" one (Decoder [])
    (Uncovered_history (start 1));
  reject "incorrect proposed target" one (Decoder [visit 0, position 1])
    (Wrong_target (start 1, position 1));
  let three = { original with histories = List.map start [0; 1; 53] } in
  reject "one class absent from a nonempty decoder"
    { smaller with histories = three.histories } (Decoder [no])
    (Uncovered_history (start 53));
  reject "correct for the first history in each class only" three (Decoder [yes; no])
    (Wrong_target (start 1, position 0))

(* All proposals below are valid. Repeated zeros put every other class late
   in the history list. Scanning that list separately for each key exceeds
   even the general comparison budget when the common key comes last. *)
let () =
  let m = 8 in
  let keys = List.init m Fun.id in
  let histories = List.init 512 (fun _ -> 0) @ keys in
  let rows = List.map (fun key -> key, key) keys in
  let n = List.length histories in
  let measure name entries expected =
    let observations = ref 0 and targets = ref 0 in
    let records = ref 0 and replies = ref 0 in
    let e = {
      histories;
      observe = (fun h -> incr observations; h);
      target = (fun h -> incr targets; h);
      equal_history = Int.equal;
      equal_record = (fun x y -> incr records; Int.equal x y);
      equal_target = (fun x y -> incr replies; Int.equal x y);
    } in
    accept name e (Decoder entries);
    if !observations <> n || !targets <> n || !replies <> n
    then failwith (name ^ ": expected one measurement and one target check per history");
    if !records <> expected then
      failwith (Printf.sprintf "%s: %d record comparisons, expected %d" name !records expected)
  in
  let positions = m * (m + 1) / 2 in
  measure "common key last" (List.rev rows) ((n - m) * m + positions);
  (* With the common key first, each extra zero costs one comparison.
     The final pass through all m keys costs 1 + ... + m. *)
  measure "common key first" rows (n - m + positions)

(* One history, many surplus keys. Look for its first match, then
   diagnose the first unused row against the single used key. *)
let () =
  let calls = ref 0 in
  let e = {
    histories = [0]; observe = Fun.id; target = Fun.id;
    equal_history = Int.equal; equal_target = Int.equal;
    equal_record = (fun a b -> incr calls; Int.equal a b)
  } in
  let entries = List.init 4096 (fun i -> i, i) in
  match check e (Decoder entries) with
  | Error (Unobserved_record 1) when !calls = 2 -> ()
  | _ -> failwith "unexpected cost or diagnosis for surplus keys"
