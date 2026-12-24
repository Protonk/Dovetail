# Two dates in one file

[Question](../README.md) · [Try the five cards](../onboarding/cards.md) · [Ledger](../CLAIMS.md)

## Friday can certify Tuesday

Start with the dated reports $(2,6),(4,4),(4,4)$. At Tuesday's meeting only $b\le4\le a$ is justified. The extra unchanged day rules out neither $(5,4)$ nor $(4,2)$ as the next report. These are possible **abstract histories**. No curve with either discrepancy has been exhibited.

Suppose Thursday brings a proof of $a\le4$. This excludes the first continuation. Bob could still lower his entry. On Friday a proof of vanishing in orders 0 through 3 gives $b\ge4$. Both entries were already correct on Tuesday. Monday's pair differed, so we can date the last change precisely. In this stipulated file Tuesday is the date we can certify and Friday is the earliest date we have the evidence to do it.

Now change Thursday. Bob drops to two. On Friday we receive proofs of $a\le4$ and $b\ge2$. Someone who closed the file at the meeting missed the crossing.

History | When is the equality question decided? | Last change of the pair | When can we certify that date?
---|---|---|---
Both stay at four | Friday, yes | Tuesday | Friday
Bob drops to two | Thursday, no | Thursday | Friday

The [replay](../experiments/walk.py) accepts the opposite bounds as additional hypotheses. It copies both entries before advancing the clock, retains the first day of the current pair, carries the bounds forward and rejects a later contradiction. It never treats the end of the input as a promise. Run `python3 -B experiments/walk.py --thursday`. To see a jump, a delayed crossing and two different timeouts use `python3 -B experiments/walk.py --budget 4 --log`. Repeat with `--delay 1` or `--guard`. The latter explicitly assumes $a\le b$.

## What is proved about reports

On a single fixed input let $A_t$ be the running maximum from Alice and $B_t$ the running minimum from Bob, with missing above every finite index. The hypotheses are soundness $A_t\le a,\ b\le B_t$, accumulation in the indicated directions and attainment of each true value at some finite date. The workers need not know those dates.

Write $F(t)$ for the assertion that every pair at $u\ge t$ equals the pair at $t$. The [proof in Lean](../Dovetail/Finality.lean) gives

$$
F(t)\iff (A_t=a\ \land\ B_t=b).
$$

Once correct, the entries cannot improve by soundness. In the reverse direction compare with any date after both witnesses and $t$. At a meeting $A_t=B_t=k$, this specializes to

$$
F(t)\iff (a\le k\ \land\ k\le b).
$$

One theorem implying $a\le b$ would give both at once. Conversely either separate bound can leave a possible change on the other side. A proof of $F(t)$ gives an upper bound on the last date. To recover the exact date, scan the saved record for the **first** occurrence of that final pair. Accumulation prevents leaving a pair and coming back. If it was there from the outset, use date zero.

