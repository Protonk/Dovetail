# May the reference tie? · Second sitting

18 December 2026 · [Try the cards](../../onboarding/tie.md) · [Record](record.md) · [A question from the class](return/README.md) · [Proofs](../tie/price.md)

[08 in the first class](../sol-luna-01/visits/08-1.md) found a way to tie on the reference and win strictly more than half the time against each finite rival. We gave that problem to eight fresh readers. The reference always replies 2. Rival $h$ replies 2 through depth $h$ and 0 thereafter. The readers may toss fair coins and must stop almost surely.

**The best next exercise needs no probability calculation.** Give a pupil one paid question at depth 3. The reply is 2 and the pupil declares reference. Play it once with the reference hidden and once with rival 3 hidden. Let the pupil score both runs before pooling any probabilities.

## What to unlearn

[01](full/01.md#lesson) found the lesson's $5/8$ win rate on rival 2, found the loss of the edge under a cap of two, and explicitly retained the claim that the tie is impossible. Their [first objection](raw/01/tie.md) is a correct limit with a false conclusion. A sequence strictly above half can tend to half. Ask the pupil for one finite $h$ at which $1/2+2^{-h-1}$ fails.

A second difficulty survived a worked answer. [01](raw/01/receipt.md), [03](raw/03/receipt.md) and [06](raw/06/receipt.md) all priced the rule at one penny while misidentifying wins on a rival. A reply of 2 can come from either secret. On a [separate return](return/README.md) one reader even got the right total from the wrong half of the purchases. Changing the hidden rival from 2 to 3 exposed the error.

## What the class invented

* **Spend the coin first.** Last time the pupil bought a geometric depth, then guessed on an inconclusive reply. This time [02](raw/02/tie.md), [04](raw/04/tie.md), [05](raw/05/tie.md) and [08](raw/08/tie.md) each volunteered a cheaper order before price was mentioned. Half the time say rival for free. Otherwise ask at the first head of a fresh sequence and follow the reply. Same win probabilities, half the expected bill. All four later proved one penny optimal even against adaptive buyers, before seeing our receipt. [07](raw/07/price.md) found the essential inequality and stopped short of summing it.
* **Pool observations.** [03](raw/03/tags.md) had left price open. Faced with adaptive free residue queries, this reader pooled finitely many transcript patterns into a common modulus, then took a limit. That is the step a proof about one run can miss. [07](raw/07/tags.md) isolated precisely the remaining gap. [06](raw/06/tags.md) chose a different rival per run.
* **Change the order of the demands.** Three pupils asked versions of the same new question. We [passed one case back](return/card.md) to all eight. Trading the requirements at heights 1 and 2 leaves their sum at one penny and raises the minimum to **9/8**. Six gave that price. Four justified the cost, the lower bound and the winning branches together. A purchase deep enough to beat 2 has already gone past 1. In general the bill uses the largest demand still ahead at each height, including the present demand.

The four independent cheap rules were all from Sol. None of the four Luna openings solved the tie. The worked move itself came from a Luna reader last time. The two classes saw different problems and had different histories. There is one reader per model and order combination here. These observations suggest exercises, with no estimate of model or order effects.

## What to keep and what to cut

Keep the permission to buy nothing. [03](raw/03/exit.md) flagged it and [equality in the lower bound](../tie/price.md#one-penny-and-what-it-buys) shows why. Every optimal rule in the original price game must skip payment on half the reference runs.

Keep the contrast between **almost every tape** and **every tape**. All eight rejected the latter requirement for fair tosses. Five gave the common bound on depths needed to prove it. Four gave a working rule using one random integer instead. Assigning a default at the end of an infinite string of tails cannot produce a finite stopping event.

Cut the request for another general explanation of the receipt. Try [two runs with the same reply](../tie/next.md) in its place. Keep that card separate from the unmodified record. It has yet to be tried with a fresh reader.

## What goes back to Dovetail

All eight ruled out a finite expected bill for the harmonic demand, including readers with errors in sampling or scoring. The distinction matters. [Two expected tosses](../tie/price.md#what-does-one-toss-buy) suffice even then. A cheap random choice can force very expensive observations.

The price proof carries to the **restricted** 389a1 versus rank-zero twist transcript. It needs the [empty bag](../../notes/delay.md#the-empty-bag--after-the-second-sitting) in addition to the positive lengths used in the first class. For the geometric demand that one case raises the minimum from $3/4$ to $1$. This is a result about what a specified reader can buy. The class saw no curve facts. The arithmetic input, the price proof and the [exact checks](../../experiments/test_tie.py) are separate.
