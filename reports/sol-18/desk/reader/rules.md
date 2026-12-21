# Which return?

Keep every page. Someone who read the preceding book may be able to beat you.

An author hides a starting place. You take a step together. The author brings you back by one of two instructions, **R** or **T**. Can you tell which before the author shows the last mark? The return is the departure for the next book.

## Take a turn

1. The author announces one rule for the series. All sixteen starts and every word of return instructions are allowed. Each book is written before you see its opening. Your answer cannot change it.
2. Read the opening mark at 263 and any hint. Make your **early** call.
3. Read the last mark. Make your **last** call.
4. The author names the instruction even if neither of you could recover it from the printed marks. Keep the solution too.

You catch the author early by naming the only instruction consistent with the pages so far. The last call tests whether the author gave you enough to finish. Submit `R` or `T` for a deduction. Submit `?` to claim that **both** still fit. You can also say `guess-R`, `guess-T` or `pass`. A guess can be right. You need never tell the author how you play.

## Your instrument

The starting place is labelled by four bits $(a,b,c,d)$, written as the number $a+2b+4c+8d$. Add bits modulo two. The common step keeps the label. On the way back R keeps it and T changes just $b$. For instance, starting at 5 and taking T brings you back at 7. Either instruction remains available at every return.

Use the label **at the visit**. At an even visit, departure or return, three marks are available to the author. At the intervening odd visit there is a fourth.

| Where | Mark | Calculate |
|---|---|---|
| Even | 613 | $a+d$ |
| Even | 1193 | $c+d$ |
| Even | 1321 | $a+b+d$ |
| Odd | 263 | $a+b+c+d$ |

The opening is the odd visit just after departure. The usual last mark is 263 one step **after** the return. This is also the next opening. The author can announce beforehand that from a specified book onward the last mark will instead be 1321 **at** the return. Then there is no look ahead. Only printed marks enter your record.

A mark compares two readings on the same curve. Zero means they agree. One means they differ. Use the same references throughout.

## Which hint?

| Printed rule | What the author gives you before the early call |
|---|---|
| `none` | Nothing extra |
| `departure` | 1321 at departure |
| `return` | 1321 at return |
| `both` | 1321 at departure and at return, in that order |
| `once` | 1321 at the first departure, then nothing extra |
| `three` | 613 at the first departure, 1193 at the second, 1321 at the third, then nothing extra |

The schedule cannot give the last mark as a hint on the same visit. Timing, names and order carry no private signals.

Try a rival history with [reader.py](reader.py). Give it a possible starting number and one letter per return. The first row is your proposed departure. Each row shows the three even marks and what **would** be seen one step later. Compare only the columns the author has actually printed. The program has no access to the author's choices.

~~~sh
python3 -B reader.py 5 T
~~~
