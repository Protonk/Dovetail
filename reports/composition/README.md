# What can another instrument recover?

[Public interface](../../ocaml/observation/observation.mli) · [Build a client](../../ocaml/OBSERVATIONS.md) · [First run with tables and conflicts](first-run.txt) · [Ledger](../../CLAIMS.md)

In a [second exchange](strips/README.md), the microscope reads two
work orders. A third contributor can validate the supplied rows and
identify a strip without running the search. The two orders together
settle the question on eight beads and fail on ten.

## Exchange of instruments

A calibration strip has two kinds of patch. A reader sees consecutive
slots and cannot choose the starting point. The [aperture instrument](../../ocaml/exchange/rings.ml)
asks how many slots it must see to guarantee both kinds are visible. On a
mixed strip the answer is one more than the longest circular run. On an
empty or uniform strip the instrument reports impossibility.

The earlier [microscope](../../ocaml/interop/experiment.ml) photographs
every starting position clockwise at one fixed width. It retains the
unordered collection with multiplicities. The contributor who made it
originally wanted to identify a necklace. Can its output also determine
the calibration measurement?

The first population consists of all 20 marked words with three A and
three B patches. The source is the pile of photographs. Each column
below asks which way recovery works between that source and a target.
Rotation identifies words up to cyclic shift. Reflection also permits
reversal. A right arrow goes from the photographs to the target.

| Width | Photograph classes | Rotation | Reflection | Aperture |
|---|---:|:---:|:---:|:---:|
| 1 | 1 | ← | ← | ← |
| 2 or 3 | 3 | ← | ↔ | ↔ |
| 4, 5 or 6 | 4 | ↔ | → | → |

The four rotation classes have representatives AAABBB, AABABB, AABBAB
and ABABAB. Their sizes are 6, 6, 6 and 2. Their apertures are 4, 3,
3 and 2. Only the middle two merge under reflection. Both have the six
triples AAB, ABA, BAB, ABB, BBA and BAA. Only the first of those two
has the clockwise photograph AABA. Thus four rows at width four answer
three reflection classes. Even pairing width three with aperture fails
to recover rotation, witnessed by the two middle words.

Enlarge the population by all 70 marked words with four beads of each
colour. Now **neither direction** survives between width two and
aperture. AAABABBB and AABBAABB both give two copies of each possible
two-letter photograph, with apertures 4 and 3. In the reverse direction
AAABBB and AAABABBB have aperture 4 but different numbers of photographs.
The width-three table on the enlarged population has ten entries and
still determines aperture. The [independent check](../../ocaml/exchange/verify.ml)
also validates the original width-two table after restriction back to
the first 20 histories.

## How wide must the photographs be?

Fix positive integers n and k. Consider all circular binary words with
n occurrences of each letter. Take one photograph of k consecutive
letters at every start, clockwise, keeping multiplicity and forgetting
the order. A width longer than a lap is clipped to one lap, as in the
client. **The photographs determine the aperture if and only if n < 2k.**

Suppose n < 2k. A full-lap picture settles the question directly.
Otherwise at most one A run has length at least k. If the number of
all-A photographs is positive, say c, that run has length k + c − 1.
The same argument works for B. When at least one such run exists,
the largest of these lengths is the longest run. When neither exists,
take the longest constant prefix of any photograph. A photograph starts
at the first bead of each run, so this maximum gives the longest run
exactly. In each case add one.

Conversely let n ≥ 2k, u = ⌊n/2⌋ and v = n − u. Compare the two histories

$$
 A^v B^v A^u B^u, \qquad A^{v+1} B^v A^{u-1} B^u.
$$

Their longest runs have lengths v and v + 1. For k = 1 the photographs
count letters only, including when u − 1 = 0. For k ≥ 2 every run has
length at least k − 1. A photograph crossing two boundaries would need
at least k + 1 slots. At each boundary, each split into two positive
parts totalling k therefore occurs once. Both words have two boundaries
in each direction. For each colour the two runs contribute altogether
n − 2(k − 1) constant photographs, since a run of length k − 1 contributes
zero. All multiplicities agree.

