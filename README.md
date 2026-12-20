# Dovetail

**If Alice and Bob eventually write down the right numbers, what would entitle them to date their final revision?**

Alice keeps the largest number of independent rational points she has certified on an elliptic curve. Bob keeps the smallest index of a Taylor coefficient he has certified nonzero at the centre of its completed L-function. On Tuesday both write four. On Wednesday neither changes an entry.

[Take the file before reading the answer](onboarding/README.md) · [Deal one card at a time](reports/flight/README.md)

[Which Ten?](paper/which-ten.md) · [Paper as PDF](paper/which-ten.pdf) · [Verification and sources](paper/README.md)

At 5 and 11 ask for infinity, at 13 for $(5,10)$. Changing just the point at 17 exchanges all ten allowed answers at 13. The paper proves the exclusion without knowing the rank and locates the missing sign when a quadratic twist admits the forbidden record.

[Fable asked us to finish the descent](reports/fable-02/README.md). It shows that the first two points account for the unit classes and the next two directions account for the ideal classes killed by two. [Adding 19](paper/which-ten.md#which-fourteen) gives fourteen completions for every permitted record while the number of classes stays sixteen.

[Thirty-one witnesses](paper/which-ten.md#thirty-one-witnesses) account for forty prime ideals. Forbid the factor 5 in the norms and [twenty-three become unreachable](paper/which-ten.md#which-primes-can-the-search-miss). A [square test](paper/which-ten.md#a-square-test-before-the-search) now decides this for every degree-one prime over $p>5$. It also explains why [one of the four directions needs fourth roots of unity](reports/fable-03/README.md#why-a-sign-misses-v) when read through the class group.

Coming from [Wiles's problem statement](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf), start with [the four points](paper/which-ten.md#how-many-directions-are-there). At 17 we see two independent classes modulo doubles. Together with a torsion check at 3 they already force the constant and linear Taylor coefficients to vanish. At 5 a third direction appears. What would make it force the quadratic coefficient to vanish?

On the twist by 118081, [two rational points](paper/which-ten.md#11-can-we-keep-47-fixed) supply every pair of reductions at any prescribed powers of 47 and 113. Can we keep 47 and reverse 113 while passing between two particular covers? [The answer at 19](paper/which-ten.md#what-does-19-decide) rules this out. We prove rank two on this twist. The question about the quadratic coefficient remains open.

On this same twist ask for $O$ at 5 and 19 and $(4,0)$ at 13. [The request survives through 16](paper/which-ten.md#13-back-to-13). At 32 it disappears with fourteen others. **What does this entitle us to do?** We can give a rational point to anyone whose three replies pass. [Fifteen multiples of one point suffice](paper/which-ten.md#what-may-we-do-with-the-fifteen-replies). Each reply still admits every rational class modulo doubles.

On the twist by 249, cover either of [two rational points](paper/which-ten.md#if-only-two-triples-survive). The other point and $O$ give every visible triple from the test through 4 onwards. Uncover the point. What can we now certify without changing a single triple?

[Use the operations in Lean](paper/README.md#using-an-operation) · [Twenty readings and the questions they changed](reports/sol-15/README.md)

## What the date would mean

By *last revision* we mean the first date from which **both numbers** remain fixed. The evidence file stays open. A proof received on Friday can establish that Tuesday was the last change. A final pair can be unequal. A verdict of inequality can even arrive while both numbers are still open.

For each elliptic curve $E$ over $\mathbb Q$ set $a=\operatorname{rank}E(\mathbb Q)$ and $b=\operatorname{ord}_{s=1} L(E,s)$. The [Clay statement, Wiles p. 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) asks whether $a=b$ **for every such curve**. Under the [arithmetic hypotheses supplying the two searches](notes/arithmetic.md), this has an exact translation.

> For every input equation there is a date at which Alice and Bob agree and from which neither number ever changes.

An agreement at $k$ gives $b\le k\le a$. To close that file one must also establish $a\le k$ and $k\le b$. The universal problem includes the obligation to reach an agreement. Both universal inequalities remain open here.

One way to see what is missing is to subtract Bob's number from Alice's. Each improvement on either side increases the difference. For fixed effective searches, [computing the true signed difference is equivalent to dating the pair](notes/finality.md#how-much-change-is-left).

## Open two files

| File | What protects Alice's entry? | What protects Bob's? |
|---|---|---|
| [389a1 at two](notes/389.md) | A descent cap matches two independent points. | [A denominator bound](notes/four.md#a-successful-purchase) settles the constant term. The sign and a nonzero second derivative finish the check. |
| [Stein's example at four](notes/four.md#try-to-spend-it-again) | Four points and [a 2-descent](paper/which-ten.md#how-many-directions-can-the-cubic-allow) certify rank four. [Bounds at 5 and 7](notes/charles.md) give independent checks. | The complex second derivative remains unresolved. The rank cap leaves both orders 2 and 4 in play. |

[Fable's pencil exercise](reports/fable-01/board.md) asks how much of a calculation survives if we pass on only the rank cap.

[The proof and its limits](notes/finality.md) · [Claim ledger](CLAIMS.md) · [Where to resume](RETURN.md)

## Replay

From this folder with Python 3.9+ and Lean 4.33.1 installed, run

~~~sh
python3 -B experiments/walk.py --thursday
python3 -B experiments/dated389.py
./scripts/check.sh
~~~

The first command tries six synthetic continuations. The second releases known evidence on 389a1 in a specified order. The final command checks the [Lean theorems](Dovetail/Finality.lean), [examples](clients/Client.lean), controls, numerical runs and archived readings offline. It needs no Git history, private sources or outside checkout. The larger point count uses `cc` when available. The Python fallback is much slower. The computations on curves also rely on external mathematics recorded in the ledger.

[Source catalogue](sources/README.md) · [Earlier questions and the records they left](HISTORY.md) · [Astra's review and what changed](reports/transition/README.md)
