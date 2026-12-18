# Dovetail

**First visit?** Try [Would you pay for Thursday?](onboarding/README.md) before reading further. For a group use the [one-card desk](reports/flight/README.md). The discussion below gives away the opening.

**If Alice and Bob agree, what have they learned that neither of them assumed in agreeing to stop?**

Given an integral Weierstrass equation of nonzero discriminant, Alice certifies independent rational points. Bob certifies nonzero derivatives at 1. Write $a=\operatorname{rank}E(\mathbb Q)$ and $b=\operatorname{ord}_{s=1} L(E,s)$. Rank BSD asks whether $a=b$ for **every** such curve [WILES@2].

A meeting at k proves **$b\le k\le a$**. A strict crossing proves $a>b$. To conclude equality at a meeting, supply $a\le b$ independently. That distinction is the starting point of this local reading room.

[First sitting with Sol and Luna](reports/sol-luna-01/README.md) · [Try the tie question](onboarding/tie.md) · [Second sitting](reports/sol-luna-02/README.md) · [Return note](RETURN.md) · [Claim ledger](CLAIMS.md) · [Find a source](sources/README.md) · [First reading](notes/first.md)

**Remove the fair coin.** [Who decided to stop?](notes/without.md) traces the assumptions in the old game and the objections to it. [Two changes of mind](notes/appointments.md) suffice for an answer that must eventually settle on every legal report stream. A final certificate is a separate demand. [Counting the twists](notes/counts.md) locates the remaining arithmetic dependency.

## Try two readers

With Lean 4.33.1 installed through Elan and Python 3 (reference 3.9.6), run these commands from this directory. No Mathlib, Sage, PARI, network or private scans are required for the checks.

```sh
./scripts/check.sh
python3 experiments/walk.py --budget 4 --log
python3 experiments/walk.py --budget 4 --guard
python3 experiments/walk.py --budget 4 --delay 1
```

The script gives one reader the first weak contact and another the entire budget. Dates start at zero. Here are both reports on the **same synthetic** history (0,3), (1,2), (2,2), (3,2).

Reader | Sound records only | Add `--guard`, meaning $a\le b$
---|---|---
Stops at tick 2 | $b\le2\le a$ | $a=b=2$
Continues through tick 3 | $b\le2<3\le a$ | The guard contradicts this sound history.

With one tick of delay, both see just the first conclusion within budget. Repeating (2,2) forever gives the same early record as a later crossing. With attainment the two eventual pairs of true values are (2,2) and (3,2). The jump case skips equality. At timeout a separated history and a postponed meeting are indistinguishable. These are stream examples only.

## Change one assumption

[The Lean library](Dovetail/Chase.lean) and [client](clients/Client.lean) use a separate missing bound above every natural. With sound, accumulating reports attaining each optimum,
$$
a\le b\iff\forall t\ A_t\le B_t,\qquad
b\le a\iff\exists t\ B_t\le A_t.
$$
Soundness proves the forward direction on the left and the reverse on the right. For the other two take the later attainment date. A single joint hit suffices even without monotonicity.

* Drop accumulation and repeat (1,1),(0,0) with a = 1, b = 0. Each optimum recurs but no crossing appears. Two dates and the smallest distinct naturals suffice. With a = b = 1, repeat (1,2),(0,1) to lose contact instead.
* Allow an error of one without exact attainment. Even the constant history (0,1) with a = b = 0 misses contact. Constant (0,0) with a = 1, b = 0 hides a crossing.
* `Reports.approximate` needs just one date with total slack strictly below the true gap, or zero slack at a tie. The client `bothShort` uses a = 3, b = 0 and constant (2,1). Neither optimum is attained. This condition depends on the unknown values, so it is a proof hypothesis, not a stopping algorithm.

## Move to curves

```sh
./scripts/read STEIN 10
./scripts/read --find 'primary part' POONEN
python3 experiments/curves.py
python3 experiments/reader.py
python3 experiments/small.py
python3 experiments/controls.py
```

[Witnesses and the three-curve table](notes/small.md) separate unconditional algebraic bounds, analytic intervals and exact vanishing. [Six readings](notes/readings.md) identify the stopping rules. [Arithmetic obligations](notes/arithmetic.md) explain when curves supply the streams. [The audit](notes/audit.md) compares the conjectures, follows the filters and records failed reductions.

## Three questions for a second reading

* [What did it cost to call a zero?](notes/four.md) A denominator theorem settles the saved interval on 389a1. At (4,4) on Stein's example, what would settle the second derivative?
* [What can two curves lend one another?](notes/companions.md) The same 5-Selmer data support a transferred upper bound on a selected pair. Can one tell which classes come from points by asking which lift?
* [How long can the first drop be?](notes/delay.md) A rank-zero twist can match a finite run of local questions and 2-power bounds on 389a1. What if the reader gets to name one further twist?

Each calculation has a replay and a record of the first run. See the [ledger](CLAIMS.md) for the boundary between local checks and imported results.

## Which question are we asking?

There are four different questions. A finite reduction transcript cannot always decide positive rank. Restoring the equation breaks that obstruction immediately. A uniform algorithm returning **rank** would follow from rank BSD by Stein's search, or separately from suitable descent termination. An algorithm deciding **equality on input E** could simply say yes if rank BSD holds, and would reveal neither number. Finally, **independence from ZFC** concerns proofs of the universal sentence and its negation. Truth without provability would still make the search total in the standard integers. This pass settles none of the last three in general.

For optional personal copies, use `./scripts/fetch-sources` separately with curl and Poppler, optionally Tesseract for two image scans. Unchanged files resume from cache. Changed editions are kept apart for review. The [index](sources/README.md) lists unavailable passages.
