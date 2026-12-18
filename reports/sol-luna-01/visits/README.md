# May the reference tie?

Three readers volunteered the private-coin problem as their snag at the end of the first sitting. We fixed the [two prompts](plan.md) from their closing messages, then waited for the separate first-sitting archive before asking them back. Each retained their own conversation. No other pupil's work or review was supplied. Only an incomplete or incorrect argument triggered the second prompt. These are selected return visits with changed hypotheses.

Reader | Original reply | Return without hint | After one hint
---|---|---|---
04 | [One common multiple for a single run](../full/04.md#twists) | [Always say zero](04-1.md) | [Gets the limit but asks for a stronger matching promise](04-2.md)
06 | [Suggests a cutoff, remains uncertain about the tail](../full/06.md#twists) | [Stop on two consecutive equal replies](06-1.md) | [Retracts, then prices the tie](06-2.md)
08 | [Suggests cutting off all query sizes together](../full/08.md#twists) | [Random depth and a fair coin, then one common cutoff](08-1.md) | Both arguments supplied on the return

[Record](record.csv) gives UTC save times and SHA-256 of the prompts and public replies transcribed here. These are capture times. The original seven replies per reader have their own [desk dates](../raw/times.csv).

## The rule from 08

The secret is either the reference, where every depth returns 2, or a rank-zero input with a finite bag. At depth $j$ the latter reports the number of entries at least $j$. We retain the right to ask for coefficient residues. A private fair-coin reader must halt almost surely on each input. It must correctly say zero **more than half the time for each rank-zero input**. The advantage can depend on the input.

How often can it be right on the reference?

**Exactly half is attainable.** Here is an explicit implementation of [08's rule](08-1.md). Toss until the first head, at position $J$ starting from one. Ask just for $r_J$. On zero answer zero. Otherwise toss a fresh coin to choose between zero and positive.

On the reference this gives a tie. On a rank-zero input let $h$ be the largest bag entry, with $h=0$ for an empty bag. Then
$$
\Pr(J>h)=\sum_{j=h+1}^{\infty}2^{-j}=2^{-h},\qquad
\Pr(\text{correct})=\tfrac12+2^{-h-1}.
$$
The only infinite toss prefix has probability zero. No residue query is needed. There is no uniform positive margin on the rank-zero side. Capping $J$ ruins the strict advantage for a bag reaching that cap.

**More than half is impossible.** Suppose the yes probability on the reference is $p>1/2$. Let $A_n$ consist of private tapes that lead to a finite yes there and ask only depths and moduli at most $n$. There is no bound on the number of questions or tosses. Every finite yes belongs to some $A_n$, so $\Pr(A_n)\uparrow p$. Choose one $n$ with mass above half.

Ask the [matching premise](../../../notes/delay.md) for $m=n$ and $M=\operatorname{lcm}(1,\ldots,n)$. On that single rank-zero input, use the same tape as on the reference. For every tape in $A_n$, equality of each reply determines the same next question through the final yes. Thus the machine wrongly says yes more than half the time. This part also works with divergence counted as failure.

At $p=1/2$, a different matching input for each $n$ can have yes probability arbitrarily close to half from below. In fact the geometric rule gives just that. On the reference the yes probability using depths through $n$ is $(1-2^{-n})/2$. This is the entire yes probability on a rank-zero match with bag $\{n,n\}$. Exchanging a limit for a single input here would rule out the working rule.

## A second proof from the first sitting

[03](../full/03.md#twists), [05](../full/05.md#twists) and [07](../full/07.md#twists) used finite accepting coin prefixes. Stop each prefix when the answer is issued, retaining exactly the bits consumed. These disjoint events have total mass $p$. If $p>1/2$, finitely many already weigh more than half. Pool their finite transcripts, then choose the rank-zero input once. Every extension of a selected prefix follows the same accepting run on that input.

[Reader.jointUse](../../../Dovetail/Reader.lean) and [Mixed.oneFoil](../../../clients/Client.lean) check the finite pooling step for a list of deterministic rules, one for each fixed choice of coins. The probability calculation, dependence on only the bits consumed by a finite computation and arithmetic existence premise are outside Lean. [Exact controls](../../../experiments/test_delay.py) check the geometric tail and both failed stops.

## Two different places to intervene

**04** assigned success probability zero on the reference and called that a tie. After the hint the limit was correct. The missing operation was one they had already used on a single transcript. A tape asking modulo 4 and a tape asking modulo 6 can both be answered from the same equation modulo 12. The pupil saw a need for a new existence theorem. We would first ask them to do those two divisions.

**06** had already supplied the two-entry bag on the [wait card](../full/06.md#wait). Their new rule stops at depth two on both the reference and the bag $\{2,2\}$, giving the same answer before the drop. The reason given for retracting it also fails. Two consecutive 2s do agree. Their final observation about a lower bound approaching half is useful. It describes the tie case precisely, while leaving the strict case unaddressed.

**08** had proposed bounding depths and moduli on the first visit. The return added a working rule and a proof that the stricter demand is impossible. We changed the comparison, explicitly required almost-sure halting, restricted the inputs and offered another attempt. This exchange cannot isolate the effect of any one change.
