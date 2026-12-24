# Four client experiments

From the repository root, run all four clients or inspect one at a time.

```sh
cd ocaml
dune runtest --root . schedules archives actions
dune exec --root . ./schedules/schedules.exe
dune exec --root . ./archives/migration.exe
dune exec --root . ./archives/common.exe
dune exec --root . ./actions/actions.exe
```

The experiments use the [public interfaces](PARTIAL.md). They assume stable
readings and equivalence comparisons on all relevant representatives. Each
result concerns the recipient's listed inputs.

## Can the printer skip a measurement?

The [scheduler](schedules/schedules.ml) must identify a strip up to rotation.
It can ask for the sorted run lengths of each colour
([Stock](exchange/stock.ml)), the printer's choice of face, including a tie
([Face](exchange/face.ml)), or the unordered pile of all clockwise
four-bead photographs with multiplicities
([photo4](interop/experiment.ml)). Each file contains every marked word
with equally many A and B beads. Rotated copies count separately as jobs.

The first attempt asks Stock, then Face on unresolved jobs, then photo4
if necessary. On eight beads Stock leaves 40 of 70 jobs for Face. On ten
beads 40 jobs still need a photograph deck after Face. Starting with the
camera changes which second readings are useful. The adaptive plan starts
with Stock and asks the camera next whenever even one Face answer for
that cutting list would leave the job unresolved. It asks Face on the
remaining ambiguous decks within those lists.

Live calls per pass | Jobs | Stock | Face | photo4
---|---:|---:|---:|---:
Eight beads, Stock first | 70 | 70 | 40 | 0
Ten beads, Stock first | 252 | 252 | 240 | 40
Ten beads, photo4 first | 252 | 0 | 80 | 252
Ten beads, adaptive | 252 | 252 | 220 | 40

In the first ten-bead pass, Stock alone settles 12 jobs and Face
settles another 200. The [earlier strip trials](exchange/strips.ml)
show that photo4 already determines Stock on this file. Measuring
Stock first can still spare the camera 212 calls. Choosing between
these schedules depends on what it costs to make each measurement.

Each count is a call to one instrument on one job. One camera call returns
a whole deck. Training reads **all three instruments and the rotation label
on every job** before planning. Checked splits identify which readings
already settle the label. Both Reference and Extracted reproduce the counts
in separate live passes over the same files. The counts exclude training
and checking. The trial establishes neither optimality nor performance
on additional jobs.

Why check each request? Two constant readers can appear to identify a
hidden Boolean if the operator secretly asks the second reader only on
true. The final traces decode, but identical first replies lead to
incompatible requests. The checker verifies a table for each prefix length,
including the initial decision and the last stop. Keys contain the reader
names and their earlier replies in order. A separate table identifies
the rotation from the complete trace. The recipient derives the stage
count from the labelled traces and validates every table without running
a recovery solver.
It rejects a missing stage, a changed stop and an empty answer table.
An unseen prefix has no instruction. The live chooser sees only the trace.
The tables alone cannot establish how the traces were obtained. The
live pass compares every trace with fresh readings from the named
instruments and checks the identification on every job.

On twelve beads, `AAAABABBABBB` and `AAAABABBBABB` agree even on all three
readings together. Both solvers return a checked conflict on this pair.

## Can the new settings replace the old ones?

The [migration client](archives/migration.ml) imports Auto and On as Enabled,
and Off as Disabled. It always exports Enabled as On and Disabled as Off.
Exact spelling fails on Auto. The pair Auto and On also defeats the same
exporter under a default of off, since the two settings behave differently.
With a default of on the table validates. A separate display table uses
Auto and Off as its keys. The checked composition accepts On as equivalent
to Auto and recovers the active banner for Enabled and idle for Disabled.

## What can either catalogue tell a visitor?

The [library client](archives/common.ml) takes accession numbers as
unique identifiers on the supplied file. It receives accessions 1 through 5
with boxes A, A, B, B, C and batches red, blue, blue, green, gold.
The proposed report gives west for 1 through 4 and east for 5. A recipient
checks one table per catalogue. It also checks the path 1–2–3–4, whose
links share box A, batch blue and box B respectively. Every report
recoverable independently from both catalogues must give the same answer along
that path. The two tables show that item 5 can still be distinguished.

Calling everything “all” passes both table checks but leaves 5 disconnected.
The checker rejects an invented link from 4 to 5. Calling only item 1
“north” fails the box check, with 1 and 2 as the checked conflict.

## Can the service choose one action per reading?

The [action client](actions/actions.ml) first tries pairs of red jobs.
A accepts 1 or 2, B accepts 2 or 3, C accepts 1 or 3. AB can use 2,
BC can use 3 and AC can use 1. On the full file A, B, C, D, A, each red
choice faces an objection. B rules out 1, C rules out 2 and A rules
out 3. Green job D accepts 1. Offering two different choices for red
would let the service act on information absent from the reading.

The service supplies a complete finite menu with one entry per action
class and complete acceptance lists. Equivalent jobs must have equivalent
readings and acceptable sets. The checker resolves aliases such as “b”
to listed members before measuring. It rejects missing, duplicate,
misassigned and out-of-class objections. It catches a listed fourth
choice omitted from the menu. Once everyone accepts 4 and the menu
includes it, the old objections fail. The checker accepts 4 for red and
1 for green.
Only the service can justify completeness of the submitted acceptance lists.
