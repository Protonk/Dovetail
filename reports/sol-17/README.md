# Both reviewers said “same”

20 December 2026 · [The two deals](sitting.md) · [Play](../hints/README.md) · [Inputs](inputs.md) · [First counts](first-run.txt)

In the first book the opening at 263 reads 0. At the return, 1321 reads 0. Two reviewers have compared the original departure with a reference through 4. One worked at 47, the other at 233. Both say the departure agreed with their reference.

They even used the same reference.

| Departure offset | Reviewers' common reference offset | 47 | 233 | Opening | Last mark | Instruction |
|---|---|---|---|---:|---:|:---:|
| 0 | 0 | same | same | 0 | 0 | R |
| 15 | 13 | same | same | 0 | 0 | T |

The game keeps its own references fixed. In the second account the reviewers used the **negative** of the first account's reference. The readers of the reviews get only the two comparisons. How could we tell which account we were reading?

## What the players kept

[Elm](first/elm.md) began with departure hints and used offset 6 to play the whole word. The author's offset was 12. [Ash](first/ash.md) had return hints and caught the second instruction by comparing the first two hints. In the second deal [Elm](second/elm.md) and [Ash](second/ash.md) exchanged rules. Both found offset 4 compatible with a series written from 7.

There were sixteen early calls. The readers claimed ambiguity on all ten occasions when both returns were still possible, and named the instruction on the other six. All sixteen last calls were forced and correct. The [saved calls](raw) give the individual witnesses and dates. These were two readers with the instrument in hand.

