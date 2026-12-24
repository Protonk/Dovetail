open Contract

let recover experiment =
  match Recovery_core.recover experiment.observe experiment.target
          experiment.equal_record experiment.equal_target experiment.histories with
  | Recovery_core.Recovery_decoder table -> Decoder table
  | Recovery_core.Recovery_conflict (x, y) -> Conflict (x, y)
