(* Manual probes for the two reviewed revisions. The stack probe calls
   the unwrapped extracted worker in a source copy to isolate finalization. *)
open Recovery

let heap () =
  let e = {
    histories = List.init 16_384 Fun.id;
    observe = (fun _ -> String.make 4096 'r');
    target = (fun _ -> true);
    equal_history = Int.equal; equal_record = String.equal; equal_target = Bool.equal
  } in
  let proposal = Reference.recover e in
  Gc.full_major ();
  let before = (Gc.stat ()).top_heap_words in
  if not (Result.is_ok (check e proposal)) then failwith "rejected";
  let after = (Gc.stat ()).top_heap_words in
  Printf.printf "Heap high-water marks in words, before %d and after %d\n" before after

let stack () =
  let rows = List.init 250_000 (fun i -> i, (i, i)) in
  let open Recovery_core in
  match recovery_scan Fun.id Fun.id Int.equal Int.equal [] rows with
  | Recovery_decoder table ->
      List.iter2 (fun (_, row) actual ->
        if row <> actual then failwith "bad order") rows table;
      Printf.printf "%d rows in order\n" (List.length table)
  | Recovery_conflict _ -> failwith "conflict"
  | exception Stack_overflow -> print_endline "stack overflow"

let () = heap (); stack ()
