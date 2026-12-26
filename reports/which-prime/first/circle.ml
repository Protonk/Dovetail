open Observation
let pairs = [|-35,4; -77,104; 11,74; -57,20; 29,18; 13,45; -5,3; -5,24;
               24,41; -17,15; 27,4; 31,37|]
let p = { members=List.init 12 Fun.id; same=Int.equal }
let target = {read=Fun.id;equal=Int.equal}
let xy i =
 let a,b = pairs.(i) in
 let x,y,z=b*b-a*a,2*a*b,b*b+a*a in
 assert(x*x+y*y=z*z); x,y,z
let modp p =
 let res n=(n mod p+p) mod p in
 let read h =
   let x,y,z=xy h in
   let rec inv k = assert (k < p); if res(k*z)=1 then k else inv (k+1) in
   let d=inv 1 in res (d*x),res(d*y)
 in {read; equal=(=)}
let bit f = { read=(fun i -> let x,y,z=xy i in f x y z>0);equal=Bool.equal }
let sx=bit(fun x _ _ -> x) and sy=bit(fun _ y _ -> y)
let quartic=bit(fun x y z -> (x-2*y)*(x-y)*(3*x-y)*(x+y-z))
let () = List.iter(fun i -> assert(quartic.read i = (i mod 2=0))) p.members
let run solver =
 let trial prime reader =
   let r=pair (modp prime) reader in
   let e=experiment p r target in
   let answer=refines solver p r target in
   Result.get_ok (Recovery.check e answer);
   match answer with Recovery.Decoder _ -> true | _ -> false
 in
 let cases=[7,sx,true;7,sy,false;11,sx,false;11,sy,true;7,quartic,true;11,quartic,true] in
 List.iter(fun (q,r,result) -> assert(trial q r=result)) cases;
 let costs=Array.make 3 100 and counts=Array.make 3 0 in
 let order=[2;5;8;11;4;10;0;3;6;9;1;7] in
 for mask=0 to 4095 do
    let read i=mask land (1 lsl i) <> 0 in
    let r={read;equal=Bool.equal} in
    let a=trial 7 r and b=trial 11 r in
    let flips=List.fold_left2(fun n i j->if read i=read j then n else n+1) 0 order
       (List.tl order @ [List.hd order]) in
    List.iteri (fun k yes -> if yes then begin
       counts.(k)<-counts.(k)+1; costs.(k)<-min costs.(k) (flips/2)
    end) [a;b;a&&b]
 done;
 assert(counts=[|64;64;2|] && costs=[|1;1;4|]);
 Printf.printf "p=7: 64, degree 1. p=11: 64, degree 1. Both: 2, degree 4. Quartic works.\n"
let () = List.iter run [(module Recovery.Reference);(module Recovery.Extracted)]
