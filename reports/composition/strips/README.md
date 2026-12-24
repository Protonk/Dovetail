# Which face goes to the printer?

A workshop cuts A and B pieces for a circular strip. A printer chooses
which face should go up. Could someone with just the two work orders
reconstruct the strip up to rotation?

**Yes through eight beads, no from ten onwards**, for strips with equally
many beads of each colour. On eight beads each order alone fails. Even
after one order loses a distinction, the two together still work.

[Question before assembly](before.md) · [First run](first-run.txt) ·
[Raw evidence](../../../ocaml/exchange/strip_evidence.ml) ·
[Independent check](../../../ocaml/exchange/receive.ml)

## What arrived

We used the same two Sol collaborators who reviewed the library and the
proofs. They knew the repository. Each received a separate brief for a
circular A/B strip, with no identification target, population sizes or
other contributor's design. The host chose the two jobs to separate
orientation from lengths. The submissions were in separate directories
in a shared workspace. This describes the assignments and sequence of
work, without a claim of access isolation.

* The [saw operator](stock.md) supplied [Stock](../../../ocaml/exchange/stock.ml).
  For each material list the lengths of the maximal runs, shortest first,
  retaining repeated lengths. A piece can cross the written seam.
  Readings are pairs of sorted integer lists with ordinary equality.
  The buyer asks only for the two totals.
* The [printer](face.md) supplied [Face](../../../ocaml/exchange/face.ml).
  Take the alphabetically first rotation on each face, A before B.
  Keep the current face if its word comes first, turn it over if the
  reverse wins, and report a tie if both give the same word. The shorter
  reading says only whether the choice matters.

Both contributions and first accounts were saved at `1d92da0` before
assembly. Neither instrument needed an edit. The earlier contributor's
[microscope](../../../ocaml/interop/experiment.ml) already measures the
same strings. We separated the [existing adapter](../../../ocaml/exchange/optics.ml)
from the client running the earlier trials, so a recipient can use the
measurement and rotation convention on their own.

## What the first run settled

For each n take all marked words with n copies of A and n copies of B.
History equality is string equality. We ask for the clockwise necklace
up to rotation. Both instruments ignore the starting mark. The [client](../../../ocaml/exchange/strips.ml)
tries the instruments individually, the four pairings of original and
shorter readings, then the microscope at every positive width through
one lap. It checks every solver's proposal. Here are the first results
in trial order. Widths are the least sufficient for the indicated target.

| n | Histories | Cutting list and face to rotation | Width for cutting list | Width for face |
|---:|---:|---|---:|---:|
| 4 | 70 | 10 rows | 3 | 4 |
| 3 | 20 | 4 rows | 2 | 4 |
| 5 | 252 | Conflict on AABABABABB and AABABABBAB | 3 | 6 |

For n = 4 the cutting list merges AAABABBB with AAABBBAB. Both piles
are [1,3]. One order says keep, the other turn. The face report instead
merges AAAABBBB with AAABBABB. Both tie. The two conflicts therefore
give no common witness against the pair. Replacing either reading by
its author's shorter version fails in every row of the table. The
[transcript](first-run.txt) keeps those failures. It also checks that
identification allowing reflection determines whether the face matters.
Reversal interchanges keep and turn, so that convention cannot recover
the direction on the first pair above.

### When does the pair fail?

For n = 1 the only rotation class is AB. For n = 2 the classes AABB
and ABAB have different cutting lists. The recipient checks these
cases and the supplied four and ten rows against all the marked words
for n = 3 and 4.

For every n ≥ 5 compare

$$
AA(BA)^{n-2}BB, \qquad AA(BA)^{n-3}BBAB.
$$

