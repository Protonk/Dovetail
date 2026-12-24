# Publish an observation

An instrument supplies a measurement and the comparison on its readings.
It can be a source in one experiment and the target in another. A population
supplies a list of histories and the comparison on histories.
The [public interface](observation/observation.mli) is in the Dune library
`dovetail-recovery.observation`, installed alongside [Recovery](lib/recovery.mli).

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
      match Decoder.lookup joined (1,1), Decoder.lookup joined (2,0) with
      | Some true, None -> print_endline "11 is odd. (2,0) was never observed."
      | _ -> failwith "wrong lookup"
~~~

Run `dune exec --root . ./sample.exe`. Substitute `Recovery.Reference` or
a module implementing `Recovery.RECOVERY` without changing the experiment.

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

## Which conclusions travel?

All statements below fix the instruments and their comparisons. Supply
finite lists, terminating deterministic functions and equivalence relations.
Equal histories must give equivalent readings. Measurement need only work
on listed histories. Comparisons must work on all relevant representatives
including externally supplied evidence and lookup arguments. Copy mutable
input before publication if it could change. A checked decoder retains
its comparison and raw rows. It cannot freeze closures or client values,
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
original domain. For a checked decoder on a different file, validate
the appropriate rows there.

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
check of tables and witnesses.
