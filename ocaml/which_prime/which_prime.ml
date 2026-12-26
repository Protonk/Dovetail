(* The price is attached to a single marking of the original points.
   The prime, when transmitted, is part of the record and never the target. *)
open Observation

let fractions = [|-35,4; -77,104; 11,74; -57,20; 29,18; 13,45;
                  -5,3; -5,24; 24,41; -17,15; 27,4; 31,37|]
let ids = List.init (Array.length fractions) Fun.id

let points = Array.map (fun (a,b) ->
  let x,y,z = b*b-a*a, 2*a*b, b*b+a*a in
  if x*x+y*y <> z*z then failwith "off circle";
  x,y,z) fractions

(* Compare rays by half-plane and determinant. All denominators are positive. *)
let angular i j =
  let x,y,_ = points.(i) and u,v,_ = points.(j) in
  let by_half = Bool.compare (y < 0) (v < 0) in
  if by_half <> 0 then by_half else Int.compare (u*y) (x*v)

let order = List.sort angular ids
let changes bit =
  List.fold_left2 (fun count i j -> if bit i = bit j then count else count+1)
    0 order (List.tl order @ [List.hd order])

let reduce p =
  let residue n = (n mod p+p) mod p in
  let at (x,y,z) =
    let rec inverse k =
      if k = p then invalid_arg "no affine reading"
      else if residue (k*z) = 1 then k else inverse (k+1)
    in
    let d = inverse 1 in
    residue (d*x), residue (d*y)
  in
  Array.map at points

let at_seven = reduce 7 and at_eleven = reduce 11
let sx i = let x,_,_ = points.(i) in x > 0
let sy i = let _,y,_ = points.(i) in y > 0

(* Count negative factors rather than multiplying four large integers. *)
let quartic i =
  let x,y,z = points.(i) in
  let factors = [x-2*y; x-y; 3*x-y; x+y-z] in
  if List.exists (Int.equal 0) factors then failwith "mark on a cut";
  List.fold_left (fun positive a -> if a < 0 then not positive else positive) true factors

let trial solver members key id =
  let population = { members; same = ( = ) } in
  let source = { read = key; equal = ( = ) } in
  let target = { read = id; equal = Int.equal } in
  let e = experiment population source target in
  let answer = refines solver population source target in
  match Recovery.check e answer, answer with
  | Error _, _ -> failwith "invalid solver answer"
  | Ok (), Recovery.Decoder _ -> true
  | Ok (), Recovery.Conflict _ -> false

let packets =
  List.map (fun i -> 7,i) ids @ List.map (fun i -> 11,i) ids

let residue (p,i) = (if p = 7 then at_seven else at_eleven).(i)

let run name solver =
  let single readings bit = trial solver ids (fun i -> readings.(i), bit i) Fun.id in
  let tagged bit = trial solver packets (fun ((p,i) as h) -> p, residue h, bit i) snd in
  let erased bit = trial solver packets (fun ((_,i) as h) -> residue h, bit i) snd in
  List.iter (fun (bit,seven,eleven) ->
    if single at_seven bit <> seven || single at_eleven bit <> eleven ||
       tagged bit <> (seven && eleven) then failwith "incorrect polynomial test")
    [sx,true,false; sy,false,true; quartic,true,true];
  let counts = Array.make 4 0 and degrees = Array.make 4 max_int in
  for mask = 0 to 4095 do
    let bit i = mask land (1 lsl i) <> 0 in
    let seven = single at_seven bit and eleven = single at_eleven bit in
    let both = tagged bit and blind = erased bit in
    if both <> (seven && eleven) then failwith "tagged trial disagrees with single trials";
    let degree = changes bit / 2 in
    List.iteri (fun j works ->
      if works then begin
        counts.(j) <- counts.(j) + 1;
        degrees.(j) <- min degree degrees.(j)
      end) [seven;eleven;both;blind]
  done;
  if counts <> [|64;64;2;0|] || degrees <> [|1;1;4;max_int|] then
    failwith "unexpected number or price of successful markings";
  Printf.printf "%s: 4096 markings. 7: 64 degree 1. 11: 64 degree 1. Tagged: 2 degree 4. Erased: 0.\n" name

let () =
  if order <> [2;5;8;11;4;10;0;3;6;9;1;7] then failwith "angular order";
  List.iter (fun i -> if quartic i <> (i mod 2 = 0) then failwith "quartic sign") ids;
  run "Reference" (module Recovery.Reference);
  run "Extracted" (module Recovery.Extracted)
