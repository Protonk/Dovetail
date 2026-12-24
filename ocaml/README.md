# Recover a target from a finite record

Give the library the possible histories, what can still be seen, and what
you want to know. It returns a finite decoder or two histories that the
observation leaves indistinguishable despite their different answers.

This directory builds on its own. The only requirements are OCaml with
its standard library and Dune. The tested versions are OCaml 5.5.2 and
Dune 3.25.0. From this directory run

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
dune install --prefix "$prefix"
export OCAMLPATH="$prefix/lib${OCAMLPATH:+:$OCAMLPATH}"
~~~

The library name in a Dune stanza is `dovetail-recovery`. Its public
OCaml module is [Recovery](lib/recovery.mli). The generated sources are
included. Neither a proof assistant nor a connection to a server is needed.

## A client

Save the following as `sample.ml` in a fresh directory.

~~~ocaml
open Recovery

let e = {
  histories = ["ash"; "oak"; "elm"];
  observe = String.length;
  target = Fun.id;
  equal_history = String.equal;
  equal_record = Int.equal;
  equal_target = String.equal;
}

let run (module S : RECOVERY) =
  let answer = S.recover e in
  match check e answer, answer with
  | Error _, _ -> failwith "Invalid evidence"
  | Ok (), Conflict (x, y) ->
      Printf.printf "%s and %s both have length %d.\n" x y (e.observe x)
  | Ok (), Decoder table ->
      List.iter (fun (length, word) -> Printf.printf "%d gives %s.\n" length word) table

let () = run (module Reference)
~~~

In that directory run

~~~sh
printf '%s\n' '(lang dune 3.0)' > dune-project
printf '%s\n' '(executable (name sample) (libraries dovetail-recovery))' > dune
dune exec ./sample.exe
~~~

The three names all have length three. Any two distinct names certify
failure. Change `observe` to `(fun s -> s.[0])` and `equal_record` to
`Char.equal`. Now each letter determines its word. For a checked decoder
`table`, use `lookup e table 'a'` to obtain `Some "ash"`. An unobserved
letter gives `None`.

## Replacing the solver

The client takes a module satisfying `RECOVERY`. Pass `(module Extracted)`
to use the Rocq construction. A new implementation in `other.ml` need
only open `Recovery` and define the polymorphic function `recover`. Pass
`(module Other)` at the call site. The [two independent contributions](interop/)
meet in a [client](interop/meeting.ml). The third solver is a
test participant and stays outside the installed library.

Check an answer against the original experiment. If it is valid, its
constructor settles the question. Order of entries, representatives,
order of witnesses and the choice among conflicts may all differ.
An invalid answer says something about the proposal. It leaves the
mathematical question open.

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
* Choose labels and representations appropriate to the mathematics.
  Both supplied solvers scan a list with one representative per observed
  class. For n histories and u classes this takes at most n times u
  record comparisons and stores up to u representatives. The extracted
  conversion to a table also uses stack space proportional to u.
  There is no guarantee against resource exhaustion or callback exceptions.

For a fuller example, [the circle](examples/circle.ml) adds parity to
the first observation. It uses the four specified integer representatives
in zero through 54. Adding 55 would change parity. The [two clocks](examples/clocks.ml)
show how identical observations can support recovery on one list of times
and fail on a longer one.