A final pair may be unequal. A provisional [yes/no display](appointments.md#alice-and-bob-need-two-amendments) can stay “no” while the pair goes from $(0,2)$ to $(1,2)$ and stays there. A strict crossing settles inequality even if both numbers can still change. An improving evidence log can also keep growing after the pair is final.

## How much change is left?

[Astra's observation](../reports/transition/review.md) gives a single quantity to measure. Once Bob has a finite report, use **signed integers** $d_t=A_t-B_t$ and $D=a-b$. By accumulation $d_t$ can only increase. By soundness

$$
D-d_t=(a-A_t)+(B_t-b).
$$

Each term on the right is nonnegative. Each unit of improvement by either worker spends exactly one unit of this difference. In particular
$$
F(t)\iff D\le d_t.
$$
See `signed_slack`, `signed_progress` and `signed_close` in [Finality](../Dovetail/Finality.lean). The last equivalence uses attainment. Without it a pair might stay wrong forever. The sign does work here. Along $(0,1),(1,1),(2,1)$ with no further changes, the absolute difference reaches its final value on day zero.

An independent upper bound $D\le U$ leaves at most $U-d_t$ further unit improvements between the workers. Even one remaining unit could take arbitrarily long. The [replay function `date_pairs`](../experiments/walk.py) carries such bounds forward. Each gives $a\le B_t+U$ and $b\ge A_t-U$. It checks for contradictions as new entries arrive. It relies on the caller to prove the bound. The [controls](../experiments/test_finality.py) include a negative final difference, a false bound exposed later and a bound that falls one unit short.

On [Stein's file](four.md#try-to-spend-it-again) $d_t=0$. Suppose one could prove **only** $D\le1$. The four points would imply $b\ge3$. The two remaining candidates for $b$ are 2 and 4, so Bob's four would be safe. The inequalities would still allow Alice to reach five. The [client `oneShort`](../clients/Client.lean) verifies the implication. We have no such upper bound in this file. The pair $(5,4)$ tests the stated premises alone.

**After Fable's visit.** On adding [Charles's cap](charles.md), $a=4$ and $D\in\{0,2\}$. The one-unit target and equality now coincide. Keep the original premises for the exercise above.

## Return to Clay

Use the full [signed equation and the two effective searches](arithmetic.md), with nonzero discriminant. Each elliptic curve over the rationals admits an integral presentation. [Wiles, printed and PDF p. 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) [WILES@2] specifies a nonzero leading coefficient at the exponent equal to the rational rank. He omits the primes dividing $2\Delta$. Restoring the standard local factors preserves order at 1. At a good prime the local denominator there is $\#E(\mathbb F_p)/p>0$, at a multiplicative prime it is $1\pm1/p$, and at an additive prime it is 1. The completion in our computations also multiplies by a unit near 1. It preserves the first nonzero index even though later coefficients may change. The refined leading constant is a separate question.

Under the stream hypotheses on **each** input the [client `allInputs`](../clients/Client.lean) gives
$$
(\forall E,\ a_E=b_E)
\iff
(\forall E,\ \exists t,\ A_t(E)=B_t(E)\ \land\ F_E(t)).
$$
The date may depend on $E$. Equality gives a witness by taking the later attainment date. Conversely an agreement that lasts through that later date, or occurs after it, gives equal true values. The Lean variables stand for the family of streams and two numbers. The arithmetic interpretation is external.

OpenAI presents the rank proof in [the preprint of 19 December 2026, Theorem 1.1](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1). The two directions in [Theorems 1.2 and 1.3](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2) have distinct effects on the searches. Theorem 1.2 gives $a\le b$, excluding a crossing. Theorem 1.3 gives $b\le a$, guaranteeing contact. [Chase](../Dovetail/Chase.lean) proves the following equivalences for reports.

Duty | Why it matters | Control if left out
---|---|---
For every input, eventually $B_t\le A_t$ | Equivalent to $b\le a$ | Constant $(0,1)$ never reaches contact. A rule about every meeting holds vacuously.
For every input and every date, $A_t\le B_t$ | Equivalent to $a\le b$ | A jump from $(0,1)$ to $(2,1)$ reaches contact without equality. A later crossing can also undo a meeting.

Together these imply that first contact is equality and every subsequent pair agrees with it. Either duty alone is insufficient. These controls are stream examples. In signed terms the duties are $D\ge0$ and $D\le0$ on every input. Using a zero upper bound at the outset already uses the first of OpenAI's inequalities.

## What a certificate would have to supply

A quantified claim about all future days is itself a problem to prove. A candidate finite certificate needs a stated input, a check that terminates, and a proof that passing excludes both kinds of revision. On a particular curve use a rank upper bound and proofs that all lower coefficients vanish. On [389a1](389.md) both are available. In the [new timetable](389-run.txt) the same last revision at tick 1 can be certified at tick 3 or 4 depending on the allowed theorems. On [Stein's example](four.md) the independent points, exact central zero, even sign and nonzero fourth coefficient leave $a\ge4$ and $b\in\{2,4\}$. The saved enclosure of $\widetilde\Lambda''(1)/4$ is $[-221871,221871]10^{-6}$ including tails. A nonzero second derivative would force a crossing. On the original evidence a proof of vanishing still needed a rank cap. The [later calculation](charles.md) now supplies it.

Fix the effective searches and their timetable. On all valid equations, three **uniform computational tasks** are equivalent.

1. Given any upper bound on the last revision date, simulate through that date and read both numbers.
2. Given both numbers, subtract to get the signed difference $D$.
3. Given $D$, run from the start until Bob reports a finite index and $d_t=D$. The identity proves that this first hit gives the exact date. Attainment guarantees a hit.

Each direction uses only the supplied procedure and ordinary computation. Reject singular equations first. A guessed difference above the truth makes the last procedure run forever. A smaller guess might be skipped entirely or stop the search too soon. Moreover [a rival matching a finite transcript](small.md#odd-prime-reader) may have a different equation. The transcript obstruction leaves algorithms using the whole equation untouched.

Merely deciding whether the numbers are equal need supply neither number. With rank equality available, a constant yes decides that bit and the first-contact algorithm separately computes both. See [OpenAI, proof of Corollary 16.9, pp. 892–893](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=892) for the terminating search with height determinants and derivatives.

Truth in the standard integers, a finite object a reader can check today and a proof in a specified formal theory carry different requirements. [The arithmetic presentation](arithmetic.md#what-logic-this-buys) makes the metatheory explicit. The equivalence above is a result about reports. The [arithmetic proof](../teaching/reading.md) remains external to the local checks.
