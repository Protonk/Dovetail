(** Finite instruments. Use the Dune library [dovetail-recovery.observation].
    The two records can be published independently. Applying either
    observation to a population requires stable, terminating callbacks,
    equivalences and agreement of readings on equal members. Repetitions
    and empty lists are allowed. Comparisons may receive arguments in either
    order and must be symmetric. Conclusions concern only listed histories. *)

type 'h population = { members : 'h list; same : 'h -> 'h -> bool }
type ('h, 'a) t = { read : 'h -> 'a; equal : 'a -> 'a -> bool }

(** Attach a listed history to each proposed decoder row and check
    disagreements between contributors on the recipient's experiment. *)
module Witness = Witness

(** Certify which source readings settle the target and which histories
    need more information. *)
module Split = Split

(** Check the complete set of possible replies at each source reading,
    with a listed witness for every possibility. *)
module Alternatives = Alternatives

(** [experiment p a b] asks to recover [b] from [a]. Use [Recovery.check]
    on this experiment to verify any answer without running a solver. *)
val experiment : 'h population -> ('h, 'a) t -> ('h, 'b) t ->
  ('h, 'a, 'b) Recovery.experiment

(** [refines solver p a b] gives a decoder A to B or two histories with
    equal A readings and unequal B readings. As with [Recovery.RECOVERY]
    implementations, check raw answers before relying on them. *)
val refines : (module Recovery.RECOVERY) -> 'h population ->
  ('h, 'a) t -> ('h, 'b) t -> ('h, 'a, 'b) Recovery.answer

(** Return both answers, A to B and B to A, even if the first fails. *)
val equivalent : (module Recovery.RECOVERY) -> 'h population ->
  ('h, 'a) t -> ('h, 'b) t ->
  ('h, 'a, 'b) Recovery.answer * ('h, 'b, 'a) Recovery.answer

(** Both readings are retained. Equality is componentwise. *)
val pair : ('h, 'a) t -> ('h, 'b) t -> ('h, 'a * 'b) t

(** [restrict e members] keeps the requested order and multiplicities.
    Match each request using [e.equal_history] and use the first listed
    representative, so no measurement receives an unlisted argument.
    [Error x] identifies the first missing member. *)
val restrict : ('h, 'a, 'b) Recovery.experiment -> 'h list ->
  (('h, 'a, 'b) Recovery.experiment, 'h) result

(** [forget a ~map ~equal] reads [map (a.read h)]. The caller must ensure
    [a.equal x y] implies [equal (map x) (map y)]. The type cannot enforce
    this. Without it even a deterministic map can reveal a distinction.
    Test the implication on a population by checking refinement from [a]
    to the result, provided both instruments respect history equality. *)
val forget : ('h, 'a) t -> map:('a -> 'b) -> equal:('b -> 'b -> bool) -> ('h, 'b) t

type 'a violation =
  | Not_reflexive of 'a
  | Not_symmetric of 'a * 'a
  | Not_transitive of 'a * 'a * 'a

(** Exhaust all singles, pairs and triples in the given finite sample.
    Include proposed representatives and future queries if relevant.
    Success says nothing about other values, consistency with history
    equality, mutation or subsequent changes in callback behaviour. *)
val check_equivalence : ('a -> 'a -> bool) -> 'a list -> (unit, 'a violation) result

module Decoder : sig
  (** A table validated with its input comparison. No values are copied.
      The caller must keep all relevant values and callbacks stable.
      Checked decoders contain functions. Polymorphic equality and default
      marshalling can raise, including on results containing a decoder.
      Inspect [rows] or transmit the rows and validate them on receipt. *)
  type ('a, 'b) t

  (** Run [Recovery.check] on the proposed decoder. Only success creates
      a usable value. For a conflict use [Recovery.check] directly. *)
  val validate : ('h, 'a, 'b) Recovery.experiment -> ('a * 'b) list ->
    (('a, 'b) t, ('h, 'a, 'b) Recovery.error) result

  val rows : ('a, 'b) t -> ('a * 'b) list
  val lookup : ('a, 'b) t -> 'a -> 'b option

  (** Keep the rows whose keys occur according to the destination experiment,
      preserving order and representatives. Validate there without a solver.
      Success is guaranteed for a restriction with unchanged instruments.
      On other populations success certifies only the resulting table there.
      If several old keys match one reading, all go to validation.
      For m rows and n histories, marking uses O(m) auxiliary space, at
      most n source measurements and at most m*n record comparisons.
      Validation adds at most n source and n target measurements. *)
  val restrict : ('h, 'a, 'b) Recovery.experiment -> ('a, 'b) t ->
    (('a, 'b) t, ('h, 'a, 'b) Recovery.error) result

  (** Both joins look up the first table's rows before checking the
      destination. A missing key can stop the join even for an irrelevant
      row. Neither error identifies a contributor at fault. For a paired
      [Recovery.Wrong_target], compare the proposed components with a fresh
      destination measurement using their respective target comparisons. *)
  type ('h, 'a, 'b, 'c) composition_error =
    | Missing_middle of 'b
    | Invalid_result of ('h, 'a, 'c) Recovery.error

  (** [compose ac ab bc] looks up each AB reply in BC, then validates
      the resulting table on [ac]. No solver is used. Success is guaranteed
      for the same three instruments on the same population. Comparisons
      must accept all intermediate representatives. Types alone do not tie
      the populations or middle comparisons together. Failure concerns this
      attempted composition and does not disprove refinement. *)
  val compose : ('h, 'a, 'c) Recovery.experiment -> ('a, 'b) t -> ('b, 'c) t ->
    (('a, 'c) t, ('h, 'a, 'b, 'c) composition_error) result

  (** [pair destination ab ac] keeps AB keys in order and pairs each reply
      with the AC lookup at that key. [Missing_middle x] identifies an AB
      key absent under AC's comparison. Validate against A to (B,C) without
      a solver. Success is guaranteed on the same population with the same
      instruments and comparisons accepting all proposed representatives. *)
  val pair : ('h, 'a, 'b * 'c) Recovery.experiment -> ('a, 'b) t -> ('a, 'c) t ->
    (('a, 'b * 'c) t, ('h, 'a, 'a, 'b * 'c) composition_error) result
end

(** Read one instrument now and use the submitted readings on a recipient's
    population later. Values are shared. Keep them and the comparisons stable.
    The recipient supplies the intended population and equivalences. *)
module Recording : sig
  type ('h, 'a) rows = ('h * 'a) list

  type ('h, 'a) error =
    | Missing of 'h
    | Disagree of ('h * 'a) * ('h * 'a)

  (** [take a histories] calls [a.read] once per supplied occurrence, in
      order, preserving the contributor's representatives. The caller chooses
      the list accepted by this reader. Concurrent callers must ensure their
      callbacks and shared values are safe for concurrent use. *)
  val take : ('h, 'a) t -> 'h list -> ('h, 'a) rows

  (** [replay p ~equal rows] visits the classes of [p.members] in first
      occurrence order. [Missing h] identifies an intended member with no
      match under [p.same]. [Disagree (first, other)] gives the first matching
      submission and the first later match with an unequal reading. Ignore
      classes outside [p]. Comparisons must accept submitted representatives.

      On success [read] returns the first submitted reading for each covered
      class and raises [Invalid_argument] outside these classes. Use [equal]
      when consuming replies. Equivalent readings can differ in representation.

      Replay calls no measuring instrument. Coverage concerns classes only.
      To distinguish scheduled occurrences include their identifiers in
      histories and in [p.same]. The caller must justify the provenance of
      the readings and any claim about live instruments. *)
  val replay : 'h population -> equal:('a -> 'a -> bool) -> ('h, 'a) rows ->
    (('h, 'a) t, ('h, 'a) error) result
end
