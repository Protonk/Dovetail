(** Locally settled replies and evidence of ambiguity on a finite file.
    The stability and equivalence obligations of [Recovery] apply. *)
type ('h, 'r, 't) raw = {
  settled : ('r * 't) list;
  conflicts : ('h * 'h) list;
}

(** Ask the supplied solver about the remaining histories. Check each
    answer before removing the entire class of a conflict or accepting
    a decoder. The result is raw evidence for the recipient to validate. *)
val propose : (module Recovery.RECOVERY) -> ('h, 'r, 't) Recovery.experiment ->
  (('h, 'r, 't) raw, ('h, 'r, 't) Recovery.error) result

(** A split checked on one population with its record comparison. *)
type ('h, 'r, 't) t

(** Check every conflict on the recipient's file and the proposed decoder
    on all histories outside the witnessed record classes. Repeated valid
    conflicts for a class are allowed. No solver runs here. *)
val validate : ('h, 'r, 't) Recovery.experiment -> ('h, 'r, 't) raw ->
  (('h, 'r, 't) t, ('h, 'r, 't) Recovery.error) result

type 't status = Settled of 't | Open | Unseen

(** [classify d key] uses the validating experiment's record comparison,
    including for aliases. Keep callbacks and values stable through use.
    It returns the proposed representative for a settled key, [Open] for
    a witnessed conflict class and [Unseen] otherwise. *)
val classify : ('h, 'r, 't) t -> 'r -> 't status

(** All listed histories in open classes, in recipient order including
    repetitions. The returned work list contains no submitted replies. *)
val outstanding : ('h, 'r, 't) t -> 'h list
