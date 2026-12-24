let run name solver =
  print_endline name;
  Experiment.run solver

let () =
  run "Alternative" (module Alternative);
  run "Reference" (module Recovery.Reference);
  run "Extracted" (module Recovery.Extracted)
