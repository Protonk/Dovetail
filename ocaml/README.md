# Recover a target from a finite record

Give the library the possible histories, what can still be seen, and what
you want to know. It returns a finite decoder or two histories that the
observation leaves indistinguishable despite their different answers.

To publish a measurement, compare two instruments or compose validated
tables, see [Composable observations](OBSERVATIONS.md). The original
recovery interface remains independently usable.
To reuse measurements in a later experiment or diagnose disagreement
between workers, see [recording and replay](RECORDINGS.md).
If one reading admits several answers, [find the cases to revisit](PARTIAL.md)
or [try different measurement schedules](EXPERIMENTS.md).

This directory builds on its own. It uses the OCaml standard library
and Dune language 3.0. We tested OCaml 5.5.2 and Dune 3.25.0. The use of
`List.find_map` requires at least OCaml 4.10. We have not tested the
oldest compatible versions. From this directory run

~~~sh
dune build --root .
dune runtest --root .
dune exec --root . examples/circle.exe
dune exec --root . examples/clocks.exe
dune exec --root . interop/meeting.exe
~~~

The [parallel measurement example](recordings/parallel.ml) uses domains
and is enabled only with OCaml 5 or later. The installed libraries do
not depend on domains.

To use it from a different Dune project, install it into your chosen
prefix and put that prefix's `lib` directory on `OCAMLPATH`. For example,
from this directory run

~~~sh
prefix=$(mktemp -d)
dune build --root . @install
dune install --root . --prefix "$prefix"
export OCAMLPATH="$prefix/lib${OCAMLPATH:+:$OCAMLPATH}"
~~~

The library name in a Dune stanza is `dovetail-recovery`. Its public
OCaml module is [Recovery](lib/recovery.mli). Give your own files names
other than `recovery.ml` to avoid shadowing it. The generated sources are
included. Neither a proof assistant nor a connection to a server is needed.

## A client

Save the following as `sample.ml` in a fresh directory.

~~~ocaml
open Recovery

let by_length = {
  histories = ["ash"; "oak"; "elm"];
  observe = String.length;
  target = Fun.id;
  equal_history = String.equal;
  equal_record = Int.equal;
  equal_target = String.equal;
}

let run (module S : RECOVERY) e =
  let answer = S.recover e in
  match check e answer with
  | Error _ -> failwith "Invalid evidence"
  | Ok () -> answer

let () =
  match run (module Reference) by_length with
  | Conflict (x, y) -> Printf.printf "%s and %s have equal lengths.\n" x y
  | Decoder _ -> failwith "The lengths should coincide"
~~~

Save this as `dune-project` in the same directory.

~~~dune
(lang dune 3.0)
~~~

Save this as `dune` beside it and run `dune exec --root . ./sample.exe`.

~~~dune
(executable (name sample) (libraries dovetail-recovery))
~~~

The three names all have length three. Any two distinct names certify
failure. A first letter distinguishes them. Append this code to `sample.ml`
and run `dune exec --root . ./sample.exe` again.

~~~ocaml
let by_initial = {
  by_length with
  observe = (fun s -> s.[0]);
  equal_record = Char.equal;
}

let () =
  match run (module Extracted) by_initial with
  | Conflict _ -> failwith "The initials should differ"
  | Decoder table ->
      let decode = lookup by_initial table in
      match decode 'a', decode 'z' with
      | Some "ash", None -> print_endline "a gives ash. No name starts with z."
      | _ -> failwith "Unexpected lookup"
~~~

