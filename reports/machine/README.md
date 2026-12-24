# Can a nonzero answer make it back?

22 December 2026 · [Inputs fixed first](before.md) · [First output](first.txt) · [What one bit can buy](universal.md) · [Ledger](../../CLAIMS.md)

Ask whether a particular reading vanishes. Suppose it survives. Write down the comparisons it would have to satisfy, including the cost of changing references. The machine returns one of two short pieces of evidence.

* **Excluded.** Multiply the rows by these nonnegative integers and add. All the intermediate readings cancel. What remains says a positive multiple of the magnitude is at most zero.
* **Survives.** Substitute this integer vector. Its first entry is positive and every comparison holds. The supplied information still permits a nonzero reading. The vector need not come from a curve.

**Every finite table in this language admits exactly one of these two kinds of evidence.** [Rocq proof of existence](../../Dovetail/Elimination.v#L246) · [Incompatibility](../../Dovetail/Comparisons.v#L150). Many witnesses of the same kind can work. A budgeted search may also report `open`, which is a statement about the run.

There is a second question. Will the arithmetic keep supplying comparisons until every case we care about can be closed? [That question has its own theorem](universal.md). The checker accepts no field for a conjecture, a likelihood or a promised future measurement.

## Could greater precision ever suffice?

~~~sh
./scripts/certify demo --scale
./scripts/certify search @stein --scale | ./scripts/certify check @stein - --scale --rocq
~~~

On Stein's curve the second command checks **one certificate for every precision**. The direction $[0,1,0]$ can increase the scale while keeping the magnitude and joined reading fixed. Any finite upper bound of the form $d m\le h$ with $d>0$ still allows a nonzero magnitude. On 389a1, with just magnitude and scale, the period measurement rules out an increase in scale at fixed magnitude. [Run the second pass](scale.md) to see the exact threshold and the two controls where buying the proposed precision would be arithmetically impossible.

## Try the checker

Run from the repository root. Python 3.9 or later suffices for the integer machine. The optional kernel replay uses Rocq and Stdlib.

~~~sh
./scripts/certify demo
./scripts/certify show @389-period
./scripts/certify search @389-period
printf '%s\n' '{"weights":[1,10]}' | ./scripts/certify check @389-period - --rocq
./scripts/certify search @stein | ./scripts/certify check @stein -
~~~

The first comparison on 389a1 allows a small positive number. Add the second one.

| Claim assuming the central value is nonzero | Magnitude $m$ | Scale $h$ | Multiplier |
|---|---:|---:|---:|
| The old enclosure gives $10^6m\le10h$ | 1000000 | −10 | 1 |
| The period and denominator give $h\le144m$ | −144 | 1 | 10 |
| Sum | 998560 | 0 | |

Here $m/h$ represents $|L(E,1)|$. We may set $h=1$ when justifying the comparison from the arithmetic. The sum excludes $m>0$. [The client](../../clients/Machine.v#L105) proves this implication given the enclosure and the period bound. Neither the rank nor BSD occurs in it.

Try `@389-early`. The surviving vector $[1,100000]$ reaches the upper end of the enclosure. It fails the new row. Giving away the rank cap alone in `@389-cap` leaves the vector $[1,0,1]$. One further unit could still come from Bob. In `@389-pair` the additional order floor closes that possibility too. On the [period timetable](../../notes/389.md) the pair first appeared at 1 and the proof arrived at 4. The other timetable with the low-order theorem retains its own date.

## Send a table of your own

The input is an ordered list of columns starting with `magnitude` and equally long integer rows. Each row means its dot product with the real column vector is at most zero. The first variable must be **strictly positive**. All others are signed unless constrained by a row. Use a scale column to clear constant terms. To impose an equality, enter both directions. An empty list of constraints allows magnitude one.

~~~json
{
  "columns": ["magnitude", "outward", "return"],
  "rows": [[9,-5,0],[-11,5,0],[-2,10,-10],[-2,-10,10],[-11,0,10],[9,0,-10]]
}
~~~

This is `@loop`. Keep the question and the answer in separate files. A file argument beginning with `@` names an example. A dash reads one input from standard input.

~~~sh
work=$(mktemp -d)
./scripts/certify show @loop > "$work/table.json"
./scripts/certify search "$work/table.json" --order last > "$work/answer.json"
./scripts/certify check "$work/table.json" "$work/answer.json"
./scripts/certify proof "$work/table.json" "$work/answer.json" > "$work/Replay.v"
./scripts/certify search "$work/table.json" --budget 0
~~~

The last command reports `open` and exits 2. Each search has its own budget. The field `stage` names the unfinished search and `pairs` counts its expenditure. If the direction search is unfinished, the checked base vector survives in `base`. Rejected input or an invalid certificate exits 1. A failed kernel invocation exits 3. A checked result exits 0. Either answer is a single JSON object, with `weights` in row order or `vector` in column order. To inspect the complete nine records use `demo --json`.

The [checker](../../experiments/comparison_check.py) reads the caller's table and the proposed integer list. It knows nothing about the searcher's elimination order. `proof` emits a closed theorem about the actual rows, ordered UTF-8 column names, dimensions and the reported sum or slack. The [interchange test](../../Dovetail/Comparisons.v) requires a rectangular table. The general dot products in Rocq and Lean still permit implicit trailing zeroes. A change of column name changes the proposition even when its numerical part stays fixed. `check --rocq` also compiles it and runs `rocq check` in a temporary directory. Only validated integers are interpolated. A verdict concerns the given table. The [translation obligation](../../Dovetail/Comparisons.v#L175) is to prove that a nonzero reading on the **specified input** would yield a vector satisfying every row at once. On a new problem this is the author's job.

## What did we bring from Toromi?

The [finite reader](../../Dovetail/RecordReader.v) comes from [Toromi's Records](https://github.com/Protonk/toromi/blob/21497d2c5f175259ac7baea1776362e619e45592/rocq/Toromi/Records.v). Its classifier requires a witness before reporting a forced value. [Two clients](../../clients/Machine.v) replay the original tests.

* On [53771](../through/digits.md), $R(3)=5$, $R(22)=15$ modulo 25. A floor of 10 at 75 leaves the reading at 550 open. A floor of 11 forces exactly 10 there. Claiming both reach 11 leaves no compatible parameter. Here the code 11 always denotes a floor.
* Of the [500 residue records](../through/change.md) four meet the old floors at 5 and 10. All four lose both old floors after reflection. All preserve the reading of 6 and the leading digit at 25. At 15 the leading digit changes. These are statements about the table after the mathematical reduction to finite residues.

The other inheritance is the [price of changing reference](https://github.com/Protonk/toromi/blob/21497d2c5f175259ac7baea1776362e619e45592/formal/Toromi/LifetimeCertificate.lean#L8-L28). For the nonzero rival orient the signs so $m=|x|>0$. Write
$$
 |Dm-Py|\le Am,\qquad |D(y-z)|\le Bm,\qquad |Dz-Qm|\le Cm.
$$
Take $D>0$ and all other capital letters nonnegative. These are six rows. The first, third and fifth with weights $D,P,P$ yield
$$
 (D^2-PQ-DA-P(B+C))m\le0.
$$
With $(D,P,Q,A,B,C)=(10,5,10,1,2,1)$ one can divide the multipliers by five. The machine returns $[2,0,1,0,1,0]$. With `@boundary`, $m=y=1,z=0$ survives. Forgetting the middle discrepancy would certify a false zero.

The prices here are **relative to the proposed survivor**. A tiny absolute tail cannot be entered as a relative price without further proof. [RoundTrip](../../Dovetail/RoundTrip.v#L36) also treats absolute errors. One finite argument valid at every requested precision must drive the combined error divided by $1-pq$ to zero. When $p=1,q=1-e$ and the error is $e$, a reading of one passes for every $0<e\le1$.

[Arithmetic and the elimination proof](arithmetic.md) · [All releases and the two dates](universal.md) · [Tests](../../experiments/test_machine.py)
