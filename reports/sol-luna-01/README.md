# Would you pay for Thursday?

*First sitting · 18 December 2026 · four Sol readers and four Luna readers*

Alice has certified four independent rational points. Bob has certified a nonzero coefficient at index four. They have agreed for two days. Should we enter both true numbers as four?

**Nobody signed.** That agreement concealed a disagreement about which way Bob could move. [04](full/04.md#meeting) allowed both reports to rise. [06](full/06.md#meeting) left the directions implicit. [07](full/07.md#meeting) offered $(5,3)$ and named the one extra inequality that would settle the original case. A vote on closing the file would have lost all three readings.

[First accounts and method](record.md) · [Return visits](visits/README.md) · [Two questions to hand on](next.md)

## The lesson that came back from a pupil

The next machine hides a rank $a$ and a finite bag of positive integers. At any depth $j$ it reports $a$ plus the number of bag entries at least $j$. The reference has rank two and an empty bag. A rank-zero rival with two entries of length $m$ gives the same replies through depth $m$. A reader can also ask for equation coefficients modulo integers. The [arithmetic premise](../../notes/delay.md) supplies matching rank-zero rivals for any one modulus and depth.

Everyone found the deterministic obstruction. Run the reader on the reference. If it stops, combine its moduli and cover its greatest depth. One rival replays the whole path. The next card gave the reader private coins and asked for success strictly above half on every input.

* [02](full/02.md#twists) bounded the requests in the accepting runs. [03](full/03.md#twists), [05](full/05.md#twists) and [07](full/07.md#twists) collected a finite set of accepting coin prefixes. Both proofs choose **one** rival after collecting more than half the mass.
* [01](full/01.md#twists), [04](full/04.md#twists), [06](full/06.md#twists) and [08](full/08.md#twists) left the strict question open. The last three named this obstacle in their closing messages. We asked those three back.

On the return we let the reader **tie on the reference** while still having to win on every rank-zero rival. We also restricted the inputs to those two kinds and required almost-sure halting.

[08](visits/08-1.md) asked at a random depth, said zero on a zero reply, and tossed a fresh coin otherwise. Give every depth positive probability. The reference always ties. Every finite bag gives the reader some chance to get beyond its last entry. Choosing the position of the first head gives success

$$\tfrac12+2^{-h-1}$$

on a rank-zero rival whose largest entry is $h$, taking $h=0$ for the empty bag. Every rival loses. No common margin survives. In the same answer 08 supplied the missing impossibility proof when both sides require strict majorities. Their first response had already suggested the cutoff. We cannot tell which change helped them finish it.

[04](visits/04-2.md) recovered the probability limit after a hint, then wanted a new theorem to match many moduli at once. They had already used a common multiple on one path. [06](visits/06-1.md) proposed stopping at the first repeated answer, having already built the very bag that defeats that rule. These are different places to resume teaching. [The answers, the hint and the check](visits/README.md) preserve both.

## The smaller group

The companion exercise supplied two independent point classes on A and a common 5-Selmer dimension $s$. On B the Selmer group is $H[5]$, the elements killed by 5 in a finite abelian 5-group $H$. With $|H|\le25$ the entire count fits on one line.

$$25\le 5^s=|H[5]|\le |H|\le25.$$

[01](full/01.md#tool) correctly classified the group **if** $s=2$, then said $s$ might be larger. [06](full/06.md#tool) reached $s=2$ and retained the cyclic group of order 25. That group has only five elements killed by 5. The difficulty in both accounts can be located after the last directory lookup.

We then supplied $s=2$ and raised the bound to 625. Could the answer to “does some nonzero class lift?” still identify the curve? The guide used a group of order 625 for a yes on B. [01](full/01.md#transfer), [03](full/03.md#transfer) and [07](full/07.md#transfer) found a smaller one, $C_{25}\times C_5$.

**125 is the first possible size under the exercise's group rules.** Multiplication by 5 on $H[25]$ has kernel $H[5]$ of size 25. A nontrivial image has size at least 5, forcing $|H|\ge125$. The pupils' example attains it. The original $C_5^2$ still answers no. All four readers required a genuine rank-zero curve and a nonzero lift on that same member for a disproof about curves. The abstract example supplies neither certificate. [Control](../../experiments/test_lessons.py) · [Actual pair](../../notes/companions.md)

## A zero and a decision

All four zero readers used the denominator theorem on 389a1 and gave an endpoint where weaker bounds fail. The second derivative of Stein's curve was harder. [02](full/02.md#transfer) and [05](full/05.md#transfer) chose the same legal value $u_2=0.1$ for a synthetic order-two alternative. [04](full/04.md#transfer) chose 1 outside the interval. [08](full/08.md#transfer) got the two possible orders and asked about a reduction from undecidability when offered the reverse trade.

The reverse trade needs just a zero decision. On zero, return the dummy gap 1. Otherwise refine until an interval excludes zero and return the nearer endpoint's distance from zero. [What is still unknown](../../notes/four.md) is how to supply the decision uniformly on the promised inputs.

## Which line can go?

[04](full/04.md#return) and [06](full/06.md#return) both volunteered Monday for deletion. It is unnecessary to deduce Tuesday's inequalities. It is also the only row that lets a teacher point to Bob actually moving from 6 to 4. Keep it. Wednesday is dispensable for the bounds and useful for testing the temptation to stop on a repeat.

One edit follows from [08's return](full/08.md#return). Asked to revisit the first entry for Thursday, they went back to their first card, a different curve. In the next version the question names Alice and Bob and their Tuesday fours. The original texts stay with this record.
