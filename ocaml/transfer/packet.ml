(* Submitted data. A recipient gets this file without the instrument
   implementations, the list of scheduled jobs or the search client. *)
let blocks = ["AAA"; "AAB"; "ABB"; "BBB"; "BBA"; "BAA"]
let mixed = ["AAB"; "ABA"; "BAB"; "ABB"; "BBA"; "BAA"]
let alternating = ["ABA"; "BAB"; "ABA"; "BAB"; "ABA"; "BAB"]

let photographs = [
  "AAABBB", blocks;
  "AABABB", mixed;
  "AABBAB", ["AAB"; "ABB"; "BBA"; "BAB"; "ABA"; "BAA"];
  "ABABAB", alternating;
]

let apertures = [
  "ababab", Some 2; "aabbab", Some 3; "aababb", Some 3; "aaabbb", Some 4;
]

let faces = [
  "aabbab", "turn"; "aaabbb", "tie"; "ababab", "tie"; "aababb", "keep";
]

let widths = [alternating, Some 2; mixed, Some 3; blocks, Some 4]

(* One row from each worker's local table for the second target. *)
let left = { Observation.Witness.history = "AABABB"; key = mixed; reply = "keep" }
let right = { Observation.Witness.history = "AABBAB"; key = mixed; reply = "turn" }
