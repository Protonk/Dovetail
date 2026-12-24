# Can you give it back?

[Try the reader's card](card.md) · [First approaches and frozen choices](before.md) · [First joint run](first.txt) · [Four entrances](../../paper/README.md#can-you-give-it-back)

The reader observes reports and may keep a diary. Each new clerk is
limited to the current drawer. Include any permitted memories, previous
replies, outside readings and public receipts in that drawer. A clerk who
uses a fresh ticket gets no information about the original from the
ticket. A lucky reply does not change what was in the drawer.

## What an observation buys

For histories $a,b$ let $T$ be the old answer and $R_d$ the entire
available record on day $d$. Recovery on every history means

$$
R_d(a)=R_d(b)\quad\Longrightarrow\quad T(a)=T(b).
$$

For an individual answer hold $a$ fixed. For a finite enumerated file
with decidable equality of records, take the first row with that record
and return its answer. The search can return nothing off the file.
[Replay.v](../../Dovetail/Replay.v) proves both directions for the
global test. The enumeration must cover the histories. It can repeat
rows. In the absence of agreement, `replay_decode` can return a different guess on reversing that list. With decidable equality of targets, `replay_verdict` distinguishes a missing record, a forced answer and ambiguity. The proof `replay_certified` relates its verdict to recovery under complete enumeration. The [finite searches](../../experiments/again.py) retain the same evidence for every candidate even when it arrives once.

Counting correct *different* targets requires the distinctness
condition in `replay_bound`.

If equal records stay equal, supply a successful test on day $d$ and
two histories with one record and different targets on $d+1$. This
is a finite witness once the evolution rule is proved. The same pair
rules out every later day. A surviving backup can destroy that conclusion.
A clerk choosing to ignore a backup can give exactly the same replies
as one without it. Even the full law of the joint diary need not identify
which operations were available. If faithful return is promised, one
mismatch refutes that promise. Observed agreement alone cannot certify it.

If the $N$ original rows are equiprobable, their targets distinct and
the partition known, a fresh uniform draw from the current cell sends
each row with probability $1/N$. Each of the $r$ cells contributes
$1/N$ to the match probability. This attains the bound $r/N$ obtained
by fixing the independent coins. With a hidden partition that last
construction may be unavailable.

## Three checks before folding

1. **The step.** Compute the first coordinates from the two actual walks
   in [which_ten.py](../../experiments/which_ten.py). Infinity is separate.
   Check all 1,024 common marks. Only 0111110000 and its complement work.
   After losing the mark the left column has two guaranteed rows and
   six matches per ten in expectation. The right has zero and five.
   [The path](../../Dovetail/Connections.md#again_path) proves uniqueness
   given its nine edges. No distribution of rational points is used.
2. **The gap.** Check both totals at both ends in
   [other_end.py](../../experiments/other_end.py). On the four equal
   weight files the old and replacement readings have identical tallies.
   Their pairing gives two matches. If the same outside reading is reused,
   further replies need not be independent. With all errors in the closed
   interval allowed, [ReturnGap.v](../../Dovetail/ReturnGap.v) proves
   contact precisely at a radius of half the separation or more. This
   calculation uses no probabilities.
3. **The drawer.** Start with [the seven slips](../../clients/SevenSlips.v).
   Enumerate the 128 selections on the 98 integer rows. The record used
   in the computation is the list of verdicts for every still possible
   continuation. Equality of those lists gives the three colours, a
   single colour after an excluding arrival and the final verdict at 44.
   The black diary is common to all 32 suffixes. The first excluding
   receipt is 42 in the audited instance. The day 45, 46 and 47 attestations
   leave three, two and one possible last dates. With no restoration
   the last is 41. The envelopes are for the reader alone.

### Who knows which partition to use?

Withhold 40 through 43 and choose the old colour uniformly. For the
two endings at 44 use a common table of probabilities conditional on AB
or A unless the receipt is visible. The following counts run over the
three colours, two endings and six equally weighted tickets per case.

| Receipt seen | Output law checked | Best matches out of 36 |
|---|---|---:|
| No | Each ending | 12 |
| No | Fair independent mixture of the endings | 20 |
| Yes | Each ending | 24 |

The middle rule sends $(4,2,0)$ tickets on AB and $(0,2,4)$ on A in
white, grey, black order. Its two totals $(8,6,4)$ and $(4,6,8)$ fail
both separate checks. The enumeration covers all 784 six-ticket tables.
The [separate](../../Dovetail/Connections.md#again_blind) and
[pooled](../../Dovetail/Connections.md#again_pooled) linear bounds
apply to arbitrary probabilities. The informed rule uses the known
partition and the two-cell bound.

## The pin and the dates

In the order of the steps write $j=k$ through five, $j=k-10$ afterwards.
Set $q=88-12j$. At stations 88 and 82 the unsigned counts give exactly
the two partitions from the first coordinates. The squared paper distance
is $q^2L/256^2$ on the fixed fold of §17, $729\le L\le904$. The string
on the paper supplies the unique mark. A lifted string reaches all ten.

On the card station 82 with count six leaves 76 and 88. Day five at
$13/4$ allows both. Day four at $42/25$ fixes 76 for the reader. The
clerks have different information. On day six of the fresh engagement,
the midpoint $177/49$ with the same station and count is allowed only
under the original contract. It lies $39/49$ from each centre, between
the two radii $13/49$ and $6/7$. The maker could instead send exact
readings forever under either contract. On that diary the attestation
at seven first certifies day four. Passing the fourth reading back
restores the ability on a later visit.

[ReturnVisit.v](../../clients/ReturnVisit.v) proves that the relation
of sharing a possible report is equality of a record, first the name
then the unsigned count. This need not hold for arbitrary intervals.
It applies the general last-day theorem to that record. The proof works
on all integer names with the stated side rule. The rival $1,t-1$
is inside the actual ten at both stations. The same file proves the
exact diary is permitted under both allowances and the smaller one
restores recovery. [AgainJoin.lean](../../clients/Client/AgainJoin.lean)
checks the cleared inequalities independently. The lantern geometry,
the source of the arithmetic rows and the choice of permitted observations
remain inputs. Neither kernel checks prose or the other translation.

## Replay

From the checkout root run

~~~sh
python3 -B experiments/again.py
python3 -B -m unittest discover -s experiments -p 'test_again.py'
./scripts/connections
python3 -B experiments/printed.py
./scripts/check.sh
~~~

The arithmetic is exact. Drawing coordinates alone use floating point.
[Regenerate the four figures](../../experiments/again_figures.py) with
`python3 -B experiments/again_figures.py`. Printed formulas are read from
the manuscripts and checked against separate Lean clients. The note
checker requires a matching Rocq statement, guide and set of page links.
The links are invitations to read another argument. No change of paper
is needed for a proof.
