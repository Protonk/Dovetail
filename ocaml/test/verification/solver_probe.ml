(* Built only with the verification substitutes. *)
let () =
  let solver : (module Recovery.RECOVERY) =
    match Sys.argv.(1) with
    | "Reference" -> (module Recovery.Reference)
    | "Extracted" -> (module Recovery.Extracted)
    | "Alternative" -> (module Alternative)
    | _ -> invalid_arg "unknown solver"
  in
  let module S = (val solver) in
  ignore (S.recover (Experiment.microscope ~width:1 ~allow_mirror:false))
