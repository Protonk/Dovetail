# Can I end the book here?

[Play first](../onboarding/README.md#which-return) · [Reader's card](../reports/hints/rules.md) · [Try your own history](../reports/hints/reader.py)

The first three solutions were T, R, T. You kept all four openings at 263.

| Book | Opening | Last mark at 263 | Solution |
|---|---:|---:|---|
| 1 | 0 | 1 | T |
| 2 | 1 | 1 | R |
| 3 | 1 | 0 | T |
| 4 | 0 | | |

For the fourth book I want to stop one visit earlier. I promised you this change before the series began. Here is the last mark.

**At the return, 1321 reads 0.**

Which instruction brought us back?

## Make a double

Number the sixteen starts from 0 to 15. Write the number as $a+2b+4c+8d$ with each letter zero or one. The common step keeps these four bits. R keeps them on the return. T changes $b$.

At 263 on the common step read $a+b+c+d$ modulo two. At 1321 on the return read $a+b+d$ on the returned label. Try these two accounts.

| Original start | After T | After R | After T | Fourth instruction | Return | 1321 |
|---:|---:|---:|---:|:---:|---:|---:|
| 0 | 2 | 2 | 0 | R | 0 | 0 |
| 15 | 13 | 13 | 15 | T | 13 | 0 |

Both give the printed openings. If we went one step farther, 263 would read 0 in the first case and 1 in the second.

~~~sh
python3 -B reports/hints/reader.py 0 TRTR
python3 -B reports/hints/reader.py 15 TRTT
~~~

What could I have told you in book one to make this ending work?

## Print one mark once

Print the **first departure** at 1321. Write R as 0 and T as 1. Every T changes the mark and every R keeps it. Add the solutions already printed to the first mark, modulo two. That gives the departure mark for today's book.

If I'd printed 0, you would have carried it through two changes and one stay. Back at 0. My last mark was 0, so the fourth instruction was R. If I'd printed 1, you could have convicted T instead.

No earlier solution and no departure mark restricts the author's next choice. Both instructions work from every departure. The author may now choose in advance **any book** in which to begin ending at the return. Either choice of instruction will be recoverable there. The reader has kept the right to use the hint indefinitely. The author has gained the option of dropping a visit.

Here is the exact test. Fix the archive before the decision. Suppose both decisions remain available at every compatible start. Call the current departure mark $r$ and the decision $e$. The last mark is $r+e$. If the archive determines $r$, subtract it. If the archive allows both values of $r$, either decision can produce either last mark. [`PublicHints.criterion`](../Dovetail/PublicHints.lean) proves both directions.

What if I go ahead with the inadequate ending anyway? Under our rules I must still tell you the solution. Keep the 1321 return mark. **That is the next departure mark.** The next ending works. In the [first run](../reports/hints/first-run.txt) all 32 records at the first switch in book four remained ambiguous. In book five every ending worked. A successful fifth book cannot repair the fourth.

## Two reviews

In one series print 1321 at departure as a hint in every book. In another print it at return. Keep the usual ending at 263 in both series.

The first book permits either instruction under either practice. In the first series every subsequent hint can be calculated from last time's hint and solution. In the second series subtract last time's hint from today's. You have the answer **before** the last mark, in every book from the second onward.

Suppose two reviewers of the very same first book each print one of these hints. Each has left both answers possible. Put their reviews together.

## How many fresh hints can I promise?

A hint is fresh if at least two values are possible with the entire archive and today's opening in hand. Demand that **every** possible value leave both decisions open. Fix the publication rule before the first book. It can use the original start, the decisions through today and all previous publications. It has no other private input. The complete hint includes any choice of which observation to print.

Fix the first opening. Exactly eight starts give it. Now insist on a series of reflections. After the first hint, both values we chose must still permit reflection. After either value we owe two fresh possibilities again, each permitting reflection. Continue down the tree. For $n$ books this gives at least $2^n$ hint histories on **the same word**. Each original start produces only one. Hence $2^n\le8$.

One lucky path can last longer. Single out one of the eight starts and say whether it was yours. If it wasn't, single out another next time. Seven questions can be fresh along one path. A yes to the very first question leaves just one start. The requirement that every answer still admit either decision then prevents any fresh second hint.

Try these three successive departure marks.

| Book | Prime | Mark on the current label |
|---|---:|---|
| 1 | 613 | $a+d$ |
| 2 | 1193 | $c+d$ |
| 3 | 1321 | $a+b+d$ |

The first two are unchanged by any return. Undo the first two decisions on the third mark. Call the restored readings $u,v,r$ and the original opening $t$. Add modulo two.

$$
b=r+u,\qquad c=t+r,\qquad d=v+c,\qquad a=u+d.
$$

Every triple gives a start for either opening and any prescribed decisions. Thus every shorter prefix can still be completed either way. The three hints exhaust the guarantee. [`capacity`](../Dovetail/PublicHints.lean) gives the bound for a general set of starts. [`fill`, `three` and `no_four`](../clients/Client/PublicHints.lean) give the construction and its limit on these four rows.

## Could we have tried more primes?

In [*Which Ten?*, §13](../paper/which-ten.md#exchange-the-two-rows), work on the twist by 118081. Take the sixteen classes above $b$ in the test through 16. Here $b$ names the entry through 8, separate from the second bit of a label. Every class we visit gives the requested local cosets at 5, 19 and 13. None continues that request through 32.

With fixed known references $x,y$, a visit has the form $x+k$ or $y+k$, where $k=\iota_{1,4}(w)$ and $w$ has coefficients $a,b,c,d$ on $P_1,P_2,P_3,P_4$. R is reflection and T translation. The common step takes $x+k$ to $y+k$. The returns are $x+k$ and $x+k+\eta$ with $\eta=\iota_{1,4}(P_2)$. The [four local rows](../paper/which-ten.md#must-i-uncover-a-class) are exactly those on the reader's card. Take multiples 39, 77, 81 and 15 at 613, 1193, 1321 and 263 respectively. Compare abscissae with the reference on that row, keeping $O$ distinct. A difference gives 1.

In the fourth book our two possible returns had labels 0 and 13. They are $x$ and $-x$.

Try this at any first switch with no preparation. Put $L=P_1+P_3+P_4$ and add
$$
\delta=\iota_{1,4}(P_2+L)
$$
to the original start. This changes all four bits. Use the same past decisions. The difference persists because $-\delta=\delta$. At every odd visit $v$ we have $2v=\delta$, so the other history visits $v+\delta=v-\delta=-v$. All earlier openings and ordinary last marks agree.

On the disputed return exchange R and T. The difference becomes $\delta+\eta=\iota_{1,4}(L)$. This is twice the returned class. Again the two possibilities are negatives.

**Any final reading of that class alone which agrees on negatives fails**, even if it takes every available abscissa. For local cosets, negation pairs the representatives and preserves their abscissae. The argument allows no extra sign from the choice of representative. It leaves the earlier even visits covered. At the very first one, the 1321 departure mark distinguishes our two accounts.

[`opposite`](../clients/Client/PublicHints.lean) checks the change of labels for arbitrary earlier words. The [arithmetic control](../experiments/test_hints.py) checks the two class operations for every pair of references and every start. The global descent and local identifications are inputs from the paper. The whole game stays in the test through 16. Playing another book adds no Selmer level.
