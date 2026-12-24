(* Shared data only. No implementation or comparison lives here. *)
type ('h, 'r, 't) experiment = {
  histories : 'h list;
  observe : 'h -> 'r;
  target : 'h -> 't;
  equal_history : 'h -> 'h -> bool;
  equal_record : 'r -> 'r -> bool;
  equal_target : 't -> 't -> bool;
}

type ('h, 'r, 't) answer =
  | Decoder of ('r * 't) list
  | Conflict of 'h * 'h

module type RECOVERY = sig
  val recover : ('h, 'r, 't) experiment -> ('h, 'r, 't) answer
end

type ('h, 'r, 't) error =
  | Missing_history of 'h
  | Different_records of 'h * 'h
  | Equal_targets of 'h * 'h
  | Duplicate_record of 'r
  | Unobserved_record of 'r
  | Uncovered_history of 'h
  | Wrong_target of 'h * 't