`Recovery.lookup` takes the comparison from the experiment supplied
at lookup. To keep the validated comparison with a table, use
[`Observation.Decoder.validate` and `Decoder.lookup`](OBSERVATIONS.md#what-can-another-contributor-check).
The companion library also lets a recipient pair, compose and restrict
validated tables without calling a solver.

## Replacing the solver

The client takes a module satisfying `RECOVERY`. Either solver works in
both calls. A new implementation in `other.ml` need
only open `Recovery` and define the polymorphic function `recover`. Pass
`(module Other)` at the call site. The [two independent contributions](interop/)
meet in a [client](interop/meeting.ml). The third solver is a
test participant and stays outside the installed library. To exercise a
new solver, save it as `test/other.ml`, add `(module Other)` to `candidates`
in [solvers.ml](test/solvers.ml) and run `dune runtest --root .`. The controls
include a solver that groups histories starting from the end of the list.

Check an answer against the original experiment. If it is valid, its
constructor settles the question. Order of entries, representatives,
order of witnesses and the choice among conflicts may all differ.
A rejected proposal leaves the mathematical question open. If a supplied
solver's answer fails validation, check the experiment's laws as well as
the software. For example, OCaml's `(=)` fails reflexivity on a floating
point NaN. Use `Float.equal` if all NaNs belong in one class.

## What a caller supplies

* Include every relevant history. A restricted list can make recovery
  possible. The empty list gives an empty decoder. Repetitions are allowed.
* State the three equalities. Each must be reflexive, symmetric and
  transitive. Equivalent histories must agree under both measurements.
  The [necklace](interop/experiment.ml) compares unordered photographs
  with multiplicity and identifies targets up to rotation or reflection.
  With four-bead pictures there are four record classes even when there
  are only three target classes.
* Keep values and callbacks stable for the life of the experiment and
  its evidence. A function reading a changing buffer needs a snapshot.
  The library cannot copy arbitrary client values or prove these laws.
  For example, declare targets equal if identical or either is 1.
  On histories 0, 1 and 2 with constant observation and identity target,
  a decoder returning 1 and the conflict (0,2) both pass. The missing
  law is transitivity. See the [counterexample](test/boundaries.ml) and
  the [finite audit](OBSERVATIONS.md#where-an-assumption-matters).
* Both supplied solvers return actual listed witnesses. An independently
  submitted `Conflict (x, y)` can pass the check with equivalent witnesses.
  If your measurements are defined only on the list, first obtain a listed
  representative of `x` with `List.find_opt (e.equal_history x) e.histories`
  and likewise for `y`. The checker does this internally.

For a fuller example, [the circle](examples/circle.ml) adds parity to
the first observation. It uses the four specified integer representatives
in zero through 54. Adding 55 would change parity. The [two clocks](examples/clocks.ml)
show how identical observations can support recovery on one list of times
and fail on a longer one.

## Cost with equality alone

For `n` histories and `u` observed record classes both supplied solvers
use at most `n * u` record comparisons and keep up to `u` representatives.
They search the newest class first. Both scans and the final table
conversions use constant stack outside callbacks. The extracted conversion
builds a temporary reversed list to restore its newest-first order.
Reference returns the oldest class first. Clients must accept any order.

For a proposed decoder of `m` rows the checker marks the first matching
row for each history and checks its reply. If any row is unused, the
checker compares its key with the used keys to distinguish a duplicate
from an unobserved key. A later duplicate can never receive a mark.

On success each history is measured once with each function. The number
of record comparisons is the sum of the one-based matching row positions,
at most `n * m`. Putting common records first can save work. Failure can
require up to `min(n, m)` extra comparisons to diagnose an unused row.
Auxiliary space is proportional to the submitted row count even on
failure. A valid table has `m = u`, so callers can reject more than `n`
rows before checking if memory is limited. For a conflict, two membership
searches cost at most `2 * n` history comparisons. A lookup searches at
most `m` rows.

These counts exclude the cost of callbacks. Exceptions propagate. The
signature supplies no ordering or hash function and requires no particular
search order of a replacement. For large inputs with a separate partition
function on records, you can check smaller experiments if equivalent
records always land in the same part. Every conflicting pair then occurs
in one part. If every part decodes, concatenate their tables. Splitting one
class across parts can hide a conflict.

## Verification from the repository root

Run `./scripts/check-recovery` offline in a plain copy with Rocq 9.3.0,
OCaml and Dune. It checks extraction and installation, including the
literal guide examples. An external client can use validated decoders,
splits and reports of alternatives. Separate attempts to build each
private record directly must fail to compile. These probes target the
current field names.

In a second disposable build the check replaces Reference, Extracted and
Alternative with distinct fatal exits. It exercises each entry point,
then runs `verify`, `receive`, [the replay recipient](transfer/replay.ml),
[the screen reader](orders/review.ml) and the two [diagnostic clients](diagnostics/)
with those traps live. Six further builds separately change a reply, a
conflict, the coverage of all recordings and the key of a witnessed row,
or hide an open reading or a possible answer. Each must compile and
fail at the corresponding check. Changing an aperture and its proposed
reply together must pass replay and fail a live comparison. These controls
cover those calls and proposals on the tested inputs. Other implementations
of search could escape the traps.

For an OCaml release run `./scripts/check-recovery-release` or give it
a trusted commit as its argument. It exports that commit (default `HEAD`) to a
fresh directory and executes that revision’s own installation check there. This
excludes working-tree additions such as a local solver missing from the
commit. The release command needs Git. The repository-wide
`./scripts/check.sh` also checks work outside the OCaml package.
