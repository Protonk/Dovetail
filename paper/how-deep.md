# How Deep?

*Two squares, a regulator and the first failed lift*

Adam (<adam@adampunk.com>)

## Abstract

Two travellers execute the same instructions. Every distance between visits on the first journey is repeated on the second. How close can each traveller stop directly east of home? The answers differ.

We give both sets of instructions to rational points on an elliptic curve. Using the rank calculation in *Which Ten?* we prove that two particular points generate the rational group on the twist by 118081. Then we withhold part of that proof. Assuming the Birch and Swinnerton-Dyer leading-coefficient formula, how much of it do we need to predict the first loss of classes in a sequence of descents? Two of four divisibility tests suffice. The numerical evidence still admits three group orders. We compare the prediction with a descent independent of the formula.

---

Take two sheets of graph paper. Mark a starting dot $O$ on each. East is to the right. North is up.

| | $A$ | $B$ |
|---|---|---|
| First sheet | 5 east | 5 north |
| Second sheet | 3 east, 4 north | 4 west, 3 north |

![The two squares. The dashed sides complete the journeys begun by the two arrows.](two-squares.svg){width=95%}

Use either arrow as often as you like. Take it from wherever you are. Write $a$ to go backwards along $A$ and $b$ to go backwards along $B$. Visit zero is $O$. Each completed arrow makes one more visit. Keep to one sheet for the whole journey.

**How close to home can you stop directly east of $O$?** Use as much paper as you need. I want the smallest positive distance on the east line.

Give a friend the same word on the other sheet. Try $ABAbA$. Measure from visit 2 to visit 5. Try any two visits. If I take away the graph paper and leave you the word and all these distances, how will you tell which sheet you used?

**How much paper did you need?** On the second sheet allow three rows of squares above the east line and three below. Can you reach the closest stop? Try two above and two below. Paste on as much paper to the right or left as you like.

<!-- page -->

## 1. Take one line away

On the first sheet take $A$. Every east coordinate is a multiple of five.

On the second try $bAbAbAb$.

![It takes seven horizontal grid lines to make this journey. Could a detour save one?](seven-lines.svg){width=94%}

Count $A$ as $+1$ and $a$ as $-1$ in a column headed $i$. Keep $j$ for $B,b$ in the same way. Our position is
$$
(x,y)=(3i-4j,4i+3j).
$$
To end on the east line we need $4i=-3j$. Since 3 does not divide 4, it must divide $i$. Write $i=3t$. Then $j=-4t$ and $x=25t$. We reached the closest possible stop.

**Rowan took away the top line.** There is room to make the first move. Perhaps we can make a long detour. Keep all the paper you like between heights $-3$ and 2.

Start a counter at zero. Add one for $A$ or $b$. Subtract one for $a$ or $B$. After any number of moves it reads $i-j$. Compare four times this reading with the height.
$$
y-4(i-j)=7j .
$$
At a stop directly east the counter reads $7t$ with $t>0$. It has to pass through six. At six the height must be 24 plus or minus some multiple of seven. The two nearest choices are 3 and $-4$. We lost them both.

Slide the strip up or down. The counter still has to visit $0,1,\ldots,6$. The corresponding heights leave seven different remainders on division by seven. Six consecutive lines never suffice.

**Will any seven do?** Keep seven consecutive lines including home. Go up four if you can. Otherwise go down three. These are $A$ and $b$. Exactly one fits at every step. After seven steps the height has the same remainder as at the start, so it is zero. Both moves go east. We took three of the first and four of the second.

~~~sh
python3 -B experiments/two_squares.py --strip -3 2
python3 -B experiments/two_squares.py --strip -1 5
~~~

<!-- page -->

## 2. What went with the paper?

In $ABAbA$ the last three moves give $(10,-5)$ on the first sheet and $(10,5)$ on the second. Each squared distance is 125.

Take any word. Start counting again at the earlier of any two visits. On the first sheet the square of the distance between them is $(5i)^2+(5j)^2$. On the second it is
$$
 (3i-4j)^2+(4i+3j)^2=25i^2+25j^2.
$$
The two cross terms have cancelled. This includes a visit to a place seen before. Trace one journey and turn the tracing until $A$ points along the other $A$. The whole drawing fits.

**What must we put back?** A single dot will do. Mark the place one unit east of home. From the tip of $A$ the squared distance to that dot is 16 on one sheet and $2^2+4^2=20$ on the other. Neither traveller can stop on that dot.

**Can we use a dot we can both visit?** Try $(25,0)$. One of us uses $AAAAA$ to put it there. The other uses $bAbAbAb$. From the tips of our first arrows the squared distances to this dot are $20^2=400$ and $22^2+4^2=500$. We had to agree that *different words* had put us in the same place. The list of distances for corresponding visits never asked for that comparison.

**Can you give me a different destination?** Name any dot $(x,y)$ on the original grid. How many copies of that displacement, laid end to end, will it take to get to a possible stop?

