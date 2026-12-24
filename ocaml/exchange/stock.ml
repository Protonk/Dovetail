open Observation

let cutting_list strip =
  let n = String.length strip in
  let rec seam i =
    if i = n || strip.[i] <> strip.[0] then i else seam (i + 1)
  in
  let start = if n = 0 then 0 else seam 1 in
  let at i = strip.[(start + i) mod n] in
  let rec cut i len a b =
    if i = n then List.sort Int.compare a, List.sort Int.compare b
    else if i + 1 < n && at i = at (i + 1) then cut (i + 1) (len + 1) a b
    else match at i with
      | 'A' -> cut (i + 1) 1 (len :: a) b
      | 'B' -> cut (i + 1) 1 a (len :: b)
      | _ -> invalid_arg "expected an A/B strip"
  in
  cut 0 1 [] []

let instrument = { read = cutting_list; equal = ( = ) }

let total = List.fold_left ( + ) 0
let coarse = forget instrument ~map:(fun (a,b) -> total a, total b) ~equal:( = )

let show (a,b) =
  let pile xs = String.concat "," (List.map string_of_int xs) in
  Printf.sprintf "A [%s] B [%s]" (pile a) (pile b)

let show_coarse (a,b) = Printf.sprintf "A %d B %d" a b