The [executable control](../../ocaml/exchange/aperture.ml) computes from
the pictures alone at the least sufficient width for n from 1 to 6.
It checks the displayed conflict at every smaller positive width.
The same threshold gives [the entire cutting list](strips/README.md#what-the-microscope-can-supply).
The argument for all n is elementary and has not been formalized.

## Joint sufficiency

The [design](design.md) fixed 18 sites (x,y,z), with x and y from 0
through 2 and z from 0 through 1. The target is (x,y). The west wall
author wanted to receive parcels at a chute (y,z). The south wall author
wanted to light a tile (x,z). Each separately supplied a simpler reading
for positioning equipment. The two observations use different OCaml types.

| Source | Evidence about the ground location |
|---|---|
| West chute or just bay y | (0,0,0) and (1,0,0) coincide |
| South tile or just column x | (0,0,0) and (0,1,0) coincide |
| Chute and tile | 18 rows, each (y,z),(x,z) gives (x,y) |
| Bay and tile, or chute and column | 18 rows in each table, keeping one copy of z |
| Bay and column | 9 rows, each (y,x) gives (x,y) |
| Chute and distance of column from centre | (0,0,0) and (2,0,0) coincide |

The final row is a host control. We applied the further lawful map
x ↦ |x − 1| to the column. All four pairings of the contributors'
versions succeeded. Height can be removed independently from both
readings. At a fixed height and a fixed column, the three bays must
remain distinct to recover the three possible ground locations.
Exchanging bays and columns gives the other lower bound. Thus the two
three-valued readings achieve the minimum for instruments constrained
to their respective wall projections. This argument uses the full grid.

## What the contributions needed

We committed the public contract and [design](design.md) at `7ecbe15`
before inviting three independent Sol contributors. Each worked in a
separate directory with just the two public signatures, their compiled
interfaces and a brief. The ring author chose a statistic on circular
A/B words without seeing the microscope. The other authors received the
site coordinates and their respective projection directions. Both were
asked for a local purpose and a lawful coarsening. Neither was given the
ground target or the other submission. The choice of walls deliberately
supplied complementary directions.

| Author | Original source | First account |
|---|---|---|
| Calibration strip | [rings.ml](../../ocaml/exchange/rings.ml) | [Predictions](rings.txt) |
| Receiving rack | [west.ml](../../ocaml/exchange/west.ml) | [Predictions](west.txt) |
| Marker carriage | [south.ml](../../ocaml/exchange/south.ml) | [Predictions](south.txt) |

All three first sources compiled unchanged and were committed at
`180fedb`. The earlier microscope needed a [small adapter](../../ocaml/exchange/optics.ml).
It takes the observation fields from the old experiment and the
identification fields separately. The old constructor still asks for
a convention when we only want a photograph. Its unused fields are
discarded. No original source changed.

The host's [first build](first-build.txt) failed. The line
`let test = trial solver verbose six width in` partially applied a function.
OCaml's value restriction fixed its target type at the first use, a necklace.
It could no longer accept the aperture's integer option. Writing
`let test name target show = trial solver verbose six width name target show in`
allowed each call to specialize independently. The [first output](first-run.txt)
is from `7f56475`. The current client sequences the wall trials explicitly
so their printing order does not depend on list evaluation order.
The three solvers are the reference, the extracted construction and the
original independent replacement. Each proposal is checked before comparing
verdicts and row counts. Witness order can differ.

## Correspondence and replay

For each instrument A let its relation on listed histories be agreement of
A readings. Refinement A to B means inclusion of these relations.
Consequently mutual refinement means the same blocks, and pairing gives
intersection. The implication arguments work even before requiring
equivalence. Interpreting the blocks as a partition requires equivalence.
Interpreting them on history classes additionally requires congruence of
the measurements. A map on readings gives a coarsening when it respects
the input and output comparisons.

For valid tables on the same list the constructions below preserve
representatives. A lookup needs a decidable comparison on the queried
keys. Both kernels use literal membership on histories. The OCaml client
resolves requests and conflict witnesses to listed members first.

| Operation | [Lean](../../Dovetail/Composition.lean) | [Rocq](../../Dovetail/Composition.v) |
|---|---|---|
| Existence of a table iff refinement, given both equivalences | `table_iff` | `usable_iff`, `refinement_decoder` |
| Chain A to B and B to C, retaining A keys in order, given A and B equivalences | `relabel_valid`, `compose` | `join_usable` for tables and `chain_answers` for partial functions |
| Read B and C from the same A | `pair_tables` uses A equivalence and keeps the first key order | `paired_answers` queries both partial decoders at the same representative |
| Keep only keys observed on a sublist, given A equivalence | `prune_valid` | `prune_usable` |
| Keep a conflict under source coarsening and target refinement | `transport_conflict` | `transport_conflict` |

There are two useful table guarantees. A generated Rocq table has
each row literally measured at one history. The public contract permits
equivalent representatives. On histories 0 and 2, read each integer
unchanged and compare by parity at all three stages. The tables
[0 ↦ 0] and [2 ↦ 2] each use a measured row. Their join [0 ↦ 2]
is correct, though no history produced that row. See
`join_loses_literal_origin`. The weaker predicate `usable` matches
the mathematical clauses of the public contract. `generated_usable`
passes from the stronger guarantee to this one. `usable_answers`
shows why lookup may use any equivalent representative.

The [OCaml implementation](../../ocaml/observation/observation.ml)
rechecks the proposed table against the destination experiment after
each operation. Matching types alone cannot establish compatibility
of the middle comparisons or populations. The existing extracted solver
is unchanged. Neither kernel verifies the OCaml adapter, checker, runtime,
callbacks or adequacy of a population.

Run these commands from the repository root.

~~~sh
./scripts/check-recovery
lake build +Dovetail.Composition
./scripts/check.sh
cd ocaml
dune exec --root . exchange/visit.exe
dune exec --root . exchange/verify.exe
dune exec --root . exchange/aperture.exe
~~~

The first command checks the recovery and composition contexts, compares
fresh extraction with the shipped files, runs the standalone tests and
builds external clients against a temporary installation. The full suite
also audits declarations and replays both kernels. The [composition
controls](../../ocaml/test/composition.ml) exercise the five partitions
of three histories with four interchangeable solvers, plus invalid laws,
changed conventions and changes of population.
