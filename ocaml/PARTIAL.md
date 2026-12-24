# What can we still use after a conflict?

An instrument that gives the same reading for two different answers may
still settle other cases. A [split](observation/split.mli) tells you which
readings need more information and gives you **all** the jobs to revisit.
[Alternatives](observation/alternatives.mli) tells you which answers occur
for a reading, with one example of each.

## Try a second instrument

On the file `[0;1;2;4]`, parity alone identifies 1. A second contributor
can supply the quotient on division by two just for the even numbers.
After [installation](README.md), save these three files in a fresh directory.

`dune-project`

~~~dune
(lang dune 3.0)
~~~

`dune`

~~~dune
(executable (name sample) (libraries dovetail-recovery dovetail-recovery.observation))
~~~

`sample.ml`

~~~ocaml
open Observation

let p = { members = [0;1;2;4]; same = Int.equal }
let parity = { read = (fun n -> n mod 2); equal = Int.equal }
let number = { read = Fun.id; equal = Int.equal }
let e = experiment p parity number
let ok = function Ok x -> x | Error _ -> failwith "invalid evidence"

let respond jobs =
  let half = { read = (fun n -> n / 2); equal = Int.equal } in
  Recording.take half jobs

let () =
  let raw = ok (Split.propose (module Recovery.Reference) e) in
  let d = ok (Split.validate e raw) in
  assert (Split.classify d 1 = Split.Settled 1);
  assert (Split.classify d 0 = Split.Open);
  assert (Split.classify d 8 = Split.Unseen);
  let jobs = Split.outstanding d in
  assert (jobs = [0;2;4]);
  let pending = { p with members = jobs } in
  let half = ok (Recording.replay pending ~equal:Int.equal (respond jobs)) in
  let follow = experiment pending (pair parity half) number in
  let answers = ok (Decoder.validate follow [ (0,0),0; (0,1),2; (0,2),4 ]) in
  assert (Decoder.lookup answers (0,2) = Some 4);
  let rows = ok (Alternatives.propose (module Recovery.Extracted) e) in
  let report = ok (Alternatives.validate e rows) in
  assert (List.length (Alternatives.lookup report 0) = 3);
  assert (Alternatives.lookup report 8 = [])
~~~

Run `dune exec --root . ./sample.exe`. The argument to `classify` is a
reading. Here 8 is outside the two parity readings. Either installed
solver can propose either kind of evidence. A recipient with the raw
data can start at `validate` in each case.

## What the recipient checks

Both checks use the [recovery contract](README.md#what-a-caller-supplies).
Supply the intended file independently. The comparisons must be
equivalences on all representatives used, and equivalent histories must
give equivalent readings and targets. Keep measurements, comparisons
and shared values stable through use. Each checked object retains its
record comparison. The caller keeps the raw submission for exchange.

**To decide where to measure next**, submit a list of conflict pairs and
a decoder for the remaining readings. `Split.validate` resolves witnesses
to listed members before measuring, checks each conflict and sets aside
every history with the same reading. Several valid conflicts can name one
class. The decoder must cover exactly the remaining classes, once each,
and agree with every history there. Thus a contributor cannot put an
easy case aside without a conflict or quietly omit a difficult case.
A successful check distinguishes three cases.

| Query result | Meaning on this file |
|---|---|
| `Settled x` | The reading occurs and all its targets agree with x. |
| `Open` | Two listed histories with this reading have different targets. |
| `Unseen` | No listed history produced an equivalent reading. |

An ordinary solver can produce the submission. After a checked conflict,
`Split.propose` removes that entire reading class and asks the same solver
about the remainder. Each step removes at least one listed member. With
a conforming solver there is one call per open class and one last call
for the decoder, even on an empty remainder. Repeated searches and checks
may remeasure inputs. [Record](RECORDINGS.md) expensive readings first.

**To see which answers occur**, submit one [witnessed row](observation/witness.mli)
per distinct (reading, target) pair. `Alternatives.validate` checks each
witness, then checks exact coverage by using those pairs as the keys of
a decoder with a constant unit reply. A true row can belong to an
incomplete report. A duplicate pair fails even with a different witness.
`Alternatives.propose` uses one ordinary recovery call on these paired
keys. Lookup returns rows in submission order, with recipient histories
and the submitted reading and target representatives. An empty list
means unseen. These rows count distinct answers, regardless of frequency.

## What to send another contributor

In the [screen reader example](orders/review.ml), the recipient has a
list of seven visits, `a b c d e f a`, and the actions a user would take.
The [submission](orders/evidence.ml) settles Help and gives one conflict
each for Continue and Cancel.

| Label | Screens | Intended actions, in order |
|---|---|---|
| Continue | a, b, c | pay, pay, confirm |
| Cancel | d, e | discard, back |
| Help | f | manual |

`Split.outstanding` returns `a b c d e a` in recipient order, including
the repeat. A [separately compiled contributor](orders/context.ml)
accepts just those identifiers and supplies headings in reverse order
with upper-case identifiers. The recipient replays the headings using
case-insensitive history equality. The heading Basket alone confuses a
with d. Pairing each heading with the old label suffices on all six
requests. The recipient verifies the joint table without a solver.

A report with one example per possible answer might show only a, c, d
and e for the two open labels. Asking for just those headings leaves b
unmeasured. Giving b the same heading as c passes the four examples but
leaves a real conflict on b and c. The work list therefore comes from
the full file. It contains no target column, though the selection of jobs
can itself reveal information. Replay checks agreement and coverage by
history class. Distinct visit IDs are needed to verify separate visits.
The origin of a recording requires independent evidence.

## Changing the file

With the same readings and comparisons, a settled class stays settled
on restriction if it still occurs. An open class may settle or disappear
when witnesses leave. On enlargement a surviving conflict remains a
conflict, while a previously unique answer may gain rivals. Previously
unseen keys can occur. Revalidate raw evidence on the intended file,
updating witnesses and coverage as needed. Even a valid old conflict
does not give a complete work list on the new file.

From the package directory run `dune runtest --root . splits orders test`.
See the [four client experiments](EXPERIMENTS.md) for choosing measurements
from earlier replies, changing instruments, comparing catalogues and
selecting an acceptable action. Each uses its own finite inputs. The new
checks are OCaml clients of recovery. Their correctness arguments and
finite controls add no new Lean or Rocq theorems.
