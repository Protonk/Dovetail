# When two requirements trade places

18 December 2026 · [Class](../README.md) · [Card](card.md) · [Save times and hashes](record.csv) · [General calculation](../../tie/price.md)

After all eight exits I sent each reader the same new card, keeping their own context. It quotes [08](../raw/08/exit.md). [02](../raw/02/exit.md) and [05](../raw/05/exit.md) had independently asked versions of the question. I chose the swap after seeing the exits. The reviewer of the eight-card sitting saw none of these replies. The calls below are mine. The record gives UTC capture times for the prompts and transcribed public replies. The heading on the card is for filing.

**Does the bill go up?** Yes. The demand at 1 drops to $1/8$ and the demand at 2 rises to $1/4$. Reaching past 2 already means reaching past 1. Thus both probabilities must be at least $1/4$. Add the strengthened bounds to get $9/8$ pennies. In the one-penny rule, spend one extra penny whenever you would have bought depth 2. This happens with probability $1/8$, and the new paid wins at rival 2 supply exactly the missing $1/8$.

Reply | What survived the change
---|---
[01](01.md) | Counts the winning branches of the old rule correctly. They give $5/8$, short of the new $3/4$. Withdraws support for a guess of $5/4$.
[02](02.md) | Gives the strengthened bound, moves the purchase and checks the new wins.
[03](03.md) | Gives a weak bound at 2 and keeps the price open. Reconsiders the sufficiency of adding the raw requirements.
[04](04.md) | Gives the new distribution explicitly and explains why the raw sum can be too small.
[05](05.md) | Prices precisely the event on which the original rule spends one extra penny.
[06](06.md) | Gives a strong lower bound using correct reference decisions. Reverses which paid decisions win. The last sentence also misses that the sum of the strengthened bounds has changed.
[07](07.md) | Gives a working distribution, costs it correctly and identifies the winning branches. The last lower-bound sum uses $2^{-h}$ where it needs $2^{-h-1}$ for $h\ge3$. As printed it totals $5/4$.
[08](08.md) | Answers the pupil's own question, with construction, costs and bound against adaptive rules.

## A check that can fail

Six gave $9/8$. Four gave a complete account. [06](06.md) explicitly says to declare reference on 2, then scores that declaration as a win on rival 2. The coincidence is unusually good. Given a purchase, the mass at depth 1 is exactly half. The entire mass above depth 2 is also half. Either way of counting gives $3/4$ including the free branch.

I chose **06 alone** for a [last check](check.md) after reading those accounts. No correction was supplied. The [reply](06-check.md) retracts the loss on the depth-3 query against rival 2, still awards wins to reference declarations against rivals, and reports $15/16$ against rival 3.

Against any rival the only winning declaration is rival. Here are the actual paid branches, always adding a free win of probability $1/2$.

Rival | At depth 1 | At depth 3 | All paid wins | Total success
---|---|---|---|---
0 | 0 → rival, win | 0 → rival, win | All depths | $1$
2 | 2 → reference, lose | 0 → rival, win | $J\ge3$ | $3/4$
3 | 2 → reference, lose | 2 → reference, lose | $J\ge4$ | $9/16$

The same rule can be described correctly, priced correctly, and scored backwards. On the next card change the hidden input while holding one toss sequence fixed. Ask who wins before asking for a probability.
