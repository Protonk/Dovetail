# Publish an observation

An instrument supplies a measurement and the comparison on its readings.
It can be a source in one experiment and the target in another. A population
supplies a list of histories and the comparison on histories.
The [public interface](observation/observation.mli) is in the Dune library
`dovetail-recovery.observation`, installed alongside [Recovery](lib/recovery.mli).

To save one instrument’s readings before a target is known, see
[recording and replay](RECORDINGS.md). The same guide shows how to
attach a history to a row and check two workers’ disagreeing answers.
If full recovery fails, [check what remains possible](PARTIAL.md)
with `Split` and `Alternatives`.

After [installing the package](README.md) and setting `OCAMLPATH`, put
three files in a fresh directory. Save this as `dune-project`.

~~~dune
(lang dune 3.0)
~~~

Save this as `dune`.

~~~dune
(executable (name sample) (libraries dovetail-recovery dovetail-recovery.observation))
~~~

Save this as `sample.ml`. A reading of either bit alone leaves two possible
numbers. Together the two bits determine the number on this population.

~~~ocaml
open Observation

let low = { read = (fun n -> n mod 2); equal = Int.equal }
let high = { read = (fun n -> n / 2); equal = Int.equal }
let number = { read = Fun.id; equal = Int.equal }
let both = pair high low
let p = { members = [0;1;2;3]; same = Int.equal }

let ok = function Ok x -> x | Error _ -> failwith "invalid proposal"

let () =
  let original = experiment p low number in
  ok (Recovery.check original (Recovery.Conflict (0,2)));
  let small = ok (restrict original [0;1]) in
  ok (Recovery.check small (Recovery.Decoder [0,0; 1,1]));
  let solver = (module Recovery.Extracted : Recovery.RECOVERY) in
  let forward, reverse = equivalent solver p both number in
  let e = experiment p both number in
  ok (Recovery.check (experiment p number both) reverse);
  match forward with
  | Recovery.Conflict _ -> failwith "expected a decoder"
  | Recovery.Decoder rows ->
      let first = ok (Decoder.validate e rows) in
      let odd = forget low ~map:(fun r -> r = 1) ~equal:Bool.equal in
      let second = ok (Decoder.validate (experiment p number odd)
                         [0,false; 1,true; 2,false; 3,true]) in
      let joined = ok (Decoder.compose (experiment p both odd) first second) in
      let report = experiment p both (pair number odd) in
      let combined = ok (Decoder.pair report first joined) in
      let smaller = ok (restrict report [1;3]) in
      let saved = ok (Decoder.restrict smaller combined) in
      match Decoder.lookup saved (1,1), Decoder.lookup saved (1,0) with
      | Some (3,true), None -> print_endline "11 is three and odd. We dropped 10."
      | _ -> failwith "wrong lookup"
~~~

Run `dune exec --root . ./sample.exe`. Substitute `Recovery.Reference` or
a module implementing `Recovery.RECOVERY` without changing the experiment.

## Which way does refinement go?

Fix a population. Write $R_A$ for the pairs of listed histories whose A
readings agree. **A refines B** when $R_A \subseteq R_B$. For instance,
the number determines its low bit, while 0 and 2 witness the failure of
the reverse direction in the sample.

* Inclusion is reflexive and transitive. Inclusion both ways means
  equality of the relations, an equivalence relation on instruments.
  When the reading comparisons are equivalences this says exactly that
  the two partitions coincide.
* A pair agrees precisely on the intersection of the two relations.
  It refines both components. Anything refining both refines their pair.
  Intersection is associative, commutative and idempotent, so these laws
  hold for pairs up to mutual refinement, even with different OCaml types.
