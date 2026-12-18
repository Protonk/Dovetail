# Two dates in one file

[Question](../README.md) · [Try the five cards](../onboarding/cards.md) · [Ledger](../CLAIMS.md)

## Friday can certify Tuesday

Start with the dated reports $(2,6),(4,4),(4,4)$. At Tuesday's meeting only $b\le4\le a$ is justified. The extra unchanged day rules out neither $(5,4)$ nor $(4,2)$ as the next report. These are possible **abstract histories**. No curve with either discrepancy has been exhibited.

Suppose Thursday brings a proof of $a\le4$. This excludes the first continuation. Bob could still lower his entry. On Friday a proof of vanishing in orders 0 through 3 gives $b\ge4$. Both entries were already correct on Tuesday. Monday's pair differed, so we can date the last change precisely. In this stipulated file Tuesday is the date we can certify and Friday is the earliest date we have the evidence to do it.

The [replay](../experiments/walk.py) accepts the opposite bounds as additional hypotheses. It retains the first day of the current pair, carries the bounds forward and rejects a later contradiction. It never treats the end of the input as a promise. Run `python3 -B experiments/walk.py --thursday`. To see a jump, a delayed crossing and two different timeouts use `python3 -B experiments/walk.py --budget 4 --log`. Repeat with `--delay 1` or `--guard`. The latter explicitly assumes $a\le b$.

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

## Return to Clay

Use the full [signed equation and the two effective searches](arithmetic.md), with nonzero discriminant. Each elliptic curve over the rationals admits an integral presentation. [Wiles, printed and PDF p. 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) [WILES@2] specifies a nonzero leading coefficient at the exponent equal to the rational rank. He omits finitely many Euler factors. Restoring the standard local factors preserves order at 1. At a good prime the local denominator there is $\#E(\mathbb F_p)/p>0$, at a multiplicative prime it is $1\pm1/p$, and at an additive prime it is 1. The completion in our computations also multiplies by a unit near 1. Neither the refined leading constant nor a statement only about positive rank replaces this order assertion.

Under the stream hypotheses on **each** input the [client `allInputs`](../clients/Client.lean) gives
$$
(\forall E,\ a_E=b_E)
\iff
(\forall E,\ \exists t,\ A_t(E)=B_t(E)\ \land\ F_E(t)).
$$
The date may depend on $E$. Equality gives a witness by taking the later attainment date. Conversely an agreement that lasts through that later date, or occurs after it, gives equal true values. The Lean variables stand for the family of streams and two numbers. The arithmetic interpretation is external.

A useful way to attack the assertion is to split it as in [Chase](../Dovetail/Chase.lean).

Duty | Why it matters | Control if left out
---|---|---
For every input, eventually $B_t\le A_t$ | Equivalent to $b\le a$ | Constant $(0,1)$ never reaches contact. A rule about every meeting holds vacuously.
For every input and every date, $A_t\le B_t$ | Equivalent to $a\le b$ | A jump from $(0,1)$ to $(2,1)$ reaches contact without equality. A later crossing can also undo a meeting.

Together the first contact is equality and every subsequent pair agrees with it. Either duty alone is insufficient. These controls are stream examples.

## What a certificate would have to supply

A quantified claim about all future days is itself a problem to prove. A candidate finite certificate needs a stated input, a check that terminates, and a proof that passing excludes both kinds of revision. On a particular curve use a rank upper bound and proofs that all lower coefficients vanish. On [389a1](small.md) both are available. On [Stein's example](four.md) the independent points, exact central zero, even sign and nonzero fourth coefficient leave $a\ge4$ and $b\in\{2,4\}$. The saved enclosure of $\widetilde\Lambda''(1)/4$ is $[-221871,221871]10^{-6}$ including tails. A nonzero second derivative would force a crossing. Proving it zero would still leave the rank cap to supply. Neither file purports to record the actual earliest calendar day of its numerical witnesses.

For a **uniform algorithm** there is a useful distinction. On all valid equations a total procedure returning any bound on the pair's final date is equivalent to computing both numbers, given the fixed effective searches. From the bound run through that date. From the numbers run until both appear together, which terminates by accumulation and attainment. Both directions need only finite simulation besides the indicated procedure. On an invalid input check the discriminant first. A wrong proposed pair can make the second search diverge. Merely deciding whether the numbers are equal need supply neither number. If rank BSD holds, a constant yes decides that bit and the first-contact algorithm separately computes both.

Truth in the standard integers, a finite object a reader can check today and a proof in a specified formal theory carry different requirements. [The arithmetic presentation](arithmetic.md#what-logic-this-buys) makes the metatheory explicit. The equivalence above changes the form of the target. It supplies no proof of either missing universal inequality.
