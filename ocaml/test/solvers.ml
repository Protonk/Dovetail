open Recovery

(* Pick the last representative, then inspect its entire class before
   considering the next one. Both rows and conflicts can differ from
   those chosen by a forward scan. *)
module By_class : RECOVERY = struct
  let recover e =
    let rec group table = function
      | [] -> Decoder table
      | h :: rest ->
          let key = e.observe h and value = e.target h in
          let same, others = List.partition (fun k -> e.equal_record key (e.observe k)) rest in
          match List.find_opt (fun k -> not (e.equal_target value (e.target k))) same with
          | Some k -> Conflict (h, k)
          | None -> group ((key, value) :: table) others
    in
    group [] (List.rev e.histories)
end

(* Only the installed solvers promise the comparison bound. To include
   test/other.ml, add (module Other) to candidates and run dune runtest. *)
let supplied : (module RECOVERY) list = [(module Reference); (module Extracted)]
let candidates : (module RECOVERY) list = [(module Alternative); (module By_class)]
let all = supplied @ candidates
