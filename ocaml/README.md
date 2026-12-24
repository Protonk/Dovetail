# Recover a target from a finite record

Give the library the possible histories, what can still be seen, and what
you want to know. It returns a finite decoder or two histories that the
observation leaves indistinguishable despite their different answers.

This directory builds on its own. The code uses OCaml's standard library
including `List.find_map` (OCaml 4.10 or later) and Dune language 3.0.
We tested OCaml 5.5.2 and Dune 3.25.0. From this directory run

~~~sh
dune build
dune runtest
dune exec examples/circle.exe
dune exec examples/clocks.exe
dune exec interop/meeting.exe
~~~

To use it from a different Dune project, install it into your chosen
prefix and put that prefix's `lib` directory on `OCAMLPATH`. For example,
from this directory run

~~~sh
prefix=$(mktemp -d)
dune build @install
dune install --prefix "$prefix"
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

In that directory run

~~~sh
printf '%s\n' '(lang dune 3.0)' > dune-project
printf '%s\n' '(executable (name sample) (libraries dovetail-recovery))' > dune
dune exec ./sample.exe
~~~

The three names all have length three. Any two distinct names certify
failure. A first letter distinguishes them. Append this code to `sample.ml`
and run `dune exec ./sample.exe` again.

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

## Replacing the solver

The client takes a module satisfying `RECOVERY`. Either solver works in
both calls. A new implementation in `other.ml` need
only open `Recovery` and define the polymorphic function `recover`. Pass
`(module Other)` at the call site. The [two independent contributions](interop/)
meet in a [client](interop/meeting.ml). The third solver is a
test participant and stays outside the installed library. To exercise a
new solver, save it as `test/other.ml`, add `(module Other)` to `candidates`
in [solvers.ml](test/solvers.ml) and run `dune runtest`. The controls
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
  The [counterexample](test/boundaries.ml) shows how an invalid comparison
  can let contradictory evidence through.
* Both supplied solvers return actual listed witnesses. An independently
  submitted `Conflict (x, y)` can pass the check with equivalent witnesses.
  If your measurements are defined only on the list, first obtain a listed
  representative of `x` with `List.find_opt (e.equal_history x) e.histories`
  and likewise for `y`. The checker does this internally.

## Cost with equality alone

For `n` histories and `u` observed record classes both supplied solvers
use at most `n * u` record comparisons and keep up to `u` representatives.
They search the newest class first. Both scans and the final table
conversions use constant stack outside callbacks. The extracted conversion
builds one temporary reversed list to preserve the original row order.

For a proposed decoder of `m` rows the checker uses at most
`m * (m - 1) / 2 + n * m` record comparisons and space proportional to
`m`. It checks each pair of keys for duplication, then scans the histories
once, marking the rows it uses. On success it measures each history once
with each function. The number of search comparisons is then the sum of
the one-based matching row positions. Putting common records first can save
work. For a conflict, two membership searches cost at most `2 * n` history
comparisons. A lookup searches at most `m` rows.

These counts exclude the cost of callbacks. Exceptions propagate. The
signature supplies no ordering or hash function and requires no particular
search order of a replacement. For large inputs with a separate partition
function on records, you can check smaller experiments if equivalent
records always land in the same part. Every conflicting pair then occurs
in one part. If every part decodes, concatenate their tables. Splitting one
class across parts can hide a conflict.

For a fuller example, [the circle](examples/circle.ml) adds parity to
the first observation. It uses the four specified integer representatives
in zero through 54. Adding 55 would change parity. The [two clocks](examples/clocks.ml)
show how identical observations can support recovery on one list of times
and fail on a longer one.
