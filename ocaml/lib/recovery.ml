include Contract

let lookup e entries record =
  List.find_map
    (fun (key, value) -> if e.equal_record key record then Some value else None)
    entries

let check = Checker.check
module Reference : RECOVERY = Reference
module Extracted : RECOVERY = Extracted
