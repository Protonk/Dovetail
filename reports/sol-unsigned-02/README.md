# What did the morning buy?

18 December 2026 · [First sitting](../sol-unsigned-01/README.md) · [This desk](../flight/README.md#sol-and-the-three-later-reports) · [A sign change on Stein](../../notes/cuts.md)

Before either reader saw the evening proof, both had written down the two possibilities on Stein. Morning gives $x\le0$. Bob may still fall to two. If $x=0$ he stays at four. Both used the evening proof to eliminate the negative possibility and both kept the date of proof separate from the unknown date of the last revision.

## What the school taught

On the [earlier visit](../sol-unsigned-01/README.md), both witnesses came on one card and both readers used them together. Here the player required an answer to **Balance** before **Morning**, and to **Morning** before **Evening**. At Balance, [Sol III](raw/01/balance.md) asked for the absolute difference. [Sol IV](raw/02/balance.md) pointed out that comparing just one magnitude with the mark suffices. When we supplied one weak inequality each reader explained why it still fell short. These are two fresh readings. We cannot tell what either reader would have done on the old cards.

* **An old assumption to unlearn.** Arbitrarily narrow enclosures settled equality for the single path because the normalized reading was an integer. Both readers refused to transfer that property to the perturbed magnitude. Both gave shrinking histories compatible at each finite stage with a nonzero displacement. The histories concern the meter's promises. They supply no additional curves.
* **Something worth learning.** Both volunteered on Tuesday that a proof of $a\le b$ on that curve would suffice. We removed the hints on **Every** about missed meetings. Both still challenged the promise of termination. Sol IV supplied a jump past equality. Both readers singled out the unequal Friday ending as worth keeping.
* **Something we could omit.** Sol IV pointed out that **Heights** needs the auxiliary-prime identity and the value at zero. The assertion that the lift at five still holds for entire functions invites a question about scaling that this calculation never uses. We removed it from the card. The [proof with both changes of height](../../notes/unsigned.md#make-the-reports-out-of-weighted-paths) stays available.

## What the school left unclear

Both readers queried the scope of integrality. [Sol IV](raw/02/meter.md) raised it on the card itself and [Sol III](return/01-before.md) in the first review. The table on **Paths** showed three numerators, while **Meter** covered an arbitrary unit numerator. An interval of radius $1/8$ around zero isolates one integer. The same interval would allow, for instance, $1/16$ if all one knew was a real displacement. The quantifier matters.

The [Stein calculation](../../notes/charles.md#computing-the-integers) and [53771 calculation](../../notes/row.md) cover every unit numerator at the stated denominators. The amended [Paths](../../onboarding/unsigned.md#paths) says this, and [Heights](../../onboarding/unsigned.md#heights) identifies the new reading explicitly. These two edits followed the sitting. Neither was tried on another fresh reader. We kept the two path computations for now. Sol III suggested working one in advance, but doing so would also tell readers when to count a predecessor five times.

## What led to a new calculation

The readers took the [saved question](../../onboarding/first-witness.md) separately. Without the list of paths, both wrote the sum over units as a Fourier series restricted to multiples of five. Both noticed that pointwise nonpositivity is too much to ask and asked about $a_5$. The leading surviving coefficient is $-5a_5=20$. This failure was [already known](../../notes/balance.md#a-failed-way-to-supply-the-lower-bounds). The readers had not seen that note.

Once they had saved their attempts we supplied the paths, the coefficient, reflection and zero total mass. We asked Sol III to remove the filter, and Sol IV to try cuts using the zero mass. Both reached the same necessary condition. **If the first witness holds, the integral above some cut must be negative.** This convergence followed explicit suggestions to try shorter pieces. The first run found such a cut on Stein and none among the samples on 53771. Sol III asked whether the distinction persists between cuts and suggested checking derivatives. Our [interval proof](../../notes/cuts.md) gives exactly one change of sign for both tails on Stein and strict positivity on 53771 above the center.

Two cautions from the readers are worth teaching.

1. Sol III saw that the separate lifted contributions in units of $K$ have absolute values adding to 96 on Stein and 16 on 53771. We asked whether that distinction survives regrouping. Pair one copy of path 1 with path 2 and the other with path 7. The two symbol sums become $(6,2)$ on **both** curves. The clerk who gets those two totals loses the distinction.
2. Sol IV reduced the weighted area of the unit tail to twenty times the base area. Fixing the sole crossing of an odd tail still permits all three signs of the weighted integral. The [Gaussian example](../../notes/cuts.md#keep-the-crossing-move-the-area) shows exactly what can vary. It is a control on an inference about functions.

The [two optional exercises](../../onboarding/after-witness.md) ask future readers to discover those limitations. We still need an arithmetic comparison of the two areas on Stein.

## Read or resume

Seat | Tuesday | Fourteen cards | Before notes | Attempt | With paths | With samples
---|---|---|---|---|---|---
Sol III · `sol_iii` | [01](first/01.md) | [01](full/01.md) | [01](return/01-before.md) | [01](return/01-attempt.md) | [01](return/01-paths.md) | [01](return/01-last.md)
Sol IV · `sol_iv` | [02](first/02.md) | [02](full/02.md) | [02](return/02-before.md) | [02](return/02-attempt.md) | [02](return/02-paths.md) | [02](return/02-last.md)

The [invitation](raw/log.md) and [plan](raw/plan.json) identify the preparation at `5ed6ecf`. The [28 replies](raw/times.csv), [opening review](first/marks.csv) and first comments were preserved in `32edcad` before giving the saved question. A fresh reviewer saw only the two Tuesday sheets. The facilitator wrote the [full review](full/marks.csv) with both seats known and the later replies available. S indicates that the conclusion is supported under the premises recorded on that row. The last column preserves qualifications. There is no aggregate grade. The saved replies retain their original notation and spacing.

See [the first two requests](prompts.md), [the two later calls](returns.md) and [save times](return/record.csv). The arithmetic attempts and the list of cuts were frozen at `c9faf3b`. The responses to the samples and the question about all cuts were frozen at `a98b93e`. Both readers are available by the names above while their contexts persist. They have seen the samples. Neither saw the interval proof, the other's replies or the subsequent edits. If a context is lost, identify a reading of the saved materials as a reconstruction.

Use `work=$(mktemp -d)` followed by `python3 -B reports/flight/flight.py prepare "$work/run" --replay witness` for the exact fourteen cards with blank seats. Use `--unsigned --seats 2` for the amended packet. The [offline checks](../../experiments/test_sitting.py) reconstruct the two views and verify the dated replies.
