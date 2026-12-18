# Dovetail

**If Alice and Bob eventually write down the right numbers, what would entitle them to date their final revision?**

Alice keeps the largest number of independent rational points she has certified on an elliptic curve. Bob keeps the smallest index of a Taylor coefficient he has certified nonzero at the centre of its L-function. On Tuesday both write four. On Wednesday neither changes an entry.

[Take the file before reading the answer](onboarding/README.md) · [Deal one card at a time](reports/flight/README.md)

## What the date would mean

By *last revision* we mean the first date from which **both numbers** remain fixed. The evidence file stays open. A proof received on Friday can establish that Tuesday was the last change. Even a completely unchanging yes/no answer can conceal changes in the numbers.

For each elliptic curve $E$ over $\mathbb Q$ set $a=\operatorname{rank}E(\mathbb Q)$ and $b=\operatorname{ord}_{s=1} L(E,s)$. The [Clay statement, Wiles p. 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) asks whether $a=b$ **for every such curve**. Under the [arithmetic hypotheses supplying the two searches](notes/arithmetic.md), this has an exact translation.

> For every input equation there is a date at which Alice and Bob agree and from which neither number ever changes.

An agreement at $k$ gives $b\le k\le a$. To close that file one must also establish $a\le k$ and $k\le b$. The universal problem includes the obligation to reach an agreement. Nothing in this repository proves the universal assertion.

## Open two files

| File | What protects Alice's entry? | What protects Bob's? |
|---|---|---|
| [389a1 at two](notes/small.md#can-either-side-finish) | A descent cap matches two independent points. | [A denominator bound](notes/four.md#a-successful-purchase) settles the constant term. The sign and a nonzero second derivative finish the check. |
| [Stein's example at four](notes/four.md#try-to-spend-it-again) | Four independent points give the lower bound. A rank cap is still missing from this file. | The second derivative remains unresolved. The same constant-term argument does not settle it. |

[The proof and its limits](notes/finality.md) · [Claim ledger](CLAIMS.md) · [Where to resume](RETURN.md)

## Replay

From this folder with Python 3.9+ and Lean 4.33.1 installed, run

~~~sh
python3 -B experiments/walk.py --thursday
./scripts/check.sh
~~~

The first command uses stipulated evidence on five synthetic continuations. The second checks the [Lean theorems](Dovetail/Finality.lean), [examples](clients/Client.lean), controls, original numerical runs and archived readings offline. It needs no Git history, private sources or outside checkout. The computations on curves also rely on external mathematics recorded in the ledger.

[Source catalogue](sources/README.md) · [Earlier questions and the records they left](HISTORY.md)