Both could put their rival histories back on the actual rows of [the exchange](../../paper/which-ten.md#exchange-the-two-rows). Projection to the test through 8 gives $b,a,b$ in either account. The first difficulty they reported concerned the earlier reviews. A comparison at 47 may have used an ordinate even though the game can be played with abscissae alone.

## Which question did the reviews answer?

In [the chapter's two reviews](../../teaching/hints.md#two-reviews), the reviewers see the departure and the return **of one book** at 1321. When both compare with the same reference, disagreement identifies T directly. A common change of reference flips both bits or neither.

In [the extra card](../hints/return.md) the reviewers see the **same departure** at different primes. They do their work before any of the books. They cannot know a future instruction.

Write $w=(a,b,c,d)$ in the $P_1,P_2,P_3,P_4$ basis on the twist by 118081. Add in $\mathbb F_2$. The common step leaves the offset alone. Write $e=0$ for R and $e=1$ for T. This decision adds $eP_2$ to the offset. At the disputed book let $s$ be its opening mark at 263 and $r$ its return mark at 1321. Then
$$
s=a+b+c+d,\qquad r=a+b+e+d,\qquad e=s+r+c.
$$
Here $b$ is the current coefficient. The other three have never changed.

With the game's reference the old reviews give $a$ and $a+c$. Their disagreement gives $c$. We can forget which review came from which prime. We can also forget all earlier solutions once we have today's opening. Either review in isolation fails. Keep only 47 and try replacing offset 0 by 6. Keep only 233 and try 5 instead. In either case use the same past word and exchange just the disputed R and T. The remaining marks agree. Both [Ash](arithmetic/ash.md) and [Elm](arithmetic/elm.md) gave these controls.

## Can one prime do it?

[Elm's calculation](after/elm.md) returns to 13. There the row is $0010$. In fact the paper already gives [the sum of the two rows](../../paper/which-ten.md#which-difference-reaches-16). On this twist we can recognize the same bit by substituting $P_2$ into [the higher Selmer pairing in §11](../../paper/which-ten.md#what-does-19-decide).
$$
\lambda_{47}(w)+\lambda_{233}(w)=\lambda_{13}(w)=c=B_2(P_2,w).
$$
Here $P_2$ labels a class in $W$. The equality uses the computed form $B_2(x,y)=x_2y_3+x_3y_2$. The bit survives every decision since $B_2(P_2,P_2)=0$. Adding any rational class also preserves it, since the rational plane is the radical. Neither fact asserts that every rational translation preserves every mark.

Take full local replies at 13. In the cyclic group of order eight write $D=(10,3)$. Then $2D=(3,-2)$ and $4D=(4,0)$. A reference lift of $L$ through 4 has local representative $kD$ for odd $k$. The departure differs by $2cD$ modulo quadruples. Double the two representatives and record whether the points differ.

| Operation on the pair | What remains at 13 |
|---|---|
| Project from 4 to 2 | Both give the same class modulo doubles |
| Compare the doubled representatives through 4 | The two possibilities are $(3,2)$ and $(3,-2)$ |
| Include from 4 to 8 | Those same full points are the local replies |
| Include from 4 to 16 | Both give $(4,0)$ |
| Include from 4 to 32 | Both give $O$ |

The abscissa of the doubled representative is always 3. We have to keep the relative sign. The operation down the bottom three rows is inclusion. The lifts of $L$ through 4 have no continuation through 8 under projection, since $L$ is outside $W_3$.

At 47 and 233 the old difference $2N$ becomes $8N$ modulo $16G_p$. Both groups have 2-primary exponent at most 8, so even the full later local cosets lose the comparison. Recovering a parent from the full global class is a different operation.

## Whose reference?

[Ash](after/ash.md) kept the game fixed and changed just the reviewers' origins. Shift their reference lifts by $j(u)$ and $j(v)$ respectively. The archived bits are now
$$
A=a+u_1,\qquad B=a+c+v_1+v_3.
$$
Thus the instruction bit is
$$
e=s+r+A+B+q,\qquad q=u_1+v_1+v_3.
$$
For fixed printed marks the answer is determined exactly when the remaining information determines $q$. The two reference identities can be discarded if the correction survives. With a common shift $u=v$, it is just $q=u_3$. A common rational shift costs nothing.

Return to the two accounts above. If $X$ is the reference through 4 then $2X=j(L)$, so $-X=X+j(L)$. In the second account the departure offset is $P_2+L$ and the common reference shift is $L$. Their difference is $P_2$, invisible at both review primes. But $L_3=1$. The correction changes. After T the second account reaches offset $L$, the negative of the first return through 16. Even all abscissae at the return agree. The counterexample in [the chapter](../../teaching/hints.md#could-we-have-tried-more-primes) survives two extra eyewitnesses if we let them forget this sign.

Elm's test can answer Ash's question. Compare the **reviewers' shared reference** with the **game's reference** at 13, while the two ordinates are still available. Disagreement gives $u_3=q$. Compare the **departure** with the game's reference instead and you get $c$ directly. In the first experiment we can use the reviews. In the second we can dispense with them.

## When does a local difference disappear?

Elm asked about noncyclic groups. For an abelian group $G$, the original difference $2N$ through 4 becomes $2^{n-1}N$ modulo $2^nG$ for $n\ge2$. It disappears precisely when
$$
N\in 2G+G[2^{n-1}].
$$
Indeed $2^{n-1}N=2^nM$ exactly when $2^{n-1}(N-2M)=0$. In a finite group, each cyclic factor of order $2^s$ retains its parity test through $2^n$ exactly while $n\le s$. In $C_4\times C_8$ try $(1,0)$ and $(0,1)$. At 8 only the second difference survives. The group exponent alone cannot date the loss of an individual comparison.

## Replay

~~~sh
python3 -B experiments/old_reviews.py
python3 -B -m unittest discover -s experiments -p test_old_reviews.py -v
~~~

The [program](../../experiments/old_reviews.py) uses the cubic and the game's class operations. The [checks](../../experiments/test_old_reviews.py) include all 256 pairs of reviewer shifts, all local representatives at 13, both return choices and the saved calls. The global descent and the local comparison rule are inputs from the paper.
