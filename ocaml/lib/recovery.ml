include Contract

let lookup e entries =
  let equal = e.equal_record in
  fun record ->
    List.find_map
      (fun (key, value) -> if equal key record then Some value else None)
      entries

let check = Checker.check
module Reference : RECOVERY = Reference
module Extracted : RECOVERY = Extracted
