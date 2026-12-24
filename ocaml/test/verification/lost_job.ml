(* All three recordings lose the same job. *)
let remaining rows =
  List.filter (fun (h,_) -> not (String.equal (String.lowercase_ascii h) "aaabbb")) rows
let photographs = remaining photographs
let apertures = remaining apertures
let faces = remaining faces