On the first sheet both coordinates must be multiples of five. On the second, solving for the counts gives
$$
 i=(3x+4y)/25,\qquad j=(-4x+3y)/25 .
$$
One divisibility test suffices. The second numerator is seven times the first minus $25(x+y)$. If you keep only the remainder of $3x+4y$ on division by 25, zero means you can stop there. For any other remainder, keep adding it until you get zero.

| Displacement to repeat | First sheet | Second sheet |
|---|---:|---:|
| $(1,0)$ | 5 | 25 |
| $(3,4)$ | 5 | 1 |
| $(3,-4)$ | 5 | 25 |

Changing the sign of one coordinate has just cost us 24 repetitions. Try your own two numbers.

~~~sh
python3 -B experiments/two_squares.py 3 -4
~~~

For any two independent integer arrows use [`Dovetail.Depth.reaches`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Depth.lean). It gives both divisibility tests, including the reverse implication.

<!-- page -->

## 3. Twenty-five answers each

Start me at a dot of your choosing. Which dots can I now visit?

On the first sheet the two remainders of your dot modulo five stay fixed. Every such pair occurs, and by taking steps of five I can reach every dot with those two remainders.

On the second sheet the one remainder modulo 25 stays fixed. Every value occurs since $3\cdot(-8)=1-25$. I can reach every dot with the same remainder. Apply the test of §2 to the difference of the two dots.

There are 25 possible sets of stops on each sheet. Within each set, the difference of any two dots is an allowed journey. Call such a set a **class**. Add classes by adding representative dots. Changing either representative adds an allowed journey, so this is well defined.

| | Class of a dot | Number of classes | Least multiplier sending every class to zero |
|---|---|---:|---:|
| First | $(x,y)\bmod 5$ | 25 | 5 |
| Second | $3x+4y\bmod25$ | 25 | 25 |

We have just computed two quotients of the same group of dots, $\mathbb Z^2$. They are $(\mathbb Z/5)^2$ and $\mathbb Z/25$. Their common size is the **index** of the allowed movements in the full grid. The last column is the **exponent** of the quotient. It answers a question about every possible departure, including ones we did not make.

**Did we need to know where east was to count?** Suppose our arrows are $(a,b),(c,d)$ with $ad-bc\ne0$. Interchange the arrows, reverse one, or add a multiple of one to the other. Each operation can be undone. We retain the same possible journeys and the same absolute determinant $|ad-bc|$.

Use division with remainder on the north coordinates until one is zero. Reverse arrows as needed to get $(u,0),(v,w)$ with $u,w>0$. First bring the north coordinate into $0,\ldots,w-1$ using the second arrow. Then bring the east coordinate into $0,\ldots,u-1$ using the first. Two different dots in this rectangle cannot differ by a journey. Their vertical difference would have to be zero, then so would their horizontal difference.

There are $uw=|ad-bc|$ classes. On both sheets the area of the square counted them exactly.

<!-- page -->

## 4. Let a prime tell the sheets apart

