(** Recovery from a finite observation.

    Use [open Recovery]. Supply a finite list of histories, the record left
    by each history and the target to recover. An observation suffices iff
    every two listed histories with equal records have equal targets.

    A client can take its solver as an argument.
    {[
      let run (module S : RECOVERY) e =
        let evidence = S.recover e in
        match check e evidence with
        | Ok () -> Ok evidence
        | Error defect -> Error defect
      (* run (module Reference) e or run (module Extracted) e *)
    ]}

    Type parameters name three roles, which may use the same OCaml type.
    Constructors distinguish the two forms of evidence.
    The caller supplies terminating, deterministic functions and equivalence
    relations. Histories, records, targets and comparisons must remain stable
    throughout construction, checking and use. Equal histories must give
    equal records and equal targets. The list may be empty or contain repeats.
    The guarantee concerns this list. Only the caller can justify that it
    covers an intended population.

    [observe] and [target] need only accept listed histories. Comparisons
    must also handle representatives offered as evidence or lookup keys.
    A solver need not call [equal_history] at all. A checker uses it to
    recognize witnesses in the list. Callbacks may be called more than
    once and in any order. Exceptions propagate to the caller. *)

type ('h, 'r, 't) experiment = {
  histories : 'h list;
  observe : 'h -> 'r;
  target : 'h -> 't;
  equal_history : 'h -> 'h -> bool;
  equal_record : 'r -> 'r -> bool;
  equal_target : 't -> 't -> bool;
}

(** Equality in every clause means the corresponding supplied comparison.
    A decoder is a finite list with one entry per observed record class, in any
    order. Every history in that class must have the indicated target.
    The row count is the number of record classes. Distinct classes may
    give the same target. Representatives need only be equivalent.
    There are no extra entries. The empty experiment has the empty decoder.
    Conflict witnesses must match listed histories with equal records and
    unequal targets. Either order and any valid pair are acceptable. The
    supplied solvers return actual list members. For arbitrary evidence,
    resolve a checked witness [x] to a member before measuring it, using
    [List.find_opt (e.equal_history x) e.histories].
    Compare answers by checking both and comparing their constructors.
    Never use OCaml structural equality on the evidence. *)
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
  | Missing_history of 'h  (** Submitted witness without a listed match. *)
  | Different_records of 'h * 'h  (** Resolved, listed histories. *)
  | Equal_targets of 'h * 'h  (** Resolved, listed histories. *)
  | Duplicate_record of 'r  (** Proposed key with an equivalent second entry. *)
  | Unobserved_record of 'r  (** Proposed key outside the observed classes. *)
  | Uncovered_history of 'h  (** Listed history without a matching row. *)
  | Wrong_target of 'h * 't  (** Listed history and proposed target. *)

(** Check the proposed evidence directly against the experiment. Membership
    uses [equal_history]. Check observations and targets on listed histories.
    This runtime check presupposes the caller's laws above. *)
val check : ('h, 'r, 't) experiment -> ('h, 'r, 't) answer ->
  (unit, ('h, 'r, 't) error) result

(** Look up a record in a valid decoder with the experiment's comparison.
    [None] means the record was unobserved. Validate proposed data first.
    [let decode = lookup e rows] needs only [e.equal_record] and the rows.
    Use the same comparison for validation and decoding. *)
val lookup : ('h, 'r, 't) experiment -> ('r * 't) list -> 'r -> 't option

(** Independently written implementations of the same signature.
    [Extracted] adapts a Rocq construction proved for equivalence relations.
    The proof concerns the construction before extraction. The OCaml
    compiler, adapter, callbacks, resource limits and checker lie outside it.
    No check runs implicitly. Use [check] on the original experiment.
    Only the supplied implementations undertake the cost bounds in the
    README. A replacement has no ordering or hash function to rely on. *)
module Reference : RECOVERY
module Extracted : RECOVERY
