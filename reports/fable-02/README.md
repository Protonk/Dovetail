# Two readings of Which Ten?

19 December 2026 · [The invitation and first response](first.md) · [Plan](plan.md) · [Ledger](../../CLAIMS.md)

Adam invited Fable through Berman. The first launch in the ordinary profile stopped at sign-in, with no model reply. That closed record is `episodes/dovetail-paper-yd1sos2u`. Both subsequent readings used the established Berman Claude home in one native session. Both usage reports name Claude Fable 5.2. There were no denials, classifier stops or reported limitations in the two readings. The closed Berman record `episodes/dovetail-paper-yd1sos2u-read` verified with digest `5016e04b37256cd28780f32db985d2625ae48f274708930c7823e75db2c039ab`. The CLI telemetry remains in Berman.

## What Fable read

The visitor had an isolated checkout of the tracked files, with no parent conversation or private library. For the [first account](first.md) Fable opened only [the paper at 2ca6614](https://github.com/Protonk/Dovetail/blob/2ca6614/paper/which-ten.md). I recorded the response before sending the revision. I advanced that checkout to [0631f0d](https://github.com/Protonk/Dovetail/blob/0631f0d/paper/which-ten.md). For the [return account](second.md) Fable read the revised paper, [the linear witnesses](descent-run.txt), [the third direction](../../notes/third.md) and [the auxiliary calculations](../../notes/third-checks.md), in that order. Fable ran no programs. The checkout was clean before and after. The responses are reproduced as received. The checks and the final version are mine. Fable did not see the second revision.

## First revision

Fable wanted to know where the multiplier came from, what the exclusion said about Selmer classes, and why the descent stopped at an inequality for a finite image. We kept the two tours, the character at a root, the exceptional lift at 13 and the example at 137. We factored the multiplier, named the local conditions and finished the descent. In the recipe for all permitted records, $U$ and $V$ differ from the old witnesses by $2(2P_1+P_2)$ and $2(P_1+P_2)$ respectively. This preserves their classes and makes the earlier coordinates exactly $O$. The recipe counts each record once and recovers the opening step as $54V$.

The [initial search](linear-first.txt) tried primitive linear forms in expanding boxes, keeping earlier relations when one new prime ideal could be eliminated modulo two. It left the ideals at 2 and 5 with residue zero. The [shorter proof](../../paper/which-ten.md#how-many-directions-can-the-cubic-allow) instead insists that the largest rational prime occur once. Its [witness list](descent-run.txt) works in the class group itself, using the principal ideal of the rational prime to supply the missing root in each of two split cases. The [twist check](prescribe-run.txt) constructs a point separately for each request. We used $h(u)\equiv c^2\bmod p^3$ simultaneously for the primes with root targets. The analytic lower bound uses the orders at 3 and 5 even if every requested reduction is $O$. The general transfer formula requires the poles of $u$ to be in the inspection set and $w$ in $h(u)=Jw^2$ to be a unit outside it. Simply allowing any positive $J$ in the same square class would permit spurious prime factors.

## Second revision

Fable checked the 38 linear witnesses by hand. A missing prime would have escaped that check. The [new inventory](audit-run.txt) includes every prime through the Minkowski bound, checks the rootless cases by resultants and the single-root cases by discriminants. Its $a,c$ are the $a,b$ of the original run. The cofactor at 139 uses exactly the prime accounted for last over 137. The [controls](../../experiments/test_fable_return.py) delete a root and repeat a root, try the wrong sign at 17 and replace the step at 19 by one of order two.

Fable observed that the norms of $t-3$ and $t-5$ left two possible class groups. The [point calculation](../../paper/which-ten.md#what-did-the-four-points-measure) settles the choice. It also identifies the first two directions with unit classes and the last two with a basis of the classes killed by two. The [independent check](#an-independent-unit-check) below needs no class group table.

I kept both proofs of exclusion. The sign product can be checked on four points because of the descent. The direct proof transports the relation to a twist. The example at 487 now uses the basis first and keeps its second multiplier as a check. I kept the scope of the finite reader precise. Some global facts can be settled from the supplied replies, for instance the absence of rational 2-torsion from the count at 3. The sequence in §7 concerns one particular exclusion, with the sign and central vanishing supplied throughout.

I followed Fable's suggestion to end with a nonzero complex derivative as the hypothesis. The question asks for an object that would bound rank by two. We distinguish two ways to contradict such a bound. In the paper the three point classes already suffice by the torsion check. In the [separate comparison](../../notes/third.md), Castella–Hsieh use the rationalized Selmer space at 7 [KATOCLASS@4]. The point rank bounds that dimension from below. The 2-Selmer dimension alone would not do so in general. The even steps in that note use the alternating pairings on successive quotients [KATOCLASS@24] [KATOCLASS@25]. Fable did not independently verify those inputs. We have no implication from the complex derivative, and we kept the auxiliary family and second curve in the notes.

## An independent unit check

Use $\lambda,\mathfrak d$ from [the paper](../../paper/which-ten.md#what-did-the-four-points-measure). In the [preliminary search](class-plan.md) we looked for a norm-two generator or units. For $0\le c\le400$, $|b|\le15c+50$ (only positive $b$ when $c=0$), round $-bt-ct^2$ at each of the three approximate real roots to obtain a trial constant $a$. The [raw output](class-first.txt) includes repetitions. Approximate roots were obtained by nine Newton steps from $-8.5,2.5,6.5$. Absence from the list proves nothing. Norms were checked by integer determinants.

Take $u=4t-27$, $v=t^2+3t-49$. Both have norm one. The [exact check](../../experiments/descent_audit.py) gives the following quadratic symbols.

| $(p,t\bmod p)$ | $u$ | $v$ | $t-3$ |
|---|---|---|---|
| $(5,0)$ | $-$ | $+$ | $-$ |
| $(17,12)$ | $+$ | $-$ | $+$ |
| $(13,11)$ | $+$ | $+$ | $-$ |

The first two rows show that $u,v$ span the two norm-positive unit dimensions modulo squares. If $\mathfrak d=(z)$ then $t-3$ is a norm-positive unit times $z^2$. The last row excludes that. Thus $[\mathfrak d]=\lambda^{-2}\ne1$. This checks the order-four conclusion without using the ideal classes of the points.

## Where the new prime came from

During the return sitting I pursued the first question about finding multipliers. After seeing the prime 19 in the initial induction I [predicted its sign relation](law-plan.md) by hand. The [first screen](law-first.txt) used coefficients of absolute value at most 300, the three divisibility congruences, the norm up to a square and three trial real arguments. The [exact check](ray-proof.txt) uses the discriminant of the chosen quadratic to control all real values. I tried multiples of the earlier isolated moves to make all four reductions trivial. The move from 5 gives only two replies at 19. The move from 11 gives all fourteen. These are selected examples. Run `python3 -B experiments/fourteen.py` and `python3 -B -m unittest discover -s experiments -p test_fable_return.py -v`.

For each of the two starting points the [check at 13 and 19](../../experiments/test_fable_return.py) compares the pairs produced by $2R+H$ and $H$ with all pairs of the prescribed sign. They agree. Repeating $2R$ alone reaches only 70 of the 140 pairs because its two periods are 10 and 14. This is a restriction on how we walk. It disappears when we add the second move.

The [converse for every finite product of the root signs](../../paper/which-ten.md#must-a-multiplier-exist) uses the ray pairing [RAYPAIR@2] [RAYPAIR@9] [RAYPAIR@10]. The descent has to fill $W$. Without that step, vanishing of a character on rational points would only test a subspace. To find an actual multiplier after existence is proved, enumerate integral triples in the power basis by increasing maximum absolute value. Check the congruence at 2, signs by real root isolation, and prime ideal valuations by factoring the integer norm and testing membership in successive ideal powers. The full ring is $\mathbb Z[t]$. A nonzero element has no zero conjugate. The search terminates for a relation. For a failed relation use a basis point with negative product as a finite witness before starting any search.