* Taking fewer histories preserves inclusion. Applying a transformation
  that respects the input comparison preserves each old agreement and
  can add new ones. See [what goes wrong](#where-an-assumption-matters)
  if that condition fails.

For a finite population with decidable equivalences, take one row per
observed A class. Its B reply works for the entire class precisely when
inclusion holds. If inclusion fails, two histories in the same A class
with different B replies give a checkable conflict.

## What can another contributor check?

* `refines solver p a b` asks whether equal A readings always give equal B
  readings on p. A decoder has exactly one row per observed A class. A
  conflict exhibits two compatible histories with incompatible answers.
  `equivalent solver p a b` returns both raw answers in order, A to B
  and B to A. They may both be conflicts.
* Check either answer with `Recovery.check (experiment p a b) answer`,
  swapping the observations for the reverse direction. An invalid proposal
  leaves the question open. A valid conflict refutes every decoder under
  the stated laws. The [evidence client](exchange/verify.ml) runs without
  calling either search.
* `Decoder.validate e rows` checks the proposed table and binds the input
  comparison. `Decoder.lookup d r` needs no other argument. `None` means
  no key represents the query. Use `Decoder.rows d` to inspect or send the
  raw table. Validate it in the receiving experiment.
* `Decoder.compose ac ab bc` looks up every AB reply using the comparison
  of BC, retains the AB keys, then checks the resulting table on AC.
  This repeats validation only. Success is guaranteed for A, B and C on
  the same population under the same conventions, even when equivalent
  representatives differ. The second decoder must accept all intermediate
  representatives as queries. A missing middle reading identifies a
  key outside its domain. A total join can also give incorrect answers
  if two instruments of the same OCaml type mean different things.
  Either failure concerns these tables. A different AC decoder may work.
* `Decoder.pair destination ab ac` takes two tables **from the same
  source**. For each AB key, it asks AC for the other reply, even if AC
  stores a different representative or has another row order. It checks
  the result on `experiment p a (pair b c)`. A missing key gives
  `Missing_middle key`. Both operations keep AB's keys in order.
  The dual question, whether a pair of **sources** recovers a target,
  needs its own evidence. Two individual conflicts may involve different
  histories. See the [cutting and printing experiment](exchange/strips.ml).
* `Decoder.restrict smaller d` filters the old rows by the keys observed
  in the destination experiment, keeping their order and representatives.
  It validates the remaining rows there. This differs from
  `Observation.restrict`, which selects the histories to measure.
  None of the three decoder operations calls a recovery solver. All three
  return a fresh checked decoder using the destination comparison on success.

## How much work does restriction take?

With $m$ old rows and $n$ destination histories, `Decoder.restrict` marks
each row whose key matches some destination reading. It measures a history
once during this pass, compares the reading with each unmarked key and
stops when every row is marked or the histories run out. It uses $O(m)$
auxiliary space and at most $mn$ record comparisons before validation.
Only the current reading needs to be held. The ordinary checker then uses
at most $n$ more source measurements and $n$ target measurements. Thus
even a rejected restriction costs at most $2n$ source measurements.
These counts concern the roles of callbacks. A target may itself use
the same instrument as the source.

The [counting control](test/composition.ml) uses ordered keys 0 through
511 and replies modulo two. On the same list the old row-by-row filter
and validation take 131,840 source measurements. Marking and validation
take 1,024. On the two histories 0 and 511 the counts are 1,025 and 4.
If the destination compares by parity, both keys 2 and 0 match a single
reading of 0. Retaining both in that order lets validation report
`Duplicate_record 0`. Keeping just the first would certify a different
proposal.

## How should a recipient handle a rejection?

Both joins query the second table before validating the destination.
Composing identity tables on [0;1] and [0] for a destination [0] gives
`Missing_middle 1` even though the destination never needs 1. Restrict
the first table to [0] before joining to eliminate that query.
For `Wrong_target (h, (y,z))` in a paired proposal, measure the paired
target once at h. Compare its first reading to y using the first target's
comparison and its second to z using the second comparison. This reveals
which components disagree. Neither diagnostic assigns blame to a
contributor. Check the population and the measurement conventions too.

## Which conclusions travel?

All statements below fix the instruments and their comparisons. Supply
finite lists, terminating deterministic functions and equivalence relations.
Equal histories must give equivalent readings. Measurement need only work
on listed histories. Comparisons must work on all relevant representatives
including externally supplied evidence and lookup arguments. Copy mutable
input before publication if it could change. A checked decoder retains
its comparison and raw rows. Comparisons can receive arguments in either
order. Symmetry lets validation and lookup agree even when one compares
reading to key and the other key to query. A checked decoder contains a
function. Polymorphic equality on decoders or successful results can raise
when the rows agree. Default marshalling also fails. To exchange a table,
send the raw rows in a format appropriate to their types and revalidate
on receipt. A checked decoder cannot freeze closures or client values,
establish the laws of callbacks or justify coverage of an intended population.

| Change | What survives |
|---|---|
| Restrict to a subpopulation | Every positive refinement. Keep only rows with observed keys in the smaller file. An unchanged table remains exact iff every old key class still occurs. A conflict travels iff both witness classes remain. |
| Enlarge a population | Every old conflict. An old table is still valid iff every added history matches an existing key and receives the indicated target. New key classes require new rows, even when recovery remains possible. |
| Reorder or repeat members | Both verdicts and evidence survive. The solver may return a different witness or representative. |
| Change measurements or comparisons | Static types alone convey no compatibility. Recheck proposed evidence on the new experiment. |

`restrict e requests` returns an experiment using the original listed
representatives. A missing member returns an error. To apply a different
instrument to the same smaller population use
`{ members = small.histories; same = small.equal_history }` with
`small` the resulting experiment. A checked lookup still describes its
original domain. Pruning is guaranteed to work on a restriction with the
same instruments. Its type cannot certify inclusion. On any other file,
success certifies the returned rows on that file alone.

One conflict can serve several purposes. If A agrees and B disagrees
on two histories, every coarsening of A still agrees there and every
refinement of B still disagrees. Keep the same witnesses and check
them on the new experiment. A finer source or coarser target can
remove that conflict.

## Where an assumption matters

The [executable controls](test/composition.ml) exhibit these cases.

1. Give histories 0, 1 and 2 a constant record and the history itself as
   target. Declare targets equal if identical or either is 1. The table
   returning 1 agrees with every target separately. The conflict (0,2)
   also passes. The comparison is nontransitive. Calling
   `check_equivalence near [0;1;2]` for that comparison returns
   `Error (Not_transitive (0,1,2))`. The same audit on [0;1] succeeds.
   The optional audit checks reflexivity, symmetry and transitivity on
   the supplied sample only. It does not check agreement of measurements
   on equivalent histories.
2. Retain raw integers but compare them by parity. Applying the identity
   function and switching to integer equality separates 0 and 2.
   A lawful `forget a ~map ~equal` requires that equivalent A readings
   map to equivalent outputs. On a fixed population of distinct histories,
   refinement from A to the result tests exactly this implication on the
   measured inputs. A Boolean oddness reading and an integer compared by
   parity induce the same partition despite their different types.
3. On histories 0 and 1, the low bit determines the number. Adding 2
   gives the conflict (0,2). Splitting the enlarged list into [0;1] and
   [2] hides it. Combining local answers requires a reason that
   equivalent records always belong to the same part, or a global check.
4. The table [0 ↦ 0, 1 ↦ 1] validates on [0;1] with either ordinary
   integer equality or parity on keys. Query 2 is absent under the first
   and returns 0 under the second. The legacy `Recovery.lookup` accepts
   either experiment with the raw rows. Each checked decoder uses the
   comparison it received at validation.

From the package directory run `dune runtest --root .` for all controls,
`dune exec --root . exchange/visit.exe` for the first contributors'
instruments and `dune exec --root . exchange/verify.exe` for a separate
check of tables and witnesses. To try an exchange using the
[raw strip tables](exchange/strip_evidence.ml), run
`dune exec --root . exchange/receive.exe`. The [recipient](exchange/receive.ml)
uses only the public interfaces, the instruments and the supplied evidence.
