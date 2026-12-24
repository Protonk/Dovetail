(** Enumerate each observed record and reply combination once modulo
    the two supplied comparisons. Keys and replies can be equivalent
    representatives of actual readings. The stability and equivalence
    obligations of [Recovery] apply. *)
type ('h, 'r, 't) raw = ('h, 'r, 't) Witness.row list

(** Ask the solver for a table on paired readings with a constant target.
    Check it and attach listed witnesses. Return raw evidence. *)
val propose : (module Recovery.RECOVERY) -> ('h, 'r, 't) Recovery.experiment ->
  (('h, 'r, 't) raw, ('h, 'r * 't, unit) Recovery.error) result

type ('h, 'r, 't) t

type ('h, 'r, 't) error =
  | Invalid_row of ('h, 'r, 't) Recovery.error
  | Invalid_table of ('h, 'r * 't, unit) Recovery.error

(** Resolve and check each proposed row against a recipient member, then
    check exact coverage of the observed pairs. No solver runs here. *)
val validate : ('h, 'r, 't) Recovery.experiment -> ('h, 'r, 't) raw ->
  (('h, 'r, 't) t, ('h, 'r, 't) error) result

(** All alternatives for this record in submission order, with listed
    recipient witnesses. An empty list means an unseen key. Uses the
    original record comparison. Values and callbacks must remain stable. *)
val lookup : ('h, 'r, 't) t -> 'r -> ('h, 'r, 't) Witness.row list
