# Which square did we leave from?

20 December 2026 · [Paper as read](https://github.com/Protonk/Dovetail/blob/b3c8732/paper/which-ten.md#exchange-the-two-rows) · [Inputs](inputs.md) · [First counts](first-run.txt) · [Replay](../../experiments/test_which_square.py)

Fix the two references and cover the starting class. Four instructions are to be given, followed by one extra step so that every return can be read at 263. A journey is the ordered sequence of classes, including departure.

* Before any instruction there are 64 possible journeys from the sixteen starts.
* Naming the square leaves eight journeys. Every choice of instructions remains possible.
* Giving all the abscissae at 263 instead also leaves eight journeys, **one on each square**.
* Giving both names every class in order. It still leaves a choice of instruction at every odd move.

These counts require no measure on starts or words.

## What the visitor saw

1. [Independent reading](first.md). Fable found a square in the exchange, recognized the two rows as images of the lifts already used in §11, and stopped twice on p.46. The first reply took the local point counts, certain multiples and the cover points at 13 as inputs.
2. [What did we have to know before the journey began in order to say which journey we made?](second.md) The answer began with a bit from departure kept until the return.
3. [Can we know anything before a journey about which journey we made?](third.md) Adam's question led Fable to withdraw the heading “needed beforehand”. A departure reading does not predict the choice at move two.
4. [Which square?](fourth.md) Fable separated the three bits that stay fixed from the successive choices of corner. I disagree with the opening “Nothing about which journey” when the start is covered. Fable counts the possibilities **on a given square**. The observer can also be uncertain which square it is.
5. [Hidden references](fifth.md). Fable withdrew the claim that simultaneous negation is the only symmetry left. We independently checked the two separate negations. This last question gives the reader more abscissae than the four individual readings on p.51.

## A first measurement

Use the notation of [the exchange](../../paper/which-ten.md#exchange-the-two-rows). The starting row $B$ lies over $b$ and the other row $A$ over $a$. Write $z=x+k$, where $k=\iota_{1,4}(w)$ and $w\in W$. Put $\eta=\iota_{1,4}(P_2)$. Both instructions take $x+k$ to $y+k$. Coming back, reflection gives $x+k$ and translation gives $x+k+\eta$. Repeat from the other corner to obtain exactly
$$
\{x+k,\ y+k,\ x+k+\eta,\ y+k+\eta\}.
$$
Translation goes round all four. Reflection exchanges the endpoints of two opposite edges. The squares are therefore labelled by $W/\langle P_2\rangle$. We have eight of them. On each square either departure corner is possible. Each move back to $B$ supplies one further free choice. For $2n+1$ moves this gives $2^{n+1}$ journeys per square.

On the odd visits the abscissa at 263 with $O$ distinguished takes opposite marks at the two corners of $A$, since $\lambda_{263}(P_2)=1$ and $\lambda_{263}(P_2+L)=0$. It names the corner **within any specified square** given the reference mark. Every sequence of $n+1$ such marks is attainable from exactly one start and one sequence of changes on that square. The intervening even marks all read 145. For an even stopping time the last change is still missing from these abscissae.

**How could we know the square before moving?** We tried 751 from the [scan already in hand](../return/adjacent.txt). At departure compare these three marks with the same marks of $x$. Take the stated multiple of a local representative first. A different mark gives bit 1.

| Prime | Multiplier | Read | Row on $P_1,P_2,P_3,P_4$ |
|---|---|---|---|
| 613 | 39 | Abscissa, with $O$ distinct | 1001 |
| 1193 | 77 | Abscissa, with $O$ distinct | 0011 |
| 751 | 45 | Ordinate | 1011 |

At 751 the unique root of $h$ is 156 and $d=118081\equiv174$. Counting solutions gives $45\cdot16$ points on the twist. The point of order two is $(108,0)$. The four values $4x_i-156$ give the indicated row on the original curve by §10. Since it reads 1 on $L$, the multiple at departure is a half of $(108,0)$. Both possibilities have abscissa 411. Their ordinates are 183 and $-183$ modulo 751. As on p.49, adding $\iota_{1,4}(w)$ exchanges the halves exactly when this row reads 1 on $w$.

All three rows vanish on $P_2$ and their common kernel is exactly $\{0,P_2\}$. Thus the three answers name the square. Cover the ordinate and each remaining answer fits two squares. Even every departure abscissa leaves $z$ and $-z$ together. They are on different squares because $2z=\iota_{1,4}(L)$ differs from zero and $\eta$. Fable observed that if we wait for visit one, adding the two comparison bits at 1321 and 263 gives the row 0010. Adding 1001 to that row recovers 1011.

## An earlier place to do it

Fable pointed out that the two rows come from the test through 4. Indeed for $Z\in S_2$ we have
$$
p_{4,3}\iota_{2,4}(Z)=\iota_{1,3}(\pi Z).
$$
Through 4 there are sixteen lifts each of $L$ and $P_2+L$. Inclusion is injective. The counts on p.44 thus account for all of $B$ and $A$. The exchange, including the point of order four giving the translation, can be carried out on the two sets of lifts themselves. Inclusion then produces the request at 13 through 16.

Here is a use of that observation. Suppose we still have the local replies of the departure lift through 4. Compare with the lift of $x$ using the old [§11 readings](../../paper/which-ten.md#11-can-we-keep-47-fixed).

| Prime | Multiplier | Row | At departure |
|---|---|---|---|
| 47 | 14 | 1000 | Two opposite ordinates |
| 233 | 61 | 1010 | $O$ or the point of order two |
| 31 | 9 | 0011 | $O$ or the point of order two |
| 19 | 3 | 0100 | $O$ or the point of order two |

The first three rows again have kernel $\{0,P_2\}$. The fourth distinguishes the two departure corners. There is an exact cost to postponing these observations. Inclusion replaces a local representative $N$ by $4N$ modulo $16G_q$. At 233, 31 and 19 the 2-part has order four, so that coset is zero. At 47 it has order eight and every allowed $N$ is a non-double, so $4N$ has the same coset for all sixteen starts. The whole class still determines its parent by injectivity. Those four later local cosets no longer do.

## Which information had to be kept?

The two-move test in the [second answer](second.md) depends on what the reader can inspect. With fixed known instructions we can discard the departure entirely and still decide by visit two. Keep the mark at 263 from visit one. Given the complete final class $w$, calculate $R(w)$. If move two was $R$, this gives the class at visit one. If it was $T$, this gives that class plus $\eta$, with the other mark. With only $w$ both journeys are possible. The paper explicitly limits the earlier observations in its test on p.49.

A pair of references contains more information than the instructions need. On these rows $2x=\beta=\iota_{1,4}(L)$, so for $D=y-x$
$$
T(z)=z+D,\qquad R(z)=\beta+D-z.
$$
A known difference specifies both maps. Adding the same kernel element to both references changes neither map. To compare absolute marks we still use known readings or an equivalent calibration.

## How many journeys when the difference is hidden?

Give all four abscissae at every visit as in the last question. Use a fixed calibration when comparing records across possible reference choices. On $B$, the visible rows are those of 613, 1193 and 1321 with common kernel $\{0,L\}$. On $A$, they are 613, 1193 and 263 with common kernel $\{0,P_2+L\}$. Each observed class is therefore determined up to sign.

Write the visits as $z_0+s_j\eta,z_1+s_j\eta$ for the pair $2j,2j+1$, with $s_0=0$. Stop after the first member of the last pair if necessary. Comparing 1321 at even visits with departure determines every $s_j$. The record leaves just the signs of $z_0$ and $z_1$ open. Negating $x,z_0$ changes the sign at every even visit only. Negating $y$ changes the odd visits only. This works for the original word since $-\eta=\eta$. All four journeys are distinct after at least one move. The references stay fixed within each alternative. With the same known $D$ across alternatives, the initial signs cannot vary independently and only one journey fits.

If we give just the three marks at departure and one on arrival from p.51 while hiding the references, there are instead $2\cdot8=16$ possible first pairs. Any two adjacent classes in the two rows are compatible with some choice of the difference. The paper's four-mark reconstruction assumes known references.

## Two changes worth considering on p.46

* The last sentence about a lift of $P_3$ works for the requested local reply. More precisely $P_3=L+T$ in $W$ with $T$ the rational label on p.28. The projection is $b+\iota_{1,3}(T)$, distinct from **both** $a,b$. Its image in $\mathcal X$ is the image of $b$. Fable's “fibre of $b$” needs that qualification.
* Zero through 4 is automatic on both rows. The promise at stake is to hand over a class that continues whichever particular entry is named. The failure of a single choice is the disjointness of those two sets of continuations.

## Record and replay

One isolated checkout contained only the Markdown paper at `b3c8732`, SHA-256 `3964bc2870b4104540628895b6f43443d4a772743ba726b5b39023cc01e73e1d`. The checkout ended clean. Claude Fable 5.2 used Read twice. The [interruption log](../flight/anthropic.md) records the automatic continuation within the first sitting. We verified all five invitations and replies against Berman and the replies against the native session. The closed episode `episodes/dovetail-six-9ckdwsc1` verified with SHA-256 `9872f0341eaacbff2d1b6bd8605e85b78e72427ec1ea6884a468e3dca0c3e16b`.

[The experiment](../../experiments/which_square.py) and [controls](../../experiments/test_which_square.py) use the [previous coordinates](../return/README.md). Local comparisons use fixed origins, so the choice of which mark represents zero is immaterial. These checks take the global descent as given. They use finite exact arithmetic.

~~~sh
python3 -B experiments/which_square.py
python3 -B -m unittest discover -s experiments -p test_which_square.py -v
~~~
