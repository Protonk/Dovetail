(** Recovery from a finite observation.

    Use [open Recovery]. Supply a finite list of histories, the record left
    by each history and the target to recover. An observation suffices iff
    every two listed histories with equal records have equal targets.

    The types distinguish the three roles and the two forms of evidence.
    The caller supplies terminating, deterministic functions and equivalence
    relations. Histories, records, targets and comparisons must remain stable
    throughout construction, checking and use. Equal histories must give
    equal records and equal targets. The list may be empty or contain repeats.
    The guarantee concerns this list. Only the caller can justify that it
    covers an intended population. *)

type ('h, 'r, 't) experiment = {
  histories : 'h list;
  observe : 'h -> 'r;
  target : 'h -> 't;
  equal_history : 'h -> 'h -> bool;
  equal_record : 'r -> 'r -> bool;
  equal_target : 't -> 't -> bool;
}

(** Equality in every clause means the corresponding supplied comparison.
    A decoder contains exactly one entry per observed record class, in any
    order. Every history in that class must have the indicated target.
    There are no extra entries. The empty experiment has the empty decoder.
    A conflict gives two histories in the list with equal records and
    unequal targets. Either order and any valid pair are acceptable. *)
type ('h, 'r, 't) answer =
  | Decoder of ('r * 't) list
  | Conflict of 'h * 'h

module type RECOVERY = sig
  (** Return valid evidence on every experiment satisfying the obligations
      above. Use only the supplied comparisons on client values. No ordering,
      hashing, printing, identity test or structural equality is assumed. *)
  val recover : ('h, 'r, 't) experiment -> ('h, 'r, 't) answer
end

(** A failed check returns a counterexample to one of the evidence clauses.
    More than one clause can fail. No priority among errors is required. *)
type ('h, 'r, 't) error =
  | Missing_history of 'h
  | Different_records of 'h * 'h
  | Equal_targets of 'h * 'h
  | Duplicate_record of 'r
  | Unobserved_record of 'r
  | Uncovered_history of 'h
  | Wrong_target of 'h * 't  (** Listed history and proposed target. *)

(** Check the proposed evidence directly against the experiment. Membership
    uses [equal_history]. Check observations and targets on listed histories.
    This runtime check presupposes the caller's laws above. *)
val check : ('h, 'r, 't) experiment -> ('h, 'r, 't) answer ->
  (unit, ('h, 'r, 't) error) result

(** Look up a record in a valid decoder with the experiment's comparison.
    [None] means the record was unobserved. Validate proposed data first. *)
val lookup : ('h, 'r, 't) experiment -> ('r * 't) list -> 'r -> 't option

(** Independently written implementations of the same signature.
    [Extracted] adapts a Rocq construction proved for equivalence relations.
    The proof concerns the construction before extraction. The OCaml
    compiler, adapter, callbacks, resource limits and checker lie outside it. *)
module Reference : RECOVERY
module Extracted : RECOVERY