Use $K$ for one step east and $T$ for one step north. On the twist of [*Which Ten?*, §11](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#11-can-we-keep-47-fixed) they are rational points. Put $d=118081$. The equation and the points are
$$
\begin{aligned}
 Y'^2&=X'^3-3dX'^2-1264d^2X'+18496d^3,\\
 K&=(3073803620/247^2,\ 81934764268439308/247^3),\\
 T&=(726084106992/481^2,\ 178143960147476552/481^3).
\end{aligned}
$$
Use the group law. $O$ is the point at infinity. Adding $O$ changes nothing. To reverse a move, change the sign of its ordinate. Replace each grid dot $(x,y)$ by $xK+yT$. A word with counts $i,j$ on the second sheet therefore lands at $(3i-4j)K+(4i+3j)T$. Our two choices of arrows are
$$
 (5K,5T),\qquad (3K+4T,-4K+3T).
$$

**Try to recognize the pair.** A reduction at a good prime respects addition. In the following table you can take $K,T$ as given. Multiply each arrow by the indicated $m$ after reducing. Equivalently, form the arrows from $mK,mT$.

| Prime | $K$ | $T$ | $m$ | $mK$ | $mT$ |
|---:|---|---|---:|---|---|
| 5 | $(0,1)$ | $(2,2)$ | 1 | $(0,1)$ | $(2,2)$ |
| 43 | $(37,29)$ | $(18,25)$ | 8 | $(42,41)$ | $(25,4)$ |

In each row $U=mT$ has order five. At 5 we have $mK=2U$. Thus the second sheet gives $(6+4)U$ and $(-8+3)U$. Both arrows disappear. So do the arrows on the first sheet.

At 43 we have $mK=3U$. Now the same instructions give $13U$ and $-9U$. Which pair did we get back?

To check the table, put $f(X)=X^3-3dX^2-1264d^2X+18496d^3$. With two distinct abscissas use the slope of the chord. To double use $f'(X)/(2Y)$. A vertical line gives $O$. Otherwise for slope $l$ and first point $(X,Y)$ the sum has coordinates
$$
 Z=l^2+3d-X-X_2,\qquad l(X-Z)-Y .
$$
For instance, at 43, doubling $U$ gives $(42,2)=-mK$. Doubling again gives $-U$. So the second sheet returns exactly $(mK,mT)$ while the first gives $(O,O)$.

Can two different pairs of counts give the same rational point? Even if we can rule that out, we will still have to ask whether every rational point occurs.

<!-- page -->

## 5. How long is one step?

Take a smaller curve from [*Start at the Other End*, §7](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#7-a-curve-we-can-finish-twice).
$$
 C\colon y^2+y=x^3+x^2-2x,\qquad P=(0,0),\quad Q=(1,0).
$$
Write $1,1,-3,11$. For five successive entries $a,b,c,d,e$ require $ae=bd+3c^2$. The next entry is $11+27=38$. Go as far as ten entries.
$$
 1,\ 1,\ -3,\ 11,\ 38,\ 249,\ -2357,\ 8767,\ 496035,\ -3769372 .
$$

Square the entries. Compare them with the denominators in the bottom row.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $x(nP)$ | $0$ | $3$ | $-11/9$ | $114/121$ | $-2739/1444$ | $89566/62001$ |

For the additions on $C$, use $x_3=l^2-1-x_1-x_2$ and $y_3=l(x_1-x_3)-1-y_1$. The tangent has slope $(3x_1^2+2x_1-2)/(2y_1+1)$. We verified the comparison for [all ten terms](https://github.com/Protonk/Dovetail/blob/main/experiments/test_depth.py). That is as far as we shall use this recurrence.

**Read the third entry.** The denominator tells us that $3P$ reduces to $O$ at 3. Neither earlier point did. Thus every third visit comes home at 3. Once we know the order, we can continue the clock without the list.

**Read the second entry.** The denominator is one for both $P$ and $2P$. Did the point get bigger?

Write $x=u/v$ in lowest terms with $v>0$. Use both integers. Set
$$
 h_x=\log\max(|u|,v),\qquad h_x(O)=0,
$$
with natural logarithms. For $P,2P,4P$ we read $0,\log3,\log121$. This ruler gives $P$ the same size as $O$. Suppose I want a squared length $H$ with $H(2P)=4H(P)$. Measure farther along, then divide back.
$$
 H(P)=\lim_{j\to\infty}4^{-j}h_x(2^jP).
$$
For $4P$ our estimate of $H(P)$ is already $(\log121)/16$. How much of the movement in that estimate have we still to see?

<!-- page -->

## 6. How many points fit?

Here we use [the canonical height theorem, Stein, p.4](https://wstein.org/books/bsd/bsd.pdf#page=10). The limit exists. It is zero exactly on points of finite order, called torsion points. After identifying points differing by torsion, we have a positive definite squared length. Its inner product is
$$
 \langle R,S\rangle=\tfrac12\big(H(R+S)-H(R)-H(S)\big).
$$
Use precisely this normalization. Along $nP$ we have $H(nP)=n^2H(P)$. Add the outside readings on three consecutive visits and subtract twice the middle. Every time we get $2H(P)$. The additive instrument on [the first walk of *Start at the Other End*](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#1-a-number-on-each-point) gave zero.

**Suppose I can only count.** On a rational elliptic curve let $N(B)$ count the rational points with $H\le B$, including $O$. In our ordinary grid take $B=25$. All the dots with both coordinates at most 3 in absolute value fit. Every dot that fits has both coordinates at most 5 in absolute value. This puts the count between $7^2$ and $11^2$.

![Of the 81 dots within five units of home, each traveller can reach five.](five-steps.svg){width=78%}

Keep the argument and change the ruler. By [Mordell’s theorem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=1) we have a finite torsion group of size $t$ and a free group with a basis of $r$ points. In those coordinates write $M$ for the largest absolute coordinate. For $r>0$ take the minimum $c$ and maximum $C$ of the real quadratic form $H$ on $M=1$. This surface is compact and $c>0$. Scaling gives
$$
 c M^2\le H\le C M^2.
$$
Each integer vector stands for $t$ points. Thus
$$
 t(2\lfloor\sqrt{B/C}\rfloor+1)^r\le N(B)
 \le t(2\lfloor\sqrt{B/c}\rfloor+1)^r .
$$
Take logs and divide by $\log B$. Both bounds tend to $r/2$. For $r=0$ the count is constant. Consequently the rank question of Birch and Swinnerton-Dyer asks, on every elliptic curve $E$ over the rationals, whether
$$
 2\lim_{B\to\infty}\frac{\log N(B)}{\log B}
 =\operatorname{ord}_{s=1}L(E,s).
$$

The two sheets give equal counts at every radius, by §2. Each count still grows with exponent one. How much grid could we miss and still give the right answer?

<!-- page -->

## 7. Lay the tracing down again

The two arrows on a sheet are perpendicular for the ordinary grid ruler. Are they perpendicular for the height ruler?

Put $p=H(K)$, $r=H(T)$, $z=H(K+T)$ and $q=(z-p-r)/2$. The squared length of $iK+jT$ is $p i^2+2qij+rj^2$. The next page gives the error bound used in this [calculation](https://github.com/Protonk/Dovetail/blob/main/reports/fable-07/enclosures.txt).

| Point | Lower squared length | Upper squared length |
|---|---:|---:|
| $K$ | 24.789799 | 24.805425 |
| $T$ | 25.225112 | 25.240738 |
| $K+T$ | 44.386796 | 44.402422 |

Even the upper endpoint for $z$ is less than the sum of the two lower endpoints for $p,r$. The angle between $K$ and $T$ is obtuse. On the second sheet the inner product is $12(r-p)-7q>0$. The angle is acute.

**Give me just the first move $A$.** The two squared lengths are
$$
 25p>619,\qquad 9p+24q+16r=12z-3p+4r<560.
$$
On the first page I let you have all the distances. Now one will do.

**Can we still use the areas?** Drop a perpendicular from the tip of $T$ to the line of $K$. Its squared length is $r-q^2/p$. Multiplying by $p$ gives the squared area
$$
 D=pr-q^2 .
$$
Changing the two arrows by the columns $(a,b),(c,d)$ of an integer matrix multiplies area by $|ad-bc|$ and hence $D$ by $(ad-bc)^2$. Expand the three inner products to verify this. See [`Dovetail.Depth.area`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Depth.lean). Both of our pairs give $625D$.

For $K,T$ themselves the enclosures give $617<D<619$. In particular no nontrivial integer combination is torsion. Thus $iK+jT$ determines both counts. Our seven moves reach $25K$, staying between $-3$ and 3 in the coefficient of $T$. Both pairs have index 25 in *this grid*.

**Is there more paper between the lines?** If $K,T$ have index $I$ in the whole free group of rank two, the squared area on a basis is $D/I^2$. This last quantity is the **regulator**. Before calling $D$ the regulator we owe the reader $I=1$.

<!-- page -->

## 8. A bound we can take to another curve

Here is a check on the three numbers in §7. The equation on the first page of [*Which Ten?*](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md) is
$$
 y^2+xy=x^3-x^2-79x+289.
$$
On the twist of §4 set $x=X'/(4d)$ and $2y+x=Y'/(4d\sqrt d)$. These satisfy the last equation. The ordinate can be irrational. Doubling uses only $x$. Write $x=u/v$. Substituting the tangent slope $(3x^2-2x-79-y)/(2y+x)$ gives the new abscissa $F/G$ with
$$
\begin{aligned}
 F&=u^4+158u^2v^2-2312uv^3+7108v^4,\\
 G&=4u^3v-3u^2v^2-316uv^3+1156v^4 .
\end{aligned}
$$
**What could cancellation cost?** Form the eight products of $F,G$ with $u^3,u^2v,uv^2,v^3$. Two integer combinations give $R u^7$ and $R v^7$ with $R=468892$. The [two rows and their check](https://github.com/Protonk/Dovetail/blob/main/reports/third-direction/calculation.md#a-bound-valid-at-every-step) give a bound $C=12364186100$ on the absolute coefficient sums of either row and either quartic.

Put $M=\max(|u|,|v|)$, $J=\max(|F|,|G|)$. For primitive input, the cancelling divisor $g=\gcd(F,G)$ divides $R$. Use whichever of the two identities has larger right side.
$$
 R M^7\le C M^3J,\qquad M^4/C\le J/g\le C M^4.
$$
These inequalities hold for **every** primitive pair. No rational ordinate was used. Thus the same bound transfers to the twist. Scaling $X'$ by the fixed $1/(4d)$ changes $h_x$ by a bounded amount, which disappears in the limit.

Taking logs gives $|h_x(2P)-4h_x(P)|\le\log C<24$. Divide each successive difference by the corresponding power of four. After $j$ doublings the omitted tail has absolute value at most
$$
 24\sum_{i=j+1}^\infty 4^{-i}=\frac8{4^j}.
$$
For §7 we took five doublings, keeping both ends of the interval. On the curve of §5 the quartics in descending powers of $u$ have coefficients $(1,0,4,-2,3)$ and $(0,4,4,-8,1)$. The same calculation gives $R=389$, $C=1728$ and tail at most $8/(3\cdot4^j)$.

<!-- page -->

## 9. How close could the next point be?

Here is what we need from the earlier papers. The group on each of our two curves has rank two. For $C$ see the [reductions and cubic field bound](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#7-a-curve-we-can-finish-twice). For $d=118081$ see the [descent](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-does-19-decide). Both calculations are independent of the leading-coefficient formula. We shall have an occasion to cover up the second one.

Suppose every point other than $O$ has squared length at least $m>0$. This excludes torsion. It also puts a ceiling on $I$.

Take a shortest nonzero vector in the full lattice. It cannot be a multiple by an integer greater than one, so its two coordinates in any basis are coprime. Bézout's identity gives a second column making determinant one. We have a basis. Subtract copies of the first vector from the second until the projection of the second onto the first has length at most half the first length.

The second vector is at least as long as the first. By Pythagoras its perpendicular component has squared length at least three quarters of the first squared length. Thus
$$
 \frac{D}{I^2}\ge\frac34 m^2,\qquad I^2\le\frac{4D}{3m^2}.
$$

**Where do we get $m$?** On $C$, if $H\le1/4$ then §8 at $j=0$ gives $h_x\le1/4+8/3<3$. Try numerators of absolute value at most 20 and denominators from 1 to 20. Since $(2y+1)^2=4x^3+4x^2-8x+1$, keep only the rational squares on the right. This leaves
$$
 -2,\ -11/9,\ -1,\ -3/4,\ 0,\ 1/16,\ 1/9,\ 1,\ 10/9,\ 5/4,\ 3,\ 4,\ 6 .
$$
[Three doublings](https://github.com/Protonk/Dovetail/blob/main/experiments/third_road.py) on each put every lower endpoint above $1/4$. Six doublings on $P,Q,P+Q$ give $0.151795\le D\le0.153071$. Therefore $I^2<4$. The two points generate.

**On the twist**, use the new coordinate again.
$$
 \left(\frac{Y'}{4d}\right)^2=d(4x^3-3x^2-316x+1156).
$$
The cubic has no root modulo the prime $d$, as [one pass through the residues](https://github.com/Protonk/Dovetail/blob/main/experiments/test_third_road.py) verifies. If we could reduce the fraction $x$ modulo $d$, the right side would contain exactly one factor of $d$. A square cannot do that. So $d$ divides the denominator of every finite $x$. We have $H\ge\log d-8>3.67$. Using $D<619$ gives $I^2<64$.

<!-- page -->

## 10. Four receipts

The twist still allows $I=1,2,\ldots,7$. I will write a prime $\ell$ on a receipt when I can certify that $\ell$ does not divide $I$.

In any basis the two columns for $K,T$ have absolute determinant $I$. If $\ell$ divides $I$ those columns are dependent modulo $\ell$. Some $iK+jT$ must be an $\ell$-multiple with $i,j$ not both zero modulo $\ell$. Conversely such a combination makes the determinant zero modulo $\ell$.

**Receipt 2.** Reduce at 17. In this group of 24 points, doubling the points gives just
$$
 O,\ (9,0),\ (1,7),\ (1,10),\ (13,5),\ (13,12).
$$
But $K,T,K+T$ give $(10,4),(15,13),(14,16)$. These are the three nonzero choices modulo two. We can strike out $2,4,6$.

**An odd receipt.** At a good prime $p$ where the group has $N$ points with $\ell\mid N$, multiply by $N/\ell$. This sends every $\ell$-multiple to $O$. Which coefficient pairs survive that test? It suffices to try $(0,1)$ and $(1,j)$ for $0\le j<\ell$. Multiplying a successful pair by a nonzero scalar modulo $\ell$ preserves success.

| $\ell$ | $p$ | $N/\ell$ | $K$ | $T$ | Surviving pair up to scale |
|---:|---:|---:|---|---|---|
|3|17|8|$(10,4)$|$(15,13)$|$(0,1)$|
|3|19|4|$O$|$(4,16)$|$(1,0)$|
|5|5|2|$(0,1)$|$(2,2)$|$(1,3)$|
|5|43|8|$(37,29)$|$(18,25)$|$(1,2)$|
|7|3|1|$(2,1)$|$(0,2)$|$(1,4)$|
|7|47|8|$(16,11)$|$(35,43)$|$(1,1)$|

At 5, §4 gave $K=2T$ locally with $T$ of order five. Doubling leaves this relation intact. At 43 after multiplying by eight we have $3U,U$. That is why these two rows disagree. At 47 the relation $K=34T$ gives $34+1=0\bmod7$.

For each receipt **the same combination** would have to succeed at both primes. No line survives twice. We have all four receipts, so $I=1$. Every rational point on the twist has a unique expression $iK+jT$.

Can we leave some of the receipts at home? That depends on the question we have agreed to answer.

<!-- page -->

## 11. Two mistakes that fit

On both curves the first unequal comparison of [*Start at the Other End*](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#6-how-many-passes) is the third. Use the full $L$-function including the bad factors. With both earlier gaps zero, left less right is
$$
 b=L''(E,1)/2
$$
at every meeting place. Call the curve in question $E$. For the two points we have been offered put
$$
 A=D\cdot\Omega\cdot\prod_p c_p .
$$
Here $\Omega$ integrates the absolute minimal differential over **all** real components. The finite factors $c_p$ count the points of the component group over the residue field. Their products are 1 for $C$ and 2 for the twist. Both torsion groups are trivial. Use the [period enclosures and finite factors](https://github.com/Protonk/Dovetail/blob/main/reports/fable-07/README.md#how-the-intervals-were-obtained) with the convention of §6.

| Points offered | $I$ | Enclosure of $A$ | Independent bounds on $b$ |
|---|---:|---|---|
| $P,Q$ | 1 | $[0.756003,0.762355]$ | $[0.743782,0.775164]$ |
| $P,3Q$ | 3 | $[6.804033,6.861190]$ | same |
| $K,T$ | 1 | $[10.680612,10.696424]$ | $(145,197)$ |
| $K,4T$ | 4 | $[170.889800,171.142770]$ | same |

**Suppose I claim $A$ accounts for the gap.** The second row is out of the question. Can you catch me without computing either number?

I gave you $P$ and $V=(56/25,371/125)=3Q$. You ask for $Q$. At 3 I offer $P+V$. At 5 I offer $6P$. Can I give one answer that works at both? At 3 the orders of $P,V$ are 3 and 2. Since $Q=P+V$ there, the coefficient of $P$ must be 1 modulo 3. At 5 we have $V=O$ and $P$ has order 9. Its coefficient must be 6 modulo 9. Impossible. Yet in every quotient by $2^n$ multiples, $P,V$ generate exactly what $P,Q$ generate. Three is invertible there.

**Try my last row.** The whole interval for $A$ fits inside the interval for $b$. At 17, $4T=O$ locally. I gave you only two of the four classes modulo doubles.

What could I have omitted from the calculation that would pay for the extra factor of sixteen?

<!-- page -->

## 12. What else comes in pairs?

Here we introduce a hypothesis. [Wiles, Remark 1](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) describes a stronger conjecture than the rank assertion. Assume finiteness of the Tate–Shafarevich group $\mathcal X$ and the [leading-coefficient formula](https://www.wstein.org/books/bsd/bsd/node25.html). In rank two with analytic order two and trivial torsion the formula is
$$
 b=|\mathcal X|\cdot\operatorname{Reg}(E)\cdot\Omega\prod_p c_p,
 \qquad \frac bA=\frac{|\mathcal X|}{I^2}.
$$
If we use a pair of index four and leave out a factor of sixteen in $|\mathcal X|$, our two errors cancel exactly.

**What does the group measure?** Write $S_n$ for the $2^n$-Selmer group. Its entries pass the local tests for division by $2^n$. The rational points supply entries. The [Kummer sequence](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=1) says what remains,
$$
 0\longrightarrow E(\mathbb Q)/2^nE(\mathbb Q)
 \longrightarrow S_n\longrightarrow\mathcal X[2^n]\longrightarrow0 .
$$
Here brackets mean killed by the indicated integer. On our twist [the descent of §10 of *Which Ten?*](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#10-which-prime-sees-only-doubles) gives $|S_1|=16$. Rank two and trivial torsion give four rational classes. For every rational class exactly one entry is supplied, since two points give the same entry precisely when they differ by a double. Hence $|\mathcal X[2]|=4$. This count needs no leading-coefficient formula.

**Could $|\mathcal X|$ tell us how many doublings it takes to kill the part of 2-power order?** The two squares in §3 object. Knowing the order of a group need not give its exponent.

We get one more instrument. For elliptic curves the [Cassels–Tate pairing](https://arxiv.org/abs/math/9911267) is alternating and nondegenerate modulo the divisible subgroup. Under finiteness that subgroup is zero. Thus an element of maximal order $m$ pairs with some other element to give a value of order $m$ in $\mathbb Q/\mathbb Z$. Indeed the map to the character group is injective, so the character has order $m$. Its finite image is cyclic.

The two elements span a copy of $(\mathbb Z/m)^2$. Test a relation by pairing with each in turn. Subtract a suitable combination of them from any element to cancel both pairings. This splits off the pair, leaving its orthogonal complement. Repeat there.

<!-- page -->

## 13. How deep?

Every pair with even order contributes four elements killed by two, counting zero. Exactly one such pair can occur on our twist. So for some $k\ge1$ and some positive odd $s$,
$$
 \mathcal X[2^\infty]\simeq(\mathbb Z/2^k)^2,\qquad
 |\mathcal X|=4^k s^2 .
$$
The squares measured the index of the chosen movements in a grid. Here we have taken the locally admissible entries modulo the rational ones at each level. What ruled out the unpaired alternative was a pairing **on the obstruction group itself**.

**Give me an entry at the first level.** How long can I keep producing a single entry at a higher level projecting to it? Write $W_n$ for the image of $S_n$ in $S_1$, and $R$ for the four rational classes in $S_1$. The [projection](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-would-one-failed-lift-tell-us) is induced by multiplication by $2^{n-1}$ on torsion. On rational classes it reduces a representative modulo doubles. Every rational class is still there.

The Kummer sequences at the two levels give
$$
 W_n/R \simeq 2^{n-1}\mathcal X[2^n].
$$
Indeed the map from $W_n$ to $\mathcal X[2]$ has kernel $R$. Its image consists of precisely those multiples because every element of $\mathcal X[2^n]$ has a preimage in $S_n$. We are free to choose a new preimage for each test. We have made no promise to continue a particular intermediate lift.

**Try the number 2 modulo 4.** It is killed by two. It is also twice 1. Thus on a cyclic factor of order four it appears at the first level and comes back from the second. Can it come back from the third? Every multiple of four in that factor is zero.

In a cyclic group of order $2^k$ the subgroup killed by $2^n$ has size $2^{\min(n,k)}$. Multiply that subgroup by $2^{n-1}$. Two elements remain if $n\le k$, one if $n>k$. Take both cyclic factors, then put back the four rational classes.
$$
 |W_n|=\begin{cases}16&1\le n\le k,\\4&n>k.\end{cases}
$$
Call $2^{k+1}$ the **date**. It names the first division test at which an original class fails to lift.

**Assume the formula of §12.** For the pair $K,T$ the positive intervals in §11 give
$$
 13 < \frac{145}{10.696424}<\frac bA=\frac{(2^k s)^2}{I^2}
 < \frac{197}{10.680612}<19 .
$$
On the curve we ask which local tests **suffice**. For necessity we must specify a reader. Give a stranger just the next page. Withhold the curve, both points, the indices in §11 and all unreported tests. We permit no deduction from the choice of what to send.

<!-- page -->

## 14. Keep the date

You can begin on this page. I wrote three positive integers $I,s,k$ on a slip of paper.

* $I$ is less than eight.
* $s$ is odd.
* Square $2^k s$, then divide by $I^2$. The result lies between 13 and 19 inclusive.

The number I want you to recover is $2^{k+1}$. Call it the date. You might also like to recover the number I had just after squaring. Call this the order.

I have four receipts. They bear the numbers 2, 3, 5 and 7. A receipt for 3 certifies that 3 does not divide $I$. All four claims are true. The stranger who will check my work knows only the three rules and the claims on the receipts you send. No other evidence travels. The stranger must allow every slip satisfying that information. A missing receipt tells the stranger nothing.

**Which receipts must go in the envelope if the stranger must recover the date?** Suppose you have to send the order as well.

Put $m=2^ks$. How will we know that we have tried enough numbers? We have
$$
 m^2\le19\cdot7^2=931<31^2 .
$$
Try the fifteen even numbers from 2 through 30. For each, divide by two until you have an odd number. The number of divisions gives $k$. One more doubling of $2^k$ gives the date.

For example, $m=12$ gives $6,3$, two divisions. The date is 8. At $I=3$ the ratio is 16, so we have to allow this slip until we receive the receipt for 3.

**Try it without guessing the envelope.** Start with [the program](https://github.com/Protonk/Dovetail/blob/main/experiments/depth.py) alone and run the commands beside it.

~~~sh
python3 -B depth.py 13 19 --below 8
python3 -B depth.py 13 19 --below 8 --exclude 3
~~~

The columns are $I,s,k$, the ratio and the date. Give as many receipts as you like after `--exclude`. Try sending all four, then removing one at a time.

If two slips give different dates, can they still give **exactly the same ratio**?

<!-- page -->

## 15. Is one less than 325 close enough?

Send 2 and 7. The stranger has $I=1,3,5$. It is enough to check three even squares in each row.

| $I$ | Allowed range for $m^2$ | Too small | Fits | Too large |
|---:|---|---:|---:|---:|
| 1 | $13$ to $19$ | $2^2$ | $4^2$ | $6^2$ |
| 3 | $117$ to $171$ | $10^2$ | $12^2$ | $14^2$ |
| 5 | $325$ to $475$ | $18^2$ | $20^2$ | $22^2$ |

In every row $m=4I$. The ratio is exactly sixteen. Each $I$ is odd, so exactly two factors of two divide $m$. The date is eight. The orders are $16,144,400$.

**Could we have sent less?** Keep $(I,m)=(1,4)$ in sight. It satisfies every receipt.

* Withhold 2. Even with the other three receipts $(2,8)$ fits. Same ratio, date sixteen.
* Withhold 7. Even with the other three $(7,26)$ fits. Its ratio $676/49$ gives date four.
* Withhold 3 or 5. The corresponding row in the table fits every remaining receipt and changes the order.

Thus the envelopes that force a date are precisely those containing 2 and 7. Only the full envelope forces an order. The lower bound in the last row matters. If we allow $324/25$ instead of 13, $m=18$ gives date four.

**Tess examined the author.** Keep 2 and 7 and change the bound to $I<11$. Does the stranger still know the date?

Take $I=9$ on both slips. Now $13\cdot81=1053$ and $19\cdot81=1539$. Between them lie $34^2=1156$ and $36^2=1296$. Since $34=2\cdot17$ and $36=4\cdot9$, the dates are four and eight. Adding receipt 3 repairs the argument.

Try [`Client.Depth.receipts`](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Depth.lean) on the original problem. It gives $m=4I$ under the two exclusions. The counterexamples are slips satisfying the rules. They show which proofs the stranger can give with those receipts. A reader who knows the curve can go ahead and do more arithmetic.

<!-- page -->

## 16. Open the other book

Keep the twist by 118081. To try the prediction without looking at its answer, close *Which Ten?* after §10. Here is exactly what we have to bring with us.

* The [complex calculation](https://github.com/Protonk/Dovetail/blob/main/reports/one/bounds.md) gives order two. For the two lower zeros one only needs two independent points and the [low-order theorem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4). The positive determinant in §7 supplies the points.
* For this prediction assume rank equality to obtain rank two. Now §9 gives $I<8$ without using the later descent. Keep the two receipts 2 and 7. Keep the number of original classes, sixteen.
* Assume finiteness and the leading-coefficient formula of §12. Take the gap and product intervals in §11 for $K,T$. Give the stranger only the numerical conditions of §14 and the two receipts.

The date is eight. By the pairing and projection in §§12–13, predict that all sixteen classes lift through 4 and just the four rational ones lift through 8. By §15 the ratio $b/A$ is exactly 16 under our assumptions. Multiplying before rounding out, as in the last row of §11, predicts
$$
 170.889800\le b\le171.142770 .
$$
The independent enclosure $(145,197)$ contains this interval. It does not certify the improvement.

**Open [§11 of *Which Ten?*](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-does-19-decide).** The first pairing vanishes and the second does not. The images have sizes $16,16,4$ as predicted. The group of elements of 2-power order in $\mathcal X$ is $(\mathbb Z/4)^2$. Its sixteen elements supply exactly the factor that pays for my change from $T$ to $4T$ in §11 of this paper.

We knew that calculation before asking for the date. Now withdraw rank equality, finiteness and the leading-coefficient formula. The descent still gives the date and rank two. With all four receipts we still have the generators. Under the formula, restoring the other two receipts fixes the order at sixteen and rules out an odd part. Neither that last exclusion nor the improved interval follows from the date alone.

**May we stop testing replies at 8?** At 5 and 19 ask for $O$. At 13 ask for $(4,0)$. Every initial class that made it through 8 has a rational representative. Yet [2,048 entries through 16](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#13-back-to-13) can still give all three replies. At 32 none can.

We asked when a class would be lost. The person who handed us three points has been waiting for a different date.

<!-- page -->

## What to keep with the paper

**Give someone one page.** For the drawing give the first page with its grid. For the envelope give §14 with [`depth.py`](https://github.com/Protonk/Dovetail/blob/main/experiments/depth.py). Ask the reader to set you a question whose answer they can test. [Tess and Rowan](https://github.com/Protonk/Dovetail/blob/main/reports/sol-19/README.md) asked the questions in §§1 and 15. Rowan pointed out that a copy of our table giving the index of $K,4T$ would defeat the exercise even if we covered the answer for $K,T$.

**Try another measurement.** Run these from the Dovetail directory.

~~~sh
python3 -B experiments/two_squares.py 3 4
python3 -B experiments/two_squares.py --strip -3 2
python3 -B experiments/third_road.py
python3 -B experiments/depth.py 15 17 --below 8 --exclude 2
~~~

The last interval is invented. Which receipt did the extra precision buy? Can any amount of precision buy the receipt for 2 when the ratio is sixteen?

**What can be replayed?** The [first run](https://github.com/Protonk/Dovetail/blob/main/paper/depth-first.txt) keeps the distances compared, both readings at 43 and all sixteen envelopes. The [height calculation](https://github.com/Protonk/Dovetail/blob/main/reports/fable-07/README.md#how-the-intervals-were-obtained) uses 64 leading bits, 18 terms for each logarithm with the positive tail bounded, rational interval operations and outward rounding. For the discriminants, full periods and finite factors see the same calculation and its separate PARI/GP check.

The coefficient intervals came from [48 terms on 389a1](https://github.com/Protonk/Dovetail/blob/main/notes/389.md) and [the twist sum with both tails](https://github.com/Protonk/Dovetail/blob/main/reports/one/bounds.md). The latter gives $[145.759190,196.293512]$ before rounding out to $(145,197)$. Substituting the tighter endpoints in §13 still leaves both examples that force receipts 2 and 7.

[`Dovetail.Depth`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Depth.lean) supplies the integer reachability criterion, the identity for squared area and a cutoff for the search. [`Client.Depth`](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Depth.lean) checks the two eastward returns, the distance identity, the obstruction at counter six and the implication from the two receipts. We supply the elliptic curve arguments and the interpretation of the integer test here.

**The question came from a visitor.** [Fable](https://github.com/Protonk/Dovetail/blob/main/reports/fable-07/first.md) offered the signed sequence in §5 and asked for the index calculation. After seeing it, the visitor [asked how deep](https://github.com/Protonk/Dovetail/blob/main/reports/fable-07/fourth.md) we could predict a class would lift. Here is another experiment. Keep 2, 3 and 5. Replace receipt 7 with a better bound on the ratio. How far can you widen a closed interval centred at sixteen before someone can give you the wrong date?
