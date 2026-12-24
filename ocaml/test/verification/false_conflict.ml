let five =
  match five with
  | Recovery.Conflict (x, _) -> Recovery.Conflict (x, x)
  | _ -> failwith "missing conflict"
