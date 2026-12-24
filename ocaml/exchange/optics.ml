open Observation

(* Separate the two fields of the original experiment without changing
   either contributor. The unused argument never enters the observation. *)
let photo width =
  let e = Experiment.microscope ~width ~allow_mirror:false in
  { read = e.observe; equal = e.equal_record }

let identify allow_mirror =
  let e = Experiment.microscope ~width:1 ~allow_mirror in
  { read = e.target; equal = e.equal_target }

let rotation = identify false
let reflection = identify true