Each material contributes one double piece and n − 2 singles. In each
word the unique AA fixes the first rotation. Count the BA pairs following
AA before the double B. The two counts are n − 2 and n − 3, so rotation
cannot identify the words. On the reverse faces the counts are 0 and 1.
The larger count puts A where the other face first puts the second B.
Both words therefore say keep. At n = 5 these are exactly the witnesses
from the first run. Adding all ten-bead strips to the eight-bead file
destroys recovery. The same witnesses remain valid on that union.

### What can each author leave out?

Allow each author to transform only their own reading, respecting its
comparison. On eight beads six rotation classes tie. They need six
different cutting codes. The three words AABABABB, AABABBAB and AABBABAB
all give [1,1,2] in each pile and require three different face codes.
Both bounds can be met simultaneously. Of the seven cutting lists, merge
the pair of [1,3] piles with the pair of [4] piles. The first occurs
only with keep or turn, the second only with a tie. The recipient checks
both the lost distinction and the successful ten-row table.

On six beads either author can reduce from three codes to two if the
other keeps all three. The cutting list for the two opposite directions
can share a code with either tied class. Alternatively merge tie with
keep while retaining all cutting lists. Two codes each cannot work.
The two ties must use different cutting codes. The two opposite
directions have the same cutting list and need different face codes.
Thus one of their two resulting pairs would duplicate a tie. The
[recipient](../../../ocaml/exchange/receive.ml) checks both successful
reductions and a conflict when applied together.

## What the microscope can supply

The clockwise photographs determine **the whole cutting list exactly
when n < 2k**, for positive width k and positive n. In particular the
[earlier aperture threshold](../README.md#how-wide-must-the-photographs-be)
also buys all the shorter pieces. A width beyond one lap is clipped
to a lap.

Fix a colour. Let $c_j$ count photographs whose first $j$ beads all have
that colour, for $1 \le j \le k$. Each run of length $r$ contributes
$\max(0,r-j+1)$. Thus $c_j-c_{j+1}$ counts runs of length at least $j$
for $j<k$. When $n<2k$ at most one run reaches $k$. If $c_k$ is positive
that run has length $c_k+k-1$. Starting with that run if present, descend
from $j=k-1$ to 1. At each step subtract the number of pieces already
listed from $c_j-c_{j+1}$ to obtain the number of pieces of length
exactly $j$. Repeat for the other colour.

Conversely the cutting list gives the longest run and hence the aperture.
For n ≥ 2k the two histories from the aperture proof have identical
photographs and different apertures. They already refute recovery of
the cutting list. The [control](../../../ocaml/exchange/aperture.ml)
reconstructs both piles using photographs alone on all 1,274 marked
words for n = 1 through 6 at every sufficient width through one lap.
It checks a conflict at every smaller positive width. The proofs for
unbounded n here are on paper.

## Receiving the tables

The recipient can start with the [raw rows](../../../ocaml/exchange/strip_evidence.ml).
For eight beads they check the forward and reverse tables and both
individual conflicts. Swapping keep and turn in the proposal leaves the
key set intact and fails validation. Each submitted word also specifies
a width-four deck. Use the decks to validate two separate tables, one
for each job. Reverse the row order and each deck in the second table.

1. `Decoder.pair` matches the equivalent keys and keeps both replies.
2. `Decoder.compose` uses the submitted ten rows to identify the necklace.
3. `Decoder.restrict` keeps just the six keys observed on strips with a
   face tie. A removed key now gives `None`.

Each step checks its output on the destination experiment. No recovery
solver runs in this client. The installation check builds it in a fresh
directory with the two instruments compiled separately, without the
search program or the alternative solver. The checks rely on the
measurements, their comparisons and completeness of the population.
`Experiment.strings` enumerates by a disjoint choice of first letter
until only one colour remains. Neither proof kernel verifies these
particular OCaml callbacks.

Run from the repository root.

~~~sh
./scripts/check-recovery
cd ocaml
dune exec --root . exchange/receive.exe
dune exec --root . exchange/strips.exe
dune exec --root . exchange/aperture.exe
~~~
