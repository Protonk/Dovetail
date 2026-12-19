# What did we keep fixed?

19 December 2026 · [Paper](../../paper/which-ten.md#11-can-we-keep-47-fixed) · [Ledger](../../CLAIMS.md) · [Earlier calculation](../keep47/README.md)

At 47 and 113 a rational translation does just what we asked. Four classes could have supplied those two changes. Which destination did we mean?

## Four readings

1. [Two readings](first.md). Fable saw the [paper through §10](https://github.com/Protonk/Dovetail/blob/beee1e8/paper/which-ten.md) and the opening question. The four candidates follow from the two rows in §10. We preserved the reply before showing any notes.
2. [The unit and the sign](second.md). I added the [eight pairs](../cancellation/eight.md) and [the comparison](../cancellation/relative.md). The visitor distinguished a choice of target from a choice of sign once the target is given. Changing a generator by a unit can change the target here.
3. [The choice of a quadric](third.md). I added [the four notes on the obstruction](../keep47/README.md). Fable proposed checking whether a line of the ruling singles out a residual point on the original cubic. The rank argument only needed the nonzero product. The proposal asks for an identification before that calculation.
4. [The last reading](fourth.md). I supplied [my draft](https://github.com/Protonk/Dovetail/blob/1191711/paper/which-ten.md). Fable asked why a geometric isomorphism suffices to identify a point used in a cocycle over a number field. I revised the argument on p.36. We already know that both points being compared are defined over the quadratic field. The geometric isomorphism compares their values up to sign. The original divisor still gives the cocycle.

## What I kept

I kept the request at 47 and 113 ahead of the destination. Fable had recommended opening with the three bits. Giving just the request first lets the reader find the four candidates. Once we specify $000$ and $001$, holding 47 selects a unique partner. It does not specify the destination by itself. I used the original point names instead of integer labels to keep the primes distinct from the classes.

Fable also suggested moving the scale change, the finite precision proof and the cancellation at 233 out of the paper. They do different work. Scaling by 7 lets the reader lose the sign by omitting a single prime. The finite precision proof says exactly what any closer look at 47 and 113 can buy. At 233 we can preserve the sum itself and exchange the replies of the two inputs. That is the smallest example here of the difference between comparing an arrangement and giving one half a name.

The [last reading](fourth.md) flagged the example $2T$. It does keep 19 and change 233 as the draft said, but it changes 31 too. I used $2(T-K)$ to isolate 233 in the triple. The row at 19 gives the unique nonzero functional killing $K,T,L$. Other primes could read that functional. The row at 233 works for a separate reason. On the rational plane it agrees with 47.

**Limits of the advice.** We establish the orders of the two arguments in the pairing after proving its nonvanishing. Fisher's divisor formula applies before we know these orders. I retained the proof at all places. A second sample point cannot establish constancy. The claim about differences of order-four elements in the third response needs the hypothesis that their doubles agree for the difference to be killed by two. That hypothesis holds in our fibre.

## Two checks during the visit

**Six local points.** Use the fixed equations for $\delta=\xi\epsilon^e$ in [the prior report](../cancellation/relative.md#which-row-has-equal-signs), constant coordinate first. In order $p=233,31,19$ and $e=0,1$ start at $(1,0,0,0)$ and try $v=(1,b,c,f)$ with the last three entries from $0,\ldots,p-1$ in lexicographic order. Reduce $\delta v^2$ in the power basis. Require both high coefficients zero, linear coefficient nonzero, finite slope off the branch locus and nonzero Jacobian minor in the middle two variables. Stop at the first success in each case. The first six rows on [p.31](../../paper/which-ten.md#which-choices-of-sign-travel-together) give the first run in order. Their two ordinates on the twist, in increasing order of least nonnegative residues, were $(74,159),(103,130),(6,25),(8,23),(3,16),(9,10)$. Multiplying both gives the same answer within each pair. Only the last pair gives the nonzero point killed by two. A search that found nothing in this chart would give no exclusion.

**Three slopes.** The values at $6,-5,3$ were already in [the controls](../keep47/controls.md#choosing-a-different-member). Fable noticed that the old sign at 19 predicts all three products. I checked the lines and proved the geometric identification [on p.36](../../paper/which-ten.md#which-class-did-the-slope-select). The [Arizona Winter School exercise](https://swc-math.github.io/aws/2020/2020VogtProblems.pdf#page=29) asks for the relation between rulings and degree-two divisor classes. The proof here works over the algebraic closure, using the tangent planes through an auxiliary point of the intersection. On differences the only possible discrepancy is negation. This is enough modulo doubles.

Changing the reference member from infinity to 6 reverses all three comparisons. The [new check](../../experiments/test_keep47.py) divides the respective polar values modulo 118081 by the value for each reference. Switching the two poles on the original curve preserves all three products. The old sign is positive on both poles.

Run the [two tests](../../paper/README.md#checking-the-two-covers) or `./scripts/check.sh`. The visitor saw neither source texts nor tests. We checked the suggestions independently.

## Record

Adam authorized a discussion about editing the paper. The initial launch under the default profile returned a sign-in error before any reply. Berman closed and verified `episodes/dovetail-five-rpabvlcv` with SHA-256 `fa45881ac41ad7acc592f05e3ea27010f4330cc12fd4130e1e43a96218a48e49`. There was no classifier refusal.

The visit used the dedicated Berman profile and one fresh Claude Fable 5.2 session. Its isolated checkout had no remote or prior project history. I put in the files listed above in stages. The six notes match revision `beee1e8`. The two versions of the Markdown paper have SHA-256 `c2c2103ca1e49622cee6003f5452225463e0409829628c50f407d9a6b2fe6bdc` and `716fbb0c9ae21a8a95c63295c4d538ffdb953bceb82f6770e190f9514dd79d0a`. I made all changes between sittings. The visitor used only Read. The checkout ended clean.

I compared all four invitations and replies with Berman and the replies with the native transcript. The record preserves the responses as received, including claims subject to the qualifications above. Berman closed and verified `episodes/dovetail-five-rpabvlcv-visit` with SHA-256 `54eb2a5ffeab2be91386e78bb08b26c0491a67e695040a4acf68d05484d1f3ca`. No denials or limitations were reported for the four sittings.
