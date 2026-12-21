# Two students examine the author

21 December 2026 · [Predictions](../../paper/depth-inputs.md) · [First count](../../paper/depth-first.txt)

Tess and Rowan each had a fresh Sol conversation ($\text{gpt-6.2-sol}$), a separate desk and one page. The two pages were drafted before the connecting argument. Each reader was asked to work from the supplied material, report missing assumptions or skills, and make a prediction the other could test. Each saved their public account before seeing the other page. No reader had the repository or this conversation as an assigned source. These are two readings under instructions, with no inference about the abilities of human readers.

| In the order dealt | Tess | Rowan |
|---|---|---|
| First page | [Two sheets](drawing/page.md) and the [drawing](drawing/two-squares.png) | [Keep the date](numbers/page.md) and [the original program](numbers/depth.py) |
| First reading | [Net steps and a word](drawing/reply-1.md) | [Two indispensable receipts](numbers/reply-1.md) |
| Second page | Rowan’s page, without the program | Tess’s page and drawing |
| Cross-check and examination | [Raise the bound on the index](drawing/reply-2.md) | [Take one row away](numbers/reply-2.md) |
| Author's answer | [Two slips](drawing/author.md) | [A counter](numbers/author.md) |
| Reader's test | [Same index, different dates](drawing/reply-3.md) | [All six placements](numbers/reply-3.md) |

Tess was asked to check by hand whether keeping just 2 and 7 forced date 8 and left orders 16, 144 and 400. Rowan was asked to check the seven moves $bAbAbAb$ and the claim that they reach the nearest point due east while staying within three rows on either side. Each then set one oral question on either page and withheld their test until the author answered. Each received only their own answer file before testing it.

## Changes to the two pages

Both students had to decide what counted as a visit. We now number completed moves from the initial visit zero. A distance comparison uses one word on both sheets. Rowan asked for a finite bound before running the program. Repeated division by two replaces the [bit operation](numbers/depth.py) in the [reader's copy](../../experiments/depth.py).

The original thin strip had no legal first step. Rowan’s strip admits one, the reverse of $B$. Their question led to the rule for any six consecutive lines. The two slips with $I=9$ in response to Tess show why improving an upper bound can change which local calculations the reader can omit. Each student tested a claim that went beyond their original question.

## Returning with the curve

Tess received [the original §§3, 4 and 7](drawing/points.md). We gave the inner product interpretation and height intervals and asked her to check what transferred from the first page, including the calculations at 43. [Her reply](drawing/reply-4.md) includes the four slopes and separates independence from generation. We replaced “full grid” with two questions in [§4](../../paper/how-deep.md#4-let-a-prime-tell-the-sheets-apart). The seven-step strip on the curve refers to a bound on the coefficient of $T$. It is not a strip of width six measured with the canonical height.

Rowan received [the original §§10–14](numbers/bridge.md) with the local data, ranks and numerical bounds given. We asked what information would defeat the exercise. [Their reply](numbers/reply-4.md) identifies a leak even if the line for $K,T$ were covered. The index of $K,4T$ gives away the old index on division by four. The [revised question](../../paper/how-deep.md#13-how-deep) hands over only §14. The curve argument proves sufficiency. Necessity concerns the slips a recipient must allow from just those facts.

Neither student saw the other's solution, the completed paper or this account during the visit. To continue, give the next reader the [drawing](../../paper/how-deep.md) or [the numerical rules](../../paper/how-deep.md#14-keep-the-date) without these answers. [Replay the two examinations](../../experiments/test_depth.py).

## One more test

Keep the receipts 2, 3 and 5. The only possible indices are 1 and 7. At $I=7$ the numerator of the square root at ratio 16 is 28. Try the nearest other even numerators, 26 and 30. The changes in ratio are $108/49$ down and $116/49$ up. Both change the date. At $I=1$ the next alternatives are farther away. Thus a closed interval centred at 16 first admits a wrong date at radius $108/49$. Even the single value 16 cannot replace receipt 2 if the index could be 2.

In our own first check of the [tighter bounds](../one/bounds.md) we expected the slip with numerator 30 and index 7 to be excluded. Exact division retained it. Nine of eleven rows remain, as in Rowan's check of the printed interval. The two discarded slips have index 6.
