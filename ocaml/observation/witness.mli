(** A proposed decoder row together with a history that uses it. The
    history is evidence to check, even when another party validated it. *)
type ('h, 'r, 't) row = { history : 'h; key : 'r; reply : 't }

(** [attach e rows] checks the whole decoder with [Recovery.check]. For
    each row it selects the first listed history with a matching reading.
    Order and both submitted representatives are preserved. This makes
    another pass over histories for each row and retains the chosen
    histories. The stability and equivalence laws of [Recovery] apply. *)
val attach : ('h, 'r, 't) Recovery.experiment -> ('r * 't) list ->
  (('h, 'r, 't) row list, ('h, 'r, 't) Recovery.error) result

(** [check_row e row] resolves the submitted history against [e.histories]
    and checks the singleton proposal on that listed member. Success
    returns the member. A mismatched key gives [Recovery.Uncovered_history].
    This checks one occurrence only. Other histories may disagree. *)
val check_row : ('h, 'r, 't) Recovery.experiment -> ('h, 'r, 't) row ->
  ('h, ('h, 'r, 't) Recovery.error) result

(** [conflict e left right] checks both supplied rows on their respective
    listed members, then checks the conflict on the recipient's experiment.
    Success returns a raw [Recovery.Conflict] for independent checking.
    Rejection concerns this submission. Other witnesses may work. *)
val conflict : ('h, 'r, 't) Recovery.experiment ->
  ('h, 'r, 't) row -> ('h, 'r, 't) row ->
  (('h, 'r, 't) Recovery.answer, ('h, 'r, 't) Recovery.error) result
