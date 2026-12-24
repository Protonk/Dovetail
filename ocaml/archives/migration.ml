(* Can a settings importer stand in for an old reader? *)
open Observation

type old = Auto | On | Off
type switch = Enabled | Disabled

let ok = function Ok x -> x | Error _ -> failwith "rejected migration"
let file = { members = [Auto; On; Off]; same = ( = ) }
let legacy = { read = Fun.id; equal = ( = ) }
let current = {
  read = (function Auto | On -> Enabled | Off -> Disabled);
  equal = ( = )
}

let behaviour default =
  let run = function Auto -> default | On -> true | Off -> false in
  { legacy with equal = (fun x y -> Bool.equal (run x) (run y)) }

(* The exporter always writes explicit settings. The recipient decides
   whether preserving spelling or preserving behaviour is required. *)
let downgrade = [Enabled,On; Disabled,Off]

let reject requested =
  let e = experiment file current requested in
  match Decoder.validate e downgrade with
  | Error (Recovery.Wrong_target (Auto,On)) ->
      ok (Recovery.check e (Recovery.Conflict (Auto,On)))
  | _ -> failwith "lost the distinction between automatic and explicit on"

let () =
  reject legacy;
  reject (behaviour false);
  let as_before = behaviour true in
  let old_settings = ok (Decoder.validate (experiment file current as_before) downgrade) in
  let banner = { read = (function Off -> "idle" | Auto | On -> "active");
                 equal = String.equal } in
  let display = ok (Decoder.validate (experiment file as_before banner)
                      [Auto,"active"; Off,"idle"]) in
  let destination = experiment file current banner in
  let composed = ok (Decoder.compose destination old_settings display) in
  ok (Recovery.check destination (Recovery.Decoder (Decoder.rows composed)));
  match Decoder.lookup composed Enabled with
  | Some "active" -> print_endline "Explicit settings preserve the default-on banner."
  | _ -> failwith "wrong banner"
