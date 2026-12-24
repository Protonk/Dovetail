# How Deep?

*Two squares, a regulator and the first failed lift*

Adam (<adam@adampunk.com>)

## Abstract

Two travellers execute the same instructions. Every distance between visits on the first journey is repeated on the second. How close can each traveller stop directly east of home? The answers differ.

We give both sets of instructions to rational points on an elliptic curve. Given rank two we prove that two particular points generate the rational group on the twist by 118081. Then we withhold part of that proof. Assuming the Birch and Swinnerton-Dyer leading-coefficient formula, how much of it do we need to predict the first loss of classes in a sequence of descents? Two of four divisibility tests suffice. The numerical evidence still admits three group orders. We compare the prediction with a descent independent of the formula.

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
The two cross terms have cancelled.[^two_sheets] This includes a visit to a place seen before. Trace one journey and turn the tracing until $A$ points along the other $A$. The whole drawing fits.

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

[^two_sheets]: The second grid preserves the squared length of every displacement on the first. Its horizontal stops have exactly the coordinates $25t$ for integer $t$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#two_sheets) · [Which Ten? p.1](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-ten) · [Other End p.11](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#10-before-you-show-me-anything-move-one-place)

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

Use $K$ for one step east and $T$ for one step north. Both are [rational points on a twist](https://github.com/Protonk/Dovetail/blob/main/reports/keep47/README.md). Put $d=118081$. The equation and the points are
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
For instance, at 43, doubling $U$ gives $(42,2)=-mK$. Doubling again gives $-U$. So the second sheet returns exactly $(mK,mT)$ while the first gives $(O,O)$.[^grid_marks]

Can two different pairs of counts give the same rational point? Even if we can rule that out, we will still have to ask whether every rational point occurs.

[^grid_marks]: A displacement on the second grid determines both counts. Modulo five, mapping the east and north steps to 2 and 1 kills both arrows, while 3 and 1 returns 3 and 1. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#grid_marks) · [Which Ten? p.28](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#11-can-we-keep-47-fixed)

<!-- page -->

## 5. How long is one step?

Try a smaller curve.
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
Use precisely this normalization. Along $nP$ we have $H(nP)=n^2H(P)$. Add the outside readings on three consecutive visits and subtract twice the middle. Every time we get $2H(P)$. An additive reading gives zero here, since its two successive changes are equal.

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
Take logs and divide by $\log B$. Both bounds tend to $r/2$. For $r=0$ the count is constant. Using the Birch and Swinnerton-Dyer rank equality from [OpenAI's preprint of 19 December 2026, Theorem 1.1](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1), we obtain for every elliptic curve $E$ over the rationals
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

Here is a check on the three numbers in §7. Begin with the untwisted equation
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

Take rank two as an input on both curves. The proofs use [reductions and a cubic field bound](https://github.com/Protonk/Dovetail/blob/main/notes/small.md#can-either-side-finish) on $C$ and a [descent](https://github.com/Protonk/Dovetail/blob/main/reports/keep47/pairing.md#consequences-for-the-rational-points) on the twist. Both calculations are independent of the leading-coefficient formula. We shall have an occasion to cover up the second one.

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

At 5, §4 gave $K=2T$ locally with $T$ of order five. Doubling leaves this relation intact. At 43 after multiplying by eight we have $3U,U$. That is why these two rows disagree.[^common_line] At 47 the relation $K=34T$ gives $34+1=0\bmod7$.

For each receipt **the same combination** would have to succeed at both primes. No line survives twice. We have all four receipts, so $I=1$. Every rational point on the twist has a unique expression $iK+jT$.

Can we leave some of the receipts at home? That depends on the question we have agreed to answer.

[^common_line]: For two marks $3i+j$ and $2i+j$ modulo five, vanishing of both forces each coefficient to vanish modulo five. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#common_line) · [Which Ten? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-we-strike-out-a-prime)

<!-- page -->

## 11. Two mistakes that fit

On both curves the full $L$-function, including the bad factors, has order two at one. Write $E$ for the curve and $b$ for the first nonzero coefficient there.
$$
 b=L''(E,1)/2 .
$$
For the [completed signal](https://github.com/Protonk/Dovetail/blob/main/notes/389.md), successive gaps of the running integrals have derivative equal to the preceding gap. The first two vanish, the third is $b$ by the moment formula. Hence the fifth is $K+Mt+bt^2/2$.[^fifth]

[^fifth]: If two readings differ by $K+Mt+Ct^2/2$ at every $t$, applying the weights $1,-2,1$ to each at $x-h,x,x+h$ and subtracting gives $Ch^2$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#fifth) · [Which Ten? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-the-coefficient-force-the-first-failure) · [Other End p.11](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#10-before-you-show-me-anything-move-one-place)

For the two points we have been offered put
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

Here we introduce a hypothesis. [Wiles, Remark 1](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) gives a further conjecture about the leading coefficient. Rank equality alone leaves it undetermined. Use [OpenAI's separate finiteness theorem](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf#page=1) for the Tate–Shafarevich group $\mathcal X$ and assume the [leading-coefficient formula](https://www.wstein.org/books/bsd/bsd/node25.html). In rank two with analytic order two and trivial torsion the formula is
$$
 b=|\mathcal X|\cdot\operatorname{Reg}(E)\cdot\Omega\prod_p c_p,
 \qquad \frac bA=\frac{|\mathcal X|}{I^2}.
$$
If we use a pair of index four and leave out a factor of sixteen in $|\mathcal X|$, our two errors cancel exactly.[^scale_area]

**What does the group measure?** Write $S_n$ for the $2^n$-Selmer group. Its entries pass the local tests for division by $2^n$. The rational points supply entries. The [Kummer sequence](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=1) says what remains,
$$
 0\longrightarrow E(\mathbb Q)/2^nE(\mathbb Q)
 \longrightarrow S_n\longrightarrow\mathcal X[2^n]\longrightarrow0 .
$$
Here brackets mean killed by the indicated integer. On our twist [the first descent](https://github.com/Protonk/Dovetail/blob/main/reports/three/descent.md#the-common-space) gives $|S_1|=16$. Rank two and trivial torsion give four rational classes. For every rational class exactly one entry is supplied, since two points give the same entry precisely when they differ by a double. Hence $|\mathcal X[2]|=4$. This count needs no leading-coefficient formula.

**Could $|\mathcal X|$ tell us how many doublings it takes to kill the part of 2-power order?** The two squares in §3 object. Knowing the order of a group need not give its exponent.

We get one more instrument. For elliptic curves the [Cassels–Tate pairing](https://arxiv.org/abs/math/9911267) is alternating and nondegenerate modulo the divisible subgroup. Under finiteness that subgroup is zero. Thus an element of maximal order $m$ pairs with some other element to give a value of order $m$ in $\mathbb Q/\mathbb Z$. Indeed the map to the character group is injective, so the character has order $m$. Its finite image is cyclic.

The two elements span a copy of $(\mathbb Z/m)^2$. Test a relation by pairing with each in turn. Subtract a suitable combination of them from any element to cancel both pairings. This splits off the pair, leaving its orthogonal complement. Repeat there.

[^scale_area]: Multiplying a proposed generator by four multiplies the two-by-two Gram determinant by sixteen, which can exactly replace a missing factor of sixteen. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#scale_area) · [Which Ten? p.34](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-does-19-decide) · [Other End p.9](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#8-move-the-meeting-place)

<!-- page -->

## 13. How deep?

Every pair with even order contributes four elements killed by two, counting zero. Exactly one such pair can occur on our twist. So for some $k\ge1$ and some positive odd $s$,
$$
 \mathcal X[2^\infty]\simeq(\mathbb Z/2^k)^2,\qquad
 |\mathcal X|=4^k s^2 .
$$
The squares measured the index of the chosen movements in a grid. Here we have taken the locally admissible entries modulo the rational ones at each level. What ruled out the unpaired alternative was a pairing **on the obstruction group itself**.

**Give me an entry at the first level.** How long can I keep producing a single entry at a higher level projecting to it? Write $W_n$ for the image of $S_n$ in $S_1$, and $R$ for the four rational classes in $S_1$. The [projection](https://github.com/Protonk/Dovetail/blob/main/reports/one/README.md#what-happens-if-we-keep-lifting) is induced by multiplication by $2^{n-1}$ on torsion. On rational classes it reduces a representative modulo doubles. Every rational class is still there.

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

I have four receipts. They bear the numbers 2, 3, 5 and 7. A receipt for 3 certifies that 3 does not divide $I$. All four claims are true. The stranger who will check my work knows only the three rules and the claims on the receipts you send. No other evidence travels. The stranger must allow every slip satisfying that information. A missing receipt tells the stranger nothing.[^keep_candidates]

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

[^keep_candidates]: For tests applied separately to each candidate, remembering the full surviving set preserves every later intersection. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#keep_candidates) · [Which Ten? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-we-strike-out-a-prime) · [Other End p.25](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#24-cross-out-just-one-request) · [String p.6](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#5-date-the-last-agreement)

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

## 16. Which class went missing?

On the twist by 118081 withhold the higher descents. Predict the first loss of classes from these data.

* The [complex calculation](https://github.com/Protonk/Dovetail/blob/main/reports/one/bounds.md) gives order two. For the two lower zeros one only needs two independent points and the [low-order theorem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4). The positive determinant in §7 supplies the points.
* For this prediction use [OpenAI, Theorem 1.2](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2). The rank is at most the order, hence exactly two. Now §9 gives $I<8$ without using the later descent. Keep the two receipts 2 and 7. Keep the number of original classes, sixteen.
* Assume finiteness and the leading-coefficient formula of §12. Take the gap and product intervals in §11 for $K,T$. Give the stranger only the numerical conditions of §14 and the two receipts.

The date is eight. By the pairing and projection in §§12–13, predict that all sixteen classes lift through 4 and just the four rational ones lift through 8. By §15 the ratio $b/A$ is exactly 16 under our assumptions. Multiplying before rounding out, as in the last row of §11, predicts
$$
 170.889800\le b\le171.142770 .
$$
The independent enclosure $(145,197)$ contains this interval. It does not certify the improvement.

**Check the prediction.** In the [independent descent](https://github.com/Protonk/Dovetail/blob/main/reports/keep47/pairing.md#consequences-for-the-rational-points) the first pairing vanishes and the second does not. The images have sizes $16,16,4$ as predicted. The group of elements of 2-power order in $\mathcal X$ is $(\mathbb Z/4)^2$. Its sixteen elements supply exactly the factor that pays for my change from $T$ to $4T$ in §11 of this paper.

We knew that calculation before asking for the date. Now withdraw rank equality, finiteness and the leading-coefficient formula. The descent still gives the date and rank two. With all four receipts we still have the generators. Under the formula, restoring the other two receipts fixes the order at sixteen and rules out an odd part. Neither that last exclusion nor the improved interval follows from the date alone.

**May we stop testing replies at 8?** At 5 and 19 ask for $O$. At 13 ask for $(4,0)$. Every initial class that made it through 8 has a rational representative. Yet [2,048 entries through 16](https://github.com/Protonk/Dovetail/blob/main/reports/sol-13/readings.md#why-does-the-last-generation-have-so-many-children) can still give all three replies. At 32 none can.

We asked when a class would be lost.[^coarse_enough] The person who handed us three points has been waiting for a different date.

[^coarse_enough]: All pairs of bits and just those ending in zero give identical first coordinates. A request ending in one separates the two sets. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#coarse_enough) · [Which Ten? p.41](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#13-back-to-13)

<!-- page -->

## 17. Which way did I go?

Back on $y^2+xy=x^3-x^2-79x+289$, take
$$
 P_1=(-10,7),\quad P_2=(-9,19),\quad P_3=(-8,23),
 \qquad S=-5P_1-10P_3,\quad D=2(P_3-3P_2).
$$
Start at $S$. Choose an integer $k$ once. At visit $n$ I am at $S+nkD$. You see every arrival at 13 and 19, beginning at visit zero. You never see what happens between visits.

| Prime | Departure $S$ | Step $D$ | Twice $D$ | Halfway | Order of $D$ |
|---:|---|---|---|---|---:|
| 13 | $O$ | $(6,8)$ | $(4,3)$ | $5D=(7,3)$ | 10 |
| 19 | $(8,7)$ | $(8,7)$ | $(3,7)$ | $7D=(11,4)$ | 14 |

Each halfway point equals its own negative $(x,-x-y)$ locally. The double is nonzero, so the orders are as claimed. Subtract the departure. You know $k$ modulo 10 and 14, hence modulo 70. Later visits multiply both remainders by known integers.

**I offer you every integer from $-35$ to $35$.** The first arrival can leave two instructions in play. Which two? Could you still tell me the squared length of the instruction in units of $H(D)$?

Only the endpoints are 70 apart. Both put us halfway round both clocks. Either gives $35^2$ units. [Kit](https://github.com/Protonk/Dovetail/blob/main/reports/sol-20/clock/reply-2.md) moved the offer one place to the right. Now the tie is between $-34$ and $36$. We have lost the squared length as well.[^boundary]

[^boundary]: If steps agree in the record exactly modulo $m>0$, the record determines $k^2$ throughout a nonempty integer interval $[a,b]$ precisely when $b-a<m$, or $b-a=m$ and $a=-b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#boundary) · [Which Ten? p.13](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-fourteen) · [Other End p.1](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#start-at-the-other-end)

**Measure the journey.** For this departure write
$$
 q(t)=H(S+tD)=a+bt+ct^2,\qquad
 a=H(S),\quad b=2\langle S,D\rangle,\quad c=H(D).
$$
Read the heights at visits 0, 10 and 20. Add the outside two and subtract twice the middle.
$$
 q(0)-2q(10k)+q(20k)=200ck^2 .
$$
We can predict this answer in units of $c$ from the first arrival under the original offer. [Jo](https://github.com/Protonk/Dovetail/blob/main/reports/sol-20/ruler/reply-2.md) asked to see the local points only when I read the heights. At visit 10 you get $10k$ modulo 70. At visit 20 you get twice that. Now $-3$ and $4$ agree at every visit you see. Their measurements differ.

**What did the subtraction cost us?** The two signs of 35 gave the same measurement. Did the three heights themselves agree? At visit ten subtract the readings in the two directions.
$$
 q(350)-q(-350)=700b .
$$
We lost exactly the term we need to tell these directions apart. Is it zero?

~~~sh
python3 -B experiments/three_visits.py 35
python3 -B experiments/three_visits.py 7 --stride 10
~~~

<!-- page -->

## 18. How much of one reading?

This time take just the height at visit one. How accurately must I give it to you to identify $k$, even if we never agreed on a bound for $|k|$?

Here are the six squared lengths used to calibrate the ruler. Entries in the two outside columns of numbers are bounds in **millionths**. The middle columns tell how many copies to take for $a,b,c$.

| Point | Lower | $a$ | $b$ | $c$ | Upper |
|---|---:|---:|---:|---:|---:|
| $P_1$ | 2379068 | $-25$ | $-20$ | 0 | 2394694 |
| $P_2$ | 2682157 | 0 | $-90$ | 48 | 2697783 |
| $P_3$ | 2288589 | 50 | $-90$ | 16 | 2304215 |
| $P_1+P_2$ | 4815507 | 0 | 30 | 0 | 4831133 |
| $P_1+P_3$ | 4500561 | 50 | $-10$ | 0 | 4516187 |
| $P_2+P_3$ | 3272341 | 0 | 60 | $-12$ | 3287967 |

Use §8 with five doublings and tail $8/4^5$. For the middle columns expand $H(iP_1+jP_2+lP_3)$ by §6. The coefficients of $H(P_1)$ and $H(P_1+P_2)$ are $i(i-j-l)$ and $ij$. Substitute $(-5,-6t,-10+2t)$. Using the upper bound whenever a negative multiplier calls for it gives
$$
 279<a<282,\qquad -203<b<-197,\qquad 125<c<128 .
$$

Take integers $i<j$. Subtract the readings.
$$
 q(j)-q(i)=(j-i)\big(b+c(i+j)\big).
$$
If $i+j\le0$ the second factor is less than $-197$. If $i+j\ge3$ it exceeds 172. At $i+j=2$ it exceeds 47 and $j-i$ is even. At $i+j=1$ its magnitude is between 69 and 78. Here $j-i$ is odd. The closest pair is therefore 0 and 1.

**Tell me an interval of width at most 64 containing the reading.** For $|k|\ge2$ we have $q(k)>20k^2$. The upper endpoint gives a finite list. Refine the six bounds, increasing the doublings and logarithm precision together. Discard a candidate when its interval misses yours. Every wrong one eventually goes. We can keep the last without deciding equality at an endpoint.

For instance $201<q(1)<213$. The report $[192,256]$ therefore identifies step one. Try $[256,320]$. At visit ten in the previous experiment, $700b<0$. Even the direction was available to us before subtraction.

**Did I keep my promise?** Try $[161900,161964]$ and $[162200,162264]$. At five doublings each leaves just $-35$. At six, the first has lost its last candidate. At eight, $162211<q(-35)<162237$, inside the second.

~~~sh
python3 -B experiments/one_height.py --between 161900 161964 --last 6
~~~

If I keep the ruler private, the separation still holds. But with $b=-200,c=126$ a reading of zero could mean step zero when $a=0$, or step one when $a=74$. And if we move our departure to $O$, even a perfect reading on the known curve loses the direction.

<!-- page -->

## 19. Where did I start?

I tell you my departure at 5, 11, 13, 17 and 19. It is $O$ everywhere. Can you tell whether one height will distinguish all the steps?

Certainly I could have started at $O$. Then steps $k$ and $-k$ always give the same height. Here is a second choice. Compute the orders of the old departure $S$ in the five groups.

| Prime | 5 | 11 | 13 | 17 | 19 |
|---|---:|---:|---:|---:|---:|
| Order of $S$ | 1 | 1 | 1 | 12 | 14 |

Take $U=84S$. All five replies are still $O$. On the new walk we have
$$
 H(U+tD)=84^2a+84bt+ct^2 .
$$
Try the subtraction of §18. A tie for two distinct integers $i,j$ requires $i+j=-84b/c$. Conversely, for any integer sum we can choose two distinct integers having that sum. I need to know whether this particular number is an integer.

| Doublings | Lower bound on $-84b/c$ | Upper bound |
|---:|---:|---:|
| 5 | 130.694574 | 135.054592 |
| 6 | 132.337016 | 133.427188 |
| 7 | 132.743834 | 133.016375 |
| 8 | 132.846007 | 132.914144 |

At seven we still have to allow 133. At eight the number is more than $0.08$ from every integer. Since $c>125$, the readings at any two distinct integers are separated by more than ten. This uses the same six points. At stages seven and eight keep 66 and 68 leading bits, 19 and 20 terms of the logarithm series, and round the half-heights out to 13 and 14 decimal places before doubling them.

~~~sh
python3 -B experiments/one_height.py --departure
~~~

**Give me every height as well.** Choose between two journeys,
$$
 U+n(35D),\qquad -U+n(-35D).
$$
The two departures agree locally. The instructions differ by $70D$, invisible at all five primes. At every visit the two rational points are negatives of each other. Every height agrees, including the height at departure.

Had you told me which departure was mine, one height would have given me the instruction. I have all the heights. I still cannot tell whether I went forwards.

<!-- page -->

## 20. May I choose my departure?

Hand me **any** rational point $P$ on this curve. I must preserve all five of its local replies. I want a departure at which a height reading will identify my first step $kD$. I must choose before I hear $k$.

I offer just two departures, $P$ and $P+U$. Adding $U$ changes none of the replies. Write
$$
 B=2\langle P,D\rangle,\qquad u=2\langle U,D\rangle=84b,\qquad c=H(D).
$$
The linear coefficients of the two rulers are $B$ and $B+u$. For the first ruler, a difference between two readings factors as
$$
 (j-i)\big(B+c(i+j)\big).
$$
I can promise a gap greater than five between **every two distinct instructions** if $|B+cz|>5$ for all integers $z$.

**Suppose neither test succeeds.** There would be integers $r$ and $s$ with
$$
 |B+cr|\le5,\qquad |B+u+cs|\le5.
$$
Subtract. We get $|u+c(s-r)|\le10$. But $-u/c$ is more than $0.08$ from every integer and $c>125$. Thus at least one departure passes. The two failures were allowed different witnesses.

**Which one shall we use?** For each linear coefficient $L$ look for a single integer $z$ giving
$$
 L+cz<-5,\qquad L+c(z+1)>5 .
$$
These two strict inequalities cover every integer, since the expression increases with $z$. If all the values miss $[-5,5]$, one consecutive pair must straddle it. Refine the height bounds for both departures together. Try the integers on either side of $-L/c$ once the bounds locate it strictly between them. Sooner or later one pair of tests succeeds. We need never settle the other.

Try $P=P_2$. Already at five doublings the two sums 0 and 1 work at $P$ itself. For $P=O$ it takes eight in this calculation. Then the sums 132 and 133 work at $U$.

~~~sh
python3 -B experiments/prepare_walk.py -9 19
python3 -B experiments/prepare_walk.py O --last 7
python3 -B experiments/prepare_walk.py O
~~~

**Could I have made this choice from the five replies?** At $P=O$ I must move. At $P=-U$ I must stay, since moving would take me to $O$. In both cases every reply I receive is $O$.

The five replies I promised to preserve cannot tell me which move to make.

<!-- page -->

## 21. Which three readings must I keep?

In §20 I asked for a gap greater than five. On a strip with $c=10$, try the two linear coefficients $B=3$ and $B=13$. Both are at distance three from the nearest multiple of $c$. Is the smallest gap the same?

For any ruler $q(t)=a+Bt+ct^2$ with $c>0$, choose an integer $m$ nearest to $-B/(2c)$. Either will do at a halfway point. The reading at $m$ is at most either neighbour. Put $L=B+2cm$. Then $-c\le L\le c$ and
$$
 q(m+t)=q(m)+Lt+ct^2 .
$$
The three gaps among $m-1,m,m+1$ are $c-L$, $c+L$ and $2|L|$. For any two positions $m+i<m+j$ their gap is
$$
 (j-i)|L+c(i+j)|.
$$
When $i+j\le-1$ this is at least $c-L$. When $i+j\ge1$ it is at least $c+L$. At sum zero the positive difference $j-i$ is even, hence at least two. So **the least of the three gaps is the least among all distinct integer positions.**[^three_gaps] For the two strips above the answers are six and three. A gap of exactly five fails the promise.

[^three_gaps]: For a quadratic ruler with positive quadratic coefficient and an integer position $m$ whose reading is at most either neighbour, every gap between distinct integer positions exceeds a given real threshold if and only if all three pairwise gaps among $m-1$, $m$ and $m+1$ exceed that threshold. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#three_gaps) · [Which Ten? p.89](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-a-digit-go-the-wrong-way) · [Other End p.15](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#14-which-two-visits-could-have-the-same-gap)

**Try the old ruler on a new departure.** Keep the curve and $D$ from §17. Set $P=-3P_1$. The six bounds at five doublings give $-4<B<-3$ and $125<c<128$. We can keep $m=0$. The readings at steps $-1$ and $1$ have gap $2|B|$, between six and eight. The other two gaps exceed 121. Vera can certify staying here, even though the sufficient test in §20 fails at sum zero.

Now set $R=P_3-3P_2$, so $D=2R$. Adding $R$ to this departure changes the linear coefficient to $B+c$ exactly by the height law. The middle remains at zero. The gap between steps $-1$ and zero is $|B|$, strictly between three and four. The distance to a multiple of $c$ has stayed the same.

Give the program the three readings at $-1,0,1$ for the strip with $a=0,B=3,c=10$. You get the sharp minimum and a pair attaining it. Try also a strip whose minimum is exactly five.

~~~sh
python3 -B experiments/gaps.py 7 0 13
python3 -B experiments/gaps.py 15/2 0 25/2
~~~

At higher precision we can enclose the three gaps and compare them with five. A strict pass or a strict failure has a finite certificate. A gap exactly five is a failure, even if the intervals alone never certify the equality. The preparation in §20 still supplies a terminating search for a departure with a strict pass.

<!-- page -->

## 22. May I keep the half step secret?

Suppose you must give the same answer, stay or move by $U$, at two possible departures $P$ and $P+R$. I may ask for heights at any two distinct integer positions on the first chosen walk, and do the same on its half-step partner. You owe me gaps greater than five within each grid. Moving by $U$ preserves the five replies at each departure. The two possible departures themselves can give different replies at those primes.

Adding $R$ shifts the argument of the ruler by one half. It keeps the quadratic coefficient $c$ and changes the linear coefficient $B$ to $B+c$. For any sum $z$ that is odd, two consecutive integer positions on the first walk have sum $z$. Their gap is exactly $|B+cz|$. For even $z$, use two consecutive integer positions on the second walk with sum $z-1$. Their gap is again exactly $|B+cz|$.

So the original test of §20 is now necessary as well as sufficient. On both walks all gaps exceed five precisely when $|B+cz|>5$ for every integer $z$.[^paired_gaps]

[^paired_gaps]: Let $q$ be a quadratic ruler with positive quadratic coefficient $c$ and linear coefficient $b$. For a nonnegative threshold $d$, every gap between distinct integer positions exceeds $d$ on both $q$ and the ruler obtained by shifting its argument by one half if and only if $|b+cz|$ exceeds $d$ for every integer $z$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#paired_gaps) · [Which Ten? p.78](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#16-can-eight-marks-replace-forty-rows) · [Other End p.16](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#15-keep-half-the-visits)

Keep the three readings from §21 at the centre $m$. Since $-c\le L\le c$, the minimum of $|L+cz|$ over integer $z$ is the least of $c-L,c+L,|L|$. Sums less than $-1$ or greater than $1$ cannot improve it. Thus when you owe me separation on both grids, compare the two centre-to-neighbour gaps and half the outside gap with five. For readings $7,0,13$ these are 7, 13 and 3. The last comparison fails.

Try the example of §21. Staying gives $P=-3P_1$ a minimum gap between six and eight. Staying gives its half-step partner $P+R$ a minimum gap between three and four. A common instruction therefore has to be move. If we move both, the new departures are $P+U$ and $P+U+R$. The same calculation applies with $B+u$ in place of $B$. By §20 one of the two linear coefficients $B$ and $B+u$ satisfies the unweighted test. Here it must be $B+u$.

The unweighted test is invariant under replacing $B$ by $B+c$. Giving me either actual candidate therefore lets §20 certify the same common choice before I learn the actual departure or the step. A common local mark alone supplies no such height test. Read the coefficient $a$ of $R$ at 13 modulo 20 and the coefficient $b$ of $(5,50)$ at 53 modulo 16, where the other generator at 53 is $(0,17)$. At $P=-3P_1$ the two coefficients are $(18,13)$, giving $b-2a=1$ modulo eight. Adding $R$ adds $(1,2)$ to them, so the mark is still one at $P+R$. The rule that moves precisely at mark zero would stay at both and fail on the latter.

<!-- page -->

## 23. May I hide the distance between the two departures?

Keep the original curve, $D=2R$, $U=84S$ and $c=H(D)$. Write $u=2\langle U,D\rangle$. At a rational departure $A$ measure the signed outside gap divided by two,
$$
g(A)=\frac{H(A+D)-H(A-D)}2=2\langle A,D\rangle .
$$
The equality is the canonical height law. Adding $U$ changes $g$ by $u$ and adding $R$ changes it by $c$.

The author starts from two rational points $A,B$. One will be left alone or moved by $U$, and the other independently left alone or moved by $U$. Denote the two movement bits by $\epsilon,\eta$. The five original replies of either departure are preserved. I receive the two genuine signed gaps at the resulting departures, with the labels of the outside positions, but no signed final local replies at 53. Can I recover both movements without being told $A$ or $B$?

Suppose the author promises that $B-2A$ belongs to the subgroup $X$ of rational departures admitting a height tie. This means exactly $g(B-2A)=nc$ for some integer $n$, as in §19. The author can ensure it by taking $B=2A+nR$, or by adding to that expression a point with a proof of perpendicularity to $D$. We need impose no bound on $n$ and need not know it. The measured difference is
$$
T=g(B+\eta U)-2g(A+\epsilon U)=nc+(\eta-2\epsilon)u.
$$
The four movement pairs $(0,0),(0,1),(1,0),(1,1)$ give coefficients $k=0,1,-2,-1$ respectively. They are distinct. A signed difference between the outputs at $A$ and $A+R$ would reveal only the difference of the movement bits and would merge the choices $(0,0)$ and $(1,1)$.

At eight doublings the calibration of §19 gives the following bounds in millionths.

| quantity | lower | upper |
|---|---:|---:|
| $u$ | -16810018840 | -16803866495 |
| $c$ | 126472762 | 126491318 |
| $v=u+133c$ | 10858567 | 19478685 |

In particular $10<v<c/6$. The difference of two possible readings with different $k$ is an integer multiple of $c$ plus $hv$ with nonzero integer $h$ of magnitude at most three. If the integer multiple is zero the magnitude exceeds ten. Otherwise it is at least $c-3v>10$. Thus even with arbitrary hidden $n$, all four classes are separated by more than ten.[^transport_separation]

[^transport_separation]: Let $c,u,d$ be real with $d\ge0$ and let an integer $p$ satisfy $d<u+pc<c/6$. Among numbers $nc+ku$ with integers $n$ and $k$ from $-2$ through $1$, any two having different $k$ are separated by more than $d$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#transport_separation) · [Which Ten? p.85](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#must-a-false-answer-come-along-when-i-double) · [Other End p.20](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#19-can-every-reading-be-false)

<!-- page -->

## 24. Tell me only the magnitude

Negating both signed gaps together leaves $|T|$ unchanged. With $n=0$, the movement pairs $(0,1)$ and $(1,1)$ give opposite readings $u$ and $-u$ and hence the same magnitude. How much of the hidden transport must remain known?

Let $N$ be the allowed set of integers $n$. For two distinct movement coefficients $k,l$, the signed separation above already bounds the difference of two readings. To bound the sum, write it as $(n+m)c+(k+l)u$. When $k+l\ne0$, its absolute value exceeds ten by the same argument, since $|k+l|\le3$. When $k+l=0$, it exceeds ten provided $n+m\ne0$. These cases prove that the magnitudes for different movements are separated by more than ten precisely when $N$ contains no integer together with its negative.[^transport_absolute] Conversely, for $n,-n\in N$ the coefficients $1,-1$ give opposite readings and their magnitudes agree. Among residue classes the smallest modulus allowing such a promise is three. We could keep $n\equiv1\pmod3$ and hide the entire integer.

[^transport_absolute]: Under the same bounds $d\ge0$ and $d<u+pc<c/6$ for an integer $p$, restrict $n$ to any set $N$ of integers. The magnitudes of $nc+ku$ for different $k$ from $-2$ through $1$ are separated by more than $d$ if and only if $N$ contains no integer together with its negative. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#transport_absolute) · [Which Ten? p.85](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#must-a-false-answer-come-along-when-i-double) · [Other End p.18](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#17-keep-just-one-radius)

**A mystery.** Take $A=M_0=P_1+P_2+5P_4$, where $P_4=(-7,25)$. Compare doubling $A$ with $B=2A+280R$. The orders of $R$ at 5, 11, 13, 17, 19 and 53 are $1,2,20,2,28,8$. Thus $B$ initially has the same six full replies as $2A$. Read the pair $(\ell,w)$ where $\ell=b-2a$ modulo eight is the mark of §22 and $w$ is the coefficient of $(0,17)$ modulo four at 53. The first departure gives $(0,1)$, the second $(0,2)$ and the shift $(4,0)$. Suppose a record admits a tie exactly when its pair $(\ell,w)$ belongs to the subgroup generated by $(0,1)$. Now change the generator to $(4,1)$. These two possible finite models would force respectively two moves or first staying and then moving. We have not identified either model as the actual perpendicular image.

Give the reader the promise $n\equiv280\pmod{420}$, hence $n\equiv1\pmod3$. Here is a genuine magnitude interval $[18606,18610]$. Can you recover the two actual movements? Try dividing its two signs by $c$, after subtracting each of $0,u,-2u,-u$, and keep only a possible integer in the promised residue class.

~~~sh
python3 -B experiments/transport.py --between 18606 18610 --absolute --residue 280 420
~~~

The reader needs neither the original point nor the integer. With a promised diagnostic interval of width at most ten, refine the bounds for $u,c$ for each possible coefficient. Divide the remaining intervals by the positive $c$. A coefficient is still possible only if one interval admits an integer in the declared residue class. Without the common sign use both signs of the diagnostic. At any fixed observed interval the candidate integers are bounded because $c>125$ and $|u|<17100$. Refinement eventually excludes every wrong coefficient, even for a very distant transport. No test for equality at an exact real endpoint is needed. Four full-height intervals of width at most three give a diagnostic interval of width at most nine. With a finite cutoff we may report unresolved. A unique surviving coefficient identifies the movements under the stated promises.

<!-- page -->

## 25. What does the measurement oblige me to disclose?

The two actions in the mystery were $(0,1)$. Did the measurement prove that the second of our finite models is correct? The diagnostic records what movements were actually taken. It gives no proof that the choices were entitled by a universal rule. If we trust the author to answer reliably under one of the two specified models, the same evidence distinguishes those models. A freely chosen response does not supply that hypothesis.

**Can the local replies give the answer instead?** Keep the mystery's pair, but suppose $n\equiv280\pmod{840}$ and $B=2A+nR$ exactly. If I receive full signed final replies at 53, their residual is $kU$ locally. The order of $U$ there is four, so I can recover $k$ from that reply alone. Reading just its abscissa loses the two residues $U$ and $-U$. Our height reader receives no signed final reply at 53.

Instead return to the weaker residue $n\equiv280\pmod{420}$. Here are two actual histories, each using the same decision rule $\ell-4w=0$ modulo eight for moving by $U$. At $A=M_0$ this rule stays and at $A-U$ it moves. At either second departure below it moves.

| First departure | Second departure | Movements |
|---|---|---|
| $A$ | $2A+280R$ | $(0,1)$ |
| $A-U$ | $2(A-U)+700R$ | $(1,1)$ |

Both transports are in the promised residue class. The original five replies agree between the histories. The first final point is exactly $A$ in both. The second initial points and the second final points differ by $420R-2U$, which vanishes at all six primes, including 53 where $420R=4R=2U$. All full replies agree except the first initial reply at 53, which differs by the nonzero $U$. Opening that reply would distinguish the histories by comparing it with the first final reply. Yet with this reply withheld the two genuine diagnostic magnitudes are $280c+u$ and $700c-u$, both positive and distinct. The height measurement separates the histories even when the signed final records at 53 are returned. We have made no claim that the stated decision rule avoids every tie on the curve.

~~~sh
python3 -B experiments/transport.py --author 280 0 1 --absolute --residue 280 420
python3 -B experiments/transport.py --author 700 1 1 --rival-start \
    --absolute --residue 280 420
~~~

**Break the promises.** Change the original second departure $2A$ to $2A+U$ and leave it alone. Its difference from doubling has $g(U)/c=u/c$ nonintegral by the bounds. Its final point equals that of doubling and moving. The original five replies and every genuine final measurement agree, so without the transport promise these two choices cannot be distinguished. Nor can we lose the signs of the two gaps independently. At $A=-U/2=-42S$, the two first final points $-U/2,U/2$ are negatives. Their absolute gaps coincide. Keep the second departure $2A+280R$ fixed and stay there in both cases. The hidden transport is then $n=280$, inside our promised residue class, yet separately unsigned gaps cannot distinguish the first movements.

There are therefore two different tasks. An authentic measurement can certify the performed movement under a stated arithmetic relation between the original points. Deciding whether that movement was entitled for every rational arrival would still require the missing arithmetic evidence.

<!-- page -->

## 26. Can both of your measurements be wrong?

Keep the two final departures $A'=A+\epsilon U$, $B'=B+\eta U$, with unknown movement bits $\epsilon,\eta$. Suppose the original points satisfy $2\langle B-2A,D\rangle=nc$ with $n\equiv1\pmod3$, where $c=H(D)$ and $u=2\langle U,D\rangle$. At an integer position $t$ form the reading
$$
 Q(t)=H(B'+tD)-2H(A'+tD)=a+Tt-ct^2,\qquad T=nc+(\eta-2\epsilon)u.
$$
For real positions use the resulting quadratic. The constant $a$ is immaterial. With the certified bounds $10<u+133c<c/6$ the possible magnitudes $|T|$ for different movement pairs differ by more than ten.

I give you two numbers at $-r,r$, where $r>0$. I may have added the same unknown error to both and exchanged their order. Do you still have the diagnostic? Since $Q(r)-Q(-r)=2rT$, the absolute difference divided by $2r$ recovers $|T|$ exactly.

**May the errors differ a little?** Put $e_-,e_+$ for the two errors before the possible exchange. If the magnitude of their difference is bounded by $\delta$, the reported diagnostic differs from $|T|$ by at most $\delta/(2r)$.[^transport_error_bound] Enclose $|T|$ in the interval of radius $\delta/(2r)$ about the reported diagnostic, discarding any negative part. For exact reported numbers, the uniform tolerance for an interval of width at most ten is $\delta\le10r$. If the reported diagnostic itself has enclosure width $w$, the sufficient uniform condition is $w+\delta/r\le10$. These worst-case widths are attained away from zero.

[^transport_error_bound]: For $r>0$, suppose a signed reported change equals $2rT+e_+-e_-$ or its negative. Dividing its magnitude by $2r$ differs from $|T|$ by at most $|e_+-e_-|/(2r)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#transport_error_bound) · [Which Ten? p.89](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-a-digit-go-the-wrong-way) · [Other End p.22](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#21-will-the-error-follow-us)

Try a synthetic ruler using $c=126$, $u=-133c+14$, $n=280$, and either movement pair $(1,1)$ or $(0,1)$. Add $1+t^2$ to every reading. All the readings have changed, but their opposite-site diagnostic gives 52024 or 18536 at either radius 1 or 2.

~~~sh
python3 -B experiments/carry.py
~~~

Now move the midpoint to one. The same error changes the signed diagnostic by two, and the genuine quadratic part also contributes $-2c$. Or try the coherent false ruler $Q(t)+v t$. It reports a diagnostic $|T+v|$, capable of imitating another movement pair. An authenticated common shift at one opposite pair extends the magnitude test to other radii if the reported ruler is a single quadratic. That conclusion does not follow for independently chosen reports.

The reader needs the genuine transport and residue promises, and a certified bound on the difference of the two errors at the agreed sites. Without these inputs an internally consistent ruler and a unique compatible movement coefficient can still be counterfeit.

<!-- page -->

## 27. Keep the ruler. Move the walk.

At the two final departures of §26 take
$$
 X=B'-2A',\qquad W=U+133R,\qquad
 k=\eta-2\epsilon,\qquad m=n-133k .
$$
The transport promise gives $g(X)=nc+ku=mc+kv$, where $v=g(W)=u+133c$. Set aside the promise about $n$ modulo three for now.

The new journey begins at $X$ and takes steps of $-R$. For any two signed integers I can have the apparatus compare the numbers of decimal digits at those sites. At site $j$ it forms $X-jR$. For reduced abscissa $a/b$ with $b>0$, it counts the digits of $\max(|a|,b)$. At $O$ take that number to be one. Tell me *higher*, *lower* or *equal*. I receive neither the rational coordinates nor the counts.

This costs extra access to the final departures. Someone has to be able to form their difference with the prescribed weights and obtain the translated rational points. The finite local replies from §25 do not supply these numbers.

For $P=X-mR$ the height law with $D=2R$ gives $2\langle P,R\rangle=kv/2$. Writing $K=H(P)$, we get
$$
 F(m+t)=H(X-(m+t)R)=K+ct^2/4-kvt/2.
$$
Will the lowest digit count occur at the integer $m$?

**One tuning.** Try a ruler from [*There and Back Again*, §6.5](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#rounded-lap). Walk by musical fifths, multiplying by $3/2$ and halving on reaching or passing 2. Round down to a sixteenth and depart again from there. Starting at 1 the numerators are
$$
 16,\ 24,\ 18,\ 27,\ 20,\ 30,\ 22,\ 16.
$$
Keep the first seven marks. The rank of a landing counts marks strictly below it. On move four we wrap from $27/16$ to $20/16$, going from rank five to rank two. Credit the wrap and we have travelled $(7+2-5)/7=4/7$ of a turn.

Keep those marks and restore the exact fifth. The same fourth move now lands at $81/64$. The mark $20/16=80/64$ counts too. We have travelled $5/7$ of a turn.

Here we will use the same decimal marks at every departure. How far can one of our readings stray? In §8 the absolute coefficient sums of the two quartics themselves are at most 9579. With $C=12364186100$ from the two Bézout rows we can use different constants on the two sides,
$$
 -\log C\le h_x(2P)-4h_x(P)\le\log9579.
$$
Set $h_x(O)=0$. Divide successive differences by powers of four and sum. For every rational $P$,
$$
 -\tfrac13\log C\le H(P)-h_x(P)\le\tfrac13\log9579 .
$$

<!-- page -->

## 28. Can the bottom survive the rounding?

Write $d_j$ for the number of decimal digits at site $j$. For every positive integer $M$ of $d$ digits, $10^{d-1}\le M<10^d$. The error $d\log10-\log M$ lies in $(0,\log10]$. Take the length of this interval once and the length of the height error interval once. For any two sites
$$
 \left|(d_j-d_i)\log10-(F(j)-F(i))\right|
 <\frac{\log(C\cdot9579)}{3}+\log10<13.105 .
$$
This is an absolute error in a difference of full heights in natural logarithm units. It is independent of the sizes of the points. We can compare the scaled counts without computing the logarithm.

**One more saving.** In §23 the lower bound for $v$ was only $10.858567$. That is smaller than the error we just allowed. We enclosed $u$ and $c$ separately. Some of the same six heights occur in both. Collect their coefficients in $u+133c$ before using the intervals. In the order of §18 we get
$$
 (-1680,-1176,-5432,2520,-840,3444).
$$
For instance $H(P_2)$ occurs with coefficient $-7560$ in $u$ and $48$ in $c$. The lower bound for $u$ used the high endpoint for this height, while the lower bound for $c$ used the low one. The height can have only one value. Its combined coefficient is $-7560+133\cdot48=-1176$, so use the high endpoint once with that weight.

With the very same eight doublings we now find $13.326340<v<17.010912$. Using the bound for $c$ in §23 gives $c/4-v>14.6$.

~~~sh
python3 -B experiments/tuning.py bounds
~~~

Set $p=kv$. At the two sites $m+i,m+j$, with $i<j$, the height difference factors as
$$
 (j-i)\left(\tfrac c4(i+j)-\tfrac p2\right).
$$
Since $k$ is one of $-2,-1,0,1$, every nonsymmetric pair has height difference of magnitude at least $c/4-v$. Its sign is the sign of $i+j$. Even after the digit comparison error, the sign survives. Adjacent indices never sum to zero. The counts therefore strictly descend to $m$ and strictly ascend afterwards.[^digit_adjacent]

At zero ask whether the next reading is higher or lower. A lower reading tells you to go right until the first upward step. An upward step tells you to look left until you find a downward step. Either search locates $m$, however far away it lies. What needed the improved lower bound for $v$? We have used only the upper one so far.

[^digit_adjacent]: For a ruler $K+ct^2/4-pt/2$ at integer sites, suppose the errors in all differences of reported readings have magnitude at most $e\ge0$. If $|p|/2+e<c/4$, the reports strictly decrease up to zero and strictly increase thereafter. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#digit_adjacent) · [Which Ten? p.89](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-a-digit-go-the-wrong-way) · [Other End p.23](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#22-move-the-marks-by-half-a-step)

<!-- page -->

## 29. Both neighbours are higher

Once you have the bottom, compare the two readings one step away on either side. For the symmetric pair $m+i,m-i$ with $i>0$, the signed height difference is $-ip$ taking the right reading less the left. If $k\ne0$ its magnitude is at least $v>13.105$, so its sign also survives. If $k=0$ the heights tie. The error bound alone leaves the digit order unresolved.

All comparisons for nonzero $k$ are now determined by $m$ and the sign of $k$.[^digit_order] The two negative coefficients $-1,-2$ give the same complete order on the signed integer sites whenever their centres coincide. No further comparison of this kind can tell them apart.

**Give back the promise $n\equiv1\pmod3$.** Use $n=m+133k$. Since $133\equiv1\pmod3$ the bottom tells you $k\equiv1-m\pmod3$. If that residue is zero the code is 0. If it is two the code is $-1$. Otherwise the code is either $-2$ or 1. Only here do we need the extra comparison. These two have opposite signs.

Try the following translated points. Each has $m=0$. Cover the left column and compare the two neighbours of zero.

| Point $X$ | Digits at $-1$ | Digits at zero | Digits at 1 |
|---|---:|---:|---:|
| $W$ | 617282 | 617265 | 617275 |
| $-2W$ | 2469063 | 2469056 | 2469076 |
| $-W$ | 617275 | 617265 | 617282 |
| $O$ | 14 | 1 | 14 |

In the first two cases $n=133,-266$ respectively. Both meet the promise modulo three. In the first row the right neighbour is lower, so $k=1$. In the second it is higher, so $k=-2$. The third row violates the promise. Its comparisons would have led us to the same answer as in the second row. In the last row the neighbours are negatives and their abscissas agree.

These are [direct counts on rational points](https://github.com/Protonk/Dovetail/blob/main/experiments/digit_counts.cpp). A reader receiving the actual lengths could separate the second and third rows at once. Our reader gets only the comparisons. Each recovered code identifies the two movement bits by the four-entry list in §23.

[^digit_order]: For the same integer ruler and difference errors with $|p|/2+e<c/4$, if also $e<|p|$, then for every pair of integers $i<j$ the report at $i$ is smaller exactly when $i+j>0$ or both $i+j=0$ and $p<0$. No two distinct reports are equal. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#digit_order) · [Which Ten? p.90](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-part-did-you-multiply-by-eight) · [Other End p.22](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#21-will-the-error-follow-us)

<!-- page -->

## 30. Can you write the review before I choose again?

Return to Stein's original curve and the rational points $R,U$ of §23. Let $n$ be any signed integer. Begin with $A=O,B=nR$. Independently move either point by $U$ or stay. Every code $k=\eta-2\epsilon$ in $K=\{-2,-1,0,1\}$ is allowed. Form $X=B'-2A'=nR+kU$. Start at $8X$ and step by $-R$. Use adjacent digit comparisons to find the first upward edge.

The [calibration](https://github.com/Protonk/Dovetail/blob/main/CLAIMS.md#tuning-the-walk--21-december-2026) gives $c>126$, $|8v-c|<9$ and error in each scaled difference less than $13.105$ (full logarithmic heights, natural units). It uses nine doublings and bounds the full-height tail by $8/4^9$. The logarithms use 70 leading bits, 21 odd terms and the geometric tail in that calculation. At site $M+t$ the next height change is $c(2t+1)/4-k(8v-c)/2$. Its magnitude exceeds $126/4-9=22.5$. Its sign is that of $2t+1$, even after rounding to counts. Bracket the sign change by doubling distances from zero, then bisect. This search halts at the actual turn
$$
M=8(n-133k)+k=8n-1063k.
$$
For the next round set $n=M$ and start afresh at $O,MR$. We use the index of the turn. We need no identity $8X=MR$. Both bits are free again.

Two instruments publish the old number and the new turn modulo seven, adding fixed unknown integers $a,b$ respectively. In *Seven Beats* they shared an origin. Here the origins can differ.[^shared_offset] Print the opening before choosing the move. Write the printed pair $(x_i,y_i)$ and put $d=b-a$ modulo seven. Since $M\equiv n+k$, the relations are
$$
y_i-x_i=d+k_i,\quad x_{i+1}=x_i+k_i,\quad y_{i+1}=y_i+k_{i+1}.
$$
All reading arithmetic henceforth is modulo seven. There is no restriction on how far the hidden departures travel.

**The editor's contract.** Write a public review after the first round, before any more moves are chosen. Every reader of that review and the first printed pair must still admit all four first moves. A reader of the same review and only the second pair must always be able to name the second move. Both know the method and the rules. What do you write?

Publish $y_1$. Set $n=x_1,a=0,b=y_1-x_1-k_1$ to construct a rival for any first move. The second reader subtracts $y_1$ from $y_2$ and reads the unique code in $K$.

[^shared_offset]: If the same number is added to two readings modulo seven, their difference still determines the signed move in $[-2,1]$. Independent changes need not preserve it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#shared_offset) · [Which Ten? p.91](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-you-hear-where-the-count-turned) · [Other End p.21](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#20-keep-the-instrument-and-change-the-walk)

<!-- page -->

## 31. Could you send a different review?

[Jules](https://github.com/Protonk/Dovetail/blob/main/reports/sol-22/turn/first.md) tested what every successful review must reveal. Fix one such review and two possible first pairs $(x,y),(x',y')$. Privacy gives all four possible second openings in each of $x+K,x'+K$. Each contains four of the seven residues, so they intersect. Choose first moves to bring both histories to the same second opening.

Now the possible second closes are $y+K,y'+K$. Those four-element sets intersect too. Choose second moves landing at a common close. If $y\ne y'$ those moves must differ. The second reader would receive identical material and owe two different answers. Consequently $y=y'$ and the review determines the first close all by itself.[^seven_review_close] Even if the review is a long story, the reader can recover that number by enumerating integer histories until the same review appears, for a computable method with decidable equality on reviews.

**Lose the second round.** Can another review solve round three? Privacy permits two histories for any review accompanying the first pair $(0,0)$, with first moves $-1,0$ and corresponding offsets $d=1,0$. The subsequent moves below are free.

| $d$ | Moves | Round 1 | Round 2 | Round 3 |
|---:|---|---|---|---|
| 1 | $-1,0,-1$ | $(0,0)$ | $(6,0)$ | $(6,6)$ |
| 0 | $0,-1,0$ | $(0,0)$ | $(0,6)$ | $(6,6)$ |

The third reader gets one review and $(6,6)$. Which move? With our review $y_1=0$ the actual starts may be $n=0,a=0,b=1$ and $n=0,a=0,b=0$. For another review use the integer representatives supplied by its privacy promise.

With the indicated starts, try following the signed turns themselves.

| First move | Departure | First turn | Second turn | Third turn |
|---|---:|---:|---:|---:|
| $-1$ | 0 | 1063 | 8504 | 69095 |
| $0$ | 0 | 0 | 1063 | 8504 |

The listener gets neither list. An absolute turn would already disclose the move by its residue modulo eight.

~~~sh
python3 -B experiments/seven_review.py
python3 -B experiments/seven_review.py --curve
~~~

The first command tests all starting residues and triples of moves exactly. The second also finds both triples of turns by the calibrated adjacent comparisons of §30. No comparison across the minimum is required.

[^seven_review_close]: If a public review preserves all four possible first moves at every compatible first pair, and the review with any second pair determines the second move, then the review alone determines the first closing residue modulo seven. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seven_review_close) · [Which Ten? p.93](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-must-the-publisher-reveal) · [Other End p.24](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#23-the-editor-has-both-sheets)

<!-- page -->

## 32. Which line would you save on Tuesday?

Jules offered just one second reading. With $y_2$ I can solve round three by $y_3-y_2$. With $x_2$ and the first review giving $y_1$ I can instead recover the fixed offset $d=y_1-x_2$. Now every pair at any later round gives $k_i=y_i-x_i-d$.[^seven_review_recover]

Change the timings of the rivals on the previous page.

| $d$ | Moves | Round 1 | Round 2 | Round 3 | Round 4 |
|---:|---|---|---|---|---|
| 1 | $-1,0,0,-1$ | $(0,0)$ | $(6,0)$ | $(6,0)$ | $(6,6)$ |
| 0 | $0,0,-1,0$ | $(0,0)$ | $(0,0)$ | $(0,6)$ | $(6,6)$ |

Both have second close zero. Insert zero moves after round two to fool any later reader.[^seven_review_gap]

**Monday.** Round one prints $(0,0)$. Publish $0$. The critic proposes $k_1=-1$, one of four possibilities.

**Tuesday.** The next opening is $6$. Recover $d=1$ and the first move $-1$, before the second move is made.

**Friday.** Lose the second and third closes. The fourth pair is $(6,6)$. Tuesday's opening certifies the fourth move $-1$. Monday's review and Friday's pair alone admit both rows.

**What did Tuesday give away?** Monday’s review and Tuesday’s opening together determine the first move for someone with Monday’s pair. Friday’s verdict needs only the fixed offset and Friday’s pair. If Friday’s two instruments exchange their offsets without notice, the old correction can fail. In the top row the new Friday pair would be $(0,5)$. Subtracting Tuesday’s offset of 1 would give 4, outside the list of permitted residues.

Which day saw the first move and which supplied its proof? Bind Tuesday's note into Monday's volume and the privacy contract fails. For Alice and Bob a later certificate may date an earlier report. Both future amendments to their bounds must still be excluded.

[^seven_review_gap]: Given a compatible first pair and a review preserving all four moves, two continuations share their second closing residue and their fourth printed pair while having different fourth moves. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seven_review_gap) · [Which Ten? p.94](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#let-the-bookseller-change-the-binding)

[^seven_review_recover]: For legal moves, knowing the previous closing residue determines the current move from the current closing residue. Knowing the initial closing residue and the next opening residue determines the permanent offset modulo seven. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seven_review_recover) · [Which Ten? p.94](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#let-the-bookseller-change-the-binding) · [Other End p.24](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#23-the-editor-has-both-sheets)

<!-- page -->

## 33. Which move may I withdraw?

Withdraw one of the four moves in every round. Promise the first reader every remaining move. What is the smallest number of review texts that will let the second reader recover the second move?

Try dropping $1$. Now $K=\{-2,-1,0\}$. Any two translates of $K$ whose starting positions differ by three are disjoint. Print only the name of the packet containing the first close.
$$
 \{0,3\}\qquad\{1,4\}\qquad\{2,5\}\qquad\{6\}.
$$
The second close lies in exactly one of the translates belonging to that packet. It gives back the first close and hence the second move. At publication the first reader merely learns the packet of a number already visible.

Take the packet $\{0,3\}$. If the next close is 1, the earlier close was 3 and the move was $-2$. If it is 6, the earlier close was 0 and the move was $-1$. A close of 4 would exclude both accounts.

**Why four packets?** Draw one vertex for each possible first close $y$. Join different vertices if $y+K$ and $y'+K$ meet. Fix the first opening. If two joined vertices could give the same review, the promise would permit the same first move at both. Choose second moves reaching the shared close. The second openings also agree, yet the two moves differ.

So choose any one attainable review at each vertex with this fixed opening. The names give a proper colouring. Conversely any proper colouring works by printing the colour of the close. The minimum number of reviews equals the minimum number of colours, even when a review may depend on the whole first history.

In our example a colour can group at most two vertices, since three disjoint translates of size three cannot fit. Withdrawing $-2$ gives the same answer. Now withdraw $0$ instead. Every residue is a difference of two members of $\{-2,-1,1\}$. Every pair of translates meets and all seven colours are needed. Likewise if we withdraw $-1$.

~~~sh
python3 -B experiments/printing.py
~~~

There are three moves in every trial. Losing an outside move lets us conceal a close. Losing an inside move keeps the whole close in the review.

<!-- page -->

## 34. Can I leave you my answer?

I am going home. You will take over at my desk. There are two names on a sheet of paper, A and B. I cross out a name as soon as any one of its accounts goes overdrawn. You must be able to tell me which names remain, even if nothing further arrives.

I have already entered 37 receipts. There are seven more, numbered 38 to 44, in that order. The editor may withhold any of them. You know which number I had reached when I went home. You see only my message and the receipts that reach you later. You cannot ask for an earlier one. We agreed on the method before the editor made any choices.

**I propose to send the list of names still on the paper.**

Try one account. At 37, B has 6396526521 left. Receipt 39 costs 3548124247. Receipt 44 costs 5744627519. A can afford everything. With neither of these receipts, or with just one, B passes every other test as well. For this trial the editor retains no other receipt after 37.

Take over just after 39. I send you both names. I might have had 39. I might have been given nothing. On your last day 44 arrives. What will you write?[^split_bill]

Try sending a single bit telling you whether I received 39. Test it against the two histories above. Now allow 38 through. This receipt alone rules out B on a different account. The bit about 39 still agrees on the empty history and the history containing only 38.

**How many different messages will you need?** Price the method by the number of different messages it may send, whatever their length. You may choose a new method for each date of departure. Begin at 37. At that date a blank slip is enough. At 44 a list is enough.

On the next page we shall check the seven receipts. You can try the question first with a simpler rule. Cross out B on any of 38, 40, 41, 42 or 43. Otherwise cross it out only when you have **both** 39 and 44. Leave A on the paper throughout.

[^split_bill]: At allowance $6396526521$, each of $3548124247$ and $5744627519$ fits alone. Together they leave $-2896225245$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#split_bill) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.29](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#28-what-can-one-interval-pay-for)

<!-- page -->

## 35. Were the receipts really that expensive?

Take the original curve $y^2+xy=x^3-x^2-79x+289$ with conductor 234446. Hide the equation from the reader. Give away the traces $-6,-6,-8$ at 13, 17, 19. In the [file](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/positive.txt) the integer $k$ on line $i$ promises a positive zero ordinate of the completed function in $(k,k+1)/10^6$. Its number $i$ identifies the receipt. It tells us nothing about missing zeros.

Here are the two surviving assignments after the first 37 lines. Use prime order $2,3,5,7,11,13,17,19$.
$$
 \mathrm A=(-1,-3,-4,-5,-6,-6,-6,-8),\qquad
 \mathrm B=(-1,-3,-3,-4,-6,-6,-6,-8).
$$
They are candidates for a reader using integral Hasse bounds, multiplicative reduction at 2 and the [explicit formula tests](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/arithmetic.md). Under modularity and GRH each of the 98 totals is a sum of nonnegative weights. Charge a lower bound per receipt and its reflection. The allowance is an upper bound for the total less all charges already made. With $t$ the ordinate, the weights are
$$
 (t/9)^2\left(\frac{\sin(t/9)}{t/9}\right)^6(1\pm\cos(jt/20)),\qquad 1\le j\le49 .
$$
They vanish at the centre. Round allowances up and charges down in units of $10^{-12}$. Equality passes. From here on two columns suffice.

| | Plus 32 | Minus 26 |
|---|---:|---:|
| B at 37 | 55788433282 | 6396526521 |
| 38 | 61052504461 | 6974144 |
| 39 | 48911588158 | 3548124247 |
| 40 | 27463696089 | 10746166804 |
| 41 | 13229709341 | 14383365093 |
| 42 | 400985886 | 13120502094 |
| 43 | 580927407 | 8271780607 |
| 44 | 1428667220 | 5744627519 |

Check the rule on the previous page.[^seven_rule] Among the other tests none excludes B with 39 alone or 44 alone. With all seven, A still has at least 49470847334 on every account. The [integer check](https://github.com/Protonk/Dovetail/blob/main/clients/SevenSlips.v) starts from the 98 rows of allowances and charges. No assumption about the existence of a second curve is needed.

[^seven_rule]: A rule triggered by any of 38, 40, 41, 42, 43 or by the pair 39 and 44 fails to trigger on exactly three selections of these seven places. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seven_rule) · [Which Ten? p.98](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-the-thirty-seventh-line-say) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies)

<!-- page -->

## 36. Three messages while the desk is open

Leave just after 39. A single receipt among 38 and 40 through 43 rules out B. Mark $u$ if any such receipt has arrived before you hand over the desk, $w$ if one arrives later. Mark $v$ for 39 and $z$ for 44. The editor can still withhold any of them. Keep three slips in a drawer.

| I send | What I saw | If you receive only 44 | If you receive nothing |
|---|---|---|---|
| White | Nothing | A, B | A, B |
| Grey | Just 39 | A | A, B |
| Black | 38, with or without 39 | A | A |

Any two rows differ somewhere on the right. If I sent the same message on both, the editor could make that choice for you.[^three_required] We have to distinguish all three.

For a reader going home after 40, 41, 42 or 43, add any receipt from 40 through that date to the reasons for sending black. The two columns on the right are still available. So are the three early histories.

**Read the slip.** A black slip settles the matter. So does any of 40 to 43 that reaches you. Failing those, cross out B exactly when I sent grey and you have 44.[^three_suffice] You can even hand the desk on again. If you receive 42, change grey to black. If nothing arrives by 43, what must you leave for the last reader?

| Last number considered | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum messages | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 2 |

At 38 tell me whether you saw 38. At 44 tell me whether B remains. At both cuts, seeing 38 alone and seeing nothing give different verdicts even with nothing to follow. The [enumeration](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/seven.txt) keeps every selection, including the empty one.

**Why does the price fall?** At 43 two readers who agree about both names can still disagree tomorrow. At 44 there is no tomorrow in this contract. Extend the file and the last column will need another proof. Already on the original file line 45 exists. We chose when to end the game.

[^three_required]: For $u\lor w\lor(v\land z)$, early pairs $(0,0),(0,1),(1,0)$ must receive distinct messages. The two possible later pairs $(0,0),(0,1)$ already force this. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#three_required) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies)

[^three_suffice]: For the rule $u\lor w\lor(v\land z)$, sending whether $u$ holds and, only if it fails, whether $v$ holds, suffices for every later $w,z$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#three_suffice) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies)

<!-- page -->

## 37. When is it safe to forget?

Here is a rule for another desk. Agree which histories can reach it, which later requests are permitted and what answer must be returned. Suppose the same requests are available after each history. Include the request to stop now.

Give each history one row. In each column record its answer to one possible continuation. Two histories may share a message exactly when their entire rows agree.[^future_decoder]

To see necessity, give the reader a column where the answers differ. For sufficiency, send the name of the row. In a finite table, number the distinct rows in order of first appearance. The new reader looks up the entry under the actual later request. This proves that the number of distinct rows is the minimum. It works just as well if a later request consists of many observations. In an infinite table the equivalence of rows alone supplies no algorithm for recognizing it.

**What can we keep without building that table?** Keep the remaining allowance on each test for each surviving name. Give the new reader the same rules for pricing later receipts. Subtract their charges and strike out names on a negative balance.[^same_allowances] Struck names never come back. With a public cut the later receipts are fresh. If we permit the editor to bring back an old one, we must also guard against spending it twice.

**Return to the four receipts of §14.** Each claim excludes slips independently. If you retain the entire list of possible slips you can apply any further such exclusion directly.[^present_table] The list of dates alone could forget which slip supplied a date. On the seven receipts even the entire list of surviving names can forget a payment.

In these calculations a negative balance dates the exclusion in a stipulated order of release. The arithmetic that licenses the receipt can arrive much later. The [producer](https://github.com/Protonk/Dovetail/blob/main/experiments/zero_producer.py) used sign $+1$, centre 1, step $1/48$, 1024 fractional bits and outward bounds for the series, grid and alias tails. No endpoint remained unresolved. The reader used no information from the omitted zeros beyond nonnegativity.

The first time you wrote A may have been the very first day. The first time you could safely cross out B may have been the very last. Which of those dates did your message keep?

[^future_decoder]: A single answer function works for each attained message exactly when histories sharing that message agree on every allowed continuation. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#future_decoder) · [Which Ten? p.73](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-many-promises-must-i-remember) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies)

[^same_allowances]: Equal remaining allowances for each candidate and test give identical lists after any common further charges. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#same_allowances) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies) · [String p.1](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#may-i-lift-the-string)

[^present_table]: If every future answer depends only on the present answer and the new input, reporting the present answer suffices. Each attained present answer then has one table of future answers. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#present_table) · [Which Ten? p.73](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-many-promises-must-i-remember) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies)

<!-- page -->

## 38. Did I use the right ruler?

I gave you two arrows $P,Q$. You sent back the two diagonals $S=P+Q$ and $T=P-Q$. You also changed the ruler. Your squared lengths are twice mine.

Let $a,c$ be my squared lengths and $b$ my pairing. My squared area is $ac-b^2$. What will you report?

Before changing the ruler, the two diagonals have squared lengths $a+2b+c$ and $a-2b+c$. Their pairing is $a-c$. Now double all three entries.[^ruler_change]

$$
\begin{gathered}
\forall a,b,c\in\mathbb R,\\
(2(a+2b+c))(2(a-2b+c))-(2(a-c))^2=16(ac-b^2)
\end{gathered}
$$

**We checked and we agreed.** I measured the diagonals with my ruler. You measured the original arrows with yours. We each got $4(ac-b^2)$.[^one_change] Try two perpendicular arrows of unit length. The answer we both signed was four. You owed me sixteen.

There really are two rulers here. In §5 we took the full limiting logarithmic height. A calculation using the divisor of the origin takes half that for squared length. Give me the latter and keep the ruler of §5 for yourself.

**Send the area this time.** Write $A$ for mine on $P,Q$ and $B$ for yours on $S,T$. Suppose the clerk has doubled both my bill and the allowance. You have the doubled allowance $y$.[^area_price]

$$
\begin{gathered}
\forall A,B,y\in\mathbb R,\quad
(0\le A\land 0\le B\land B^2=16A^2)\\
\Rightarrow(2A\le y\iff B\le 2y)
\end{gathered}
$$

**The bill on the counter.** On $y^2+xy=x^3-x^2-79x+289$, the clerk has paid for two arrows, $(-7,-18)$ and $(0,17)$. The first stays on the counter. You may replace the second with any rational point on the curve. The charge is the area on the height ruler.

Can you bring back the two diagonals of a pair of independent rational arrows without increasing the bill?

[^ruler_change]: Taking the sum and difference and doubling the form together have exactly the effect on the Gram determinant of multiplying one original generator by four. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#ruler_change) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep) · [String p.5](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#4-who-put-eight-on-the-bill)

[^one_change]: The old ruler on the new pair gives the very same squared area as the new ruler on the old pair. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#one_change) · [Which Ten? p.102](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#was-the-point-in-my-list) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [String p.5](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#4-who-put-eight-on-the-bill)

[^area_price]: For nonnegative areas with $B^2=16A^2$, the test $2A\le y$ is equivalent to $B\le2y$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#area_price) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep)

<!-- page -->

## What bills can I bring back?

Write $S$ for the first arrow on the counter and $U$ for the one I may replace. Use one ruler throughout. Write $A(S,Q)$ for the area of $S,Q$.

**I want a list with the first arrow fixed.** Write down every positive bill $A(S,Q)$ as $Q$ runs through the group. On a second list put every positive bill $A(S,T)$ for which $S-T$ belongs to $n$ times the group. Here $n$ is a positive integer. We can make the second list from the first without searching again.

Take $T=S-nQ$. In two rows write $S=(a,b)$ and $Q=(c,d)$.[^column_change]

$$
\forall a,b,c,d,n\in\mathbb Z,\quad
a(b-nd)-b(a-nc)=-n(ad-bc)
$$

In the plane of the two arrows the same change of columns multiplies area by $n$. Keep $S$ as base. Adding it to $-nQ$ leaves the perpendicular height unchanged. Conversely every permitted $T$ has this form. The second list consists of exactly $n$ times the bills on the first, ignoring repetitions. We can ask about an interval, a ceiling or an exact price. We need no cheapest bill.[^fixed_first]

**For the clerk take $n=2$.** Given $Q$ put $P=S-Q$. Now $P+Q=S$ and $P-Q=T$. Conversely two diagonals give just this difference $2Q$. A positive bill ensures independence. If we release the first arrow too, the diagonal law alone gives the doubled list. Every pair has diagonals and every matching pair comes from some pair.[^diagonal_bills]

**Suppose I only have a lower bound.** Perhaps every bill on the first list is at least $W>0$. I can turn down every offer below $2W$ for a matching pair. Can I take an offer of exactly $2W$? Only if somebody can show me a bill for $W$. If the least bill is attained at $W$, the offers which buy a pair but fail to buy a matching pair are exactly those in $[W,2W)$ on this ruler.

Try the same rule in a rational vector space. Now every arrow has a half and the two lists coincide. Each positive bill can be halved again.

**The clerk has already paid.** Write $D=A^2$ and $z=D(S,U)$. For me to win with $S$ fixed I need a $Q$ with $0<4D(S,Q)\le z$. I shall give myself the further liberty of changing $S$ as well. Can I find any independent pair at that price?

[^column_change]: On two rows, replacing the second column $Q$ by $S-nQ$ multiplies the signed determinant by $-n$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#column_change) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips)

[^fixed_first]: Fix $S$ and $n\ne0$. If the bill for $S-nQ$ is a prescribed change of the bill for $Q$, a matching integer column passes any test exactly when some changed bill passes it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#fixed_first) · [Which Ten? p.103](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-marks-can-the-clerk-rub-out) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips)

[^diagonal_bills]: Given the diagonal area law, a matching pair of integer columns passes a test on its area exactly when some pair passes that test on twice its area. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#diagonal_bills) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep)

<!-- page -->

## Bring the receipt

Use half the limiting logarithmic height for squared length $H$. The [receipt](https://github.com/Protonk/Dovetail/blob/main/reports/counter/README.md) for $S=(-7,-18)$ and $U=(0,17)$ at five doublings gives $1.059432\le z\le1.082768$. The lower end already tells us these are independent. A common positive change of ruler multiplies both squared bills by the same factor.

Take any pair of independent rational arrows. Reduce their lattice as in §9. We keep the area. Call the squared lengths $a\le b$ and the pairing $c$, so $2|c|\le a$. Write $d=4(ab-c^2)$. Then $d\ge4ab-a^2\ge3ab$.

**How far do we have to look?** For an abscissa in lowest terms let $M$ be the larger of the absolute numerator and positive denominator. The [duplication estimate](https://github.com/Protonk/Dovetail/blob/main/reports/scale/points.md#start-with-a-finite-box) gives $H\ge\tfrac12\log M-17/6$. At $H\le0.77$ this forces $M<1350$.

Write the abscissa as $r/s^2$ in lowest terms. Try $1\le s\le36$ and $|r|\le1350$. Completing the square, keep $r$ when $4r^3-3r^2s^2-316rs^4+1156s^6$ is a nonnegative square. Its positive or zero root gives $s^3(2y+r/s^2)$.

There are 108 points up to sign in the box. Four doublings give $H>0.47$ for all of them. Outside the box $H>0.77$. Only four can still have $H<0.77$.

| First | Second | Third | Fourth |
|---|---|---|---|
| $(6,-1)$ | $(4,3)$ | $(5,-2)$ | $(8,7)$ |

**Try all six pairs.** Use half the height of the sum less half the two separate heights for the pairing. After $j$ doublings each height includes a tail of at most $4/4^j$ in either direction. Signs do not affect the area. At four doublings the interval for four times the first squared area still overlaps the squared receipt. At five every lower bound for $d$ reaches $1.088639$ or more.[^reduced_receipt]

$$
\begin{gathered}
\forall a,b,d,z\in\mathbb R,\\
(47<100a\land a\le b\land 3ab\le d\land\\
(100b<77\Rightarrow1088639\le1000000d)\\
\land 1000000z\le1082768)\Rightarrow z<d
\end{gathered}
$$

Indeed if $b\ge0.77$ then $3ab>3(0.47)(0.77)=1.0857$. Otherwise the six pairs cover us. Even with both arrows free I cannot do it. The receipt settled the question without a rank bound or a minimum.

**Was it the price?** Add the first two points in the table and I get $S$. Subtract and I get $(3,7)$. Five doublings on those two diagonals give a squared bill between $1.101075$ and $1.120218$. Let the clerk pay that much and I can leave his first arrow in place.

[^reduced_receipt]: Suppose reduced squared lengths satisfy $0<L<a\le b$ and $2|c|\le a$. If $z<3LM$ and $z<4(ab-c^2)$ whenever $b<M$, then $z<4(ab-c^2)$ without the cut. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#reduced_receipt) · [Which Ten? p.102](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#was-the-point-in-my-list) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests)

<!-- page -->

## What if the next arrow is very long?

Try this [price list](https://github.com/Protonk/Dovetail/blob/main/reports/split/README.md). The allowance is $|x|$ with $x=L''(E,1)/4$. Use half the height of §5. Delete two central copies from the four zeros in the completed disc of radius $7/5$. Use the sum and product of the remaining pair to choose nearest abscissas among rational points with numerator in absolute value and positive denominator at most 100. Break ties to the left and choose the sign with $2y$ plus the abscissa nonnegative.

On $y^2+xy=x^3-30x+41$ the choices $(1,3),(31/25,231/125)$ give squared area between $1.152090$ and $1.161690$. The [allowance](https://github.com/Protonk/Dovetail/blob/main/notes/strip.md) exceeds $2.9996$. Both independence and price pass. Require a positive area here. Two copies of one arrow could otherwise be had for nothing.

On $y^2+xy=x^3-x^2-79x+289$ both choices give $(0,17)$. Refuse the repeated abscissa and you get squared area above $1.56$. For any independent pair at all, the receipt gives four times its squared area above $1.059432$. Thus every independent pair costs more than half a unit of area.

**Leave zero in the list and extend the search.** Suppose the pair splits. Its product $u$ satisfies $4|u|<|x|<4\cdot10^{-271}$ by the [quartic and strip bounds](https://github.com/Protonk/Dovetail/blob/main/reports/scale/README.md). To beat or tie zero we need $1/d^2\le |r/d^2|\le2|u|$ for a different abscissa in lowest terms. This forces $d^2>5\cdot10^{270}$.[^winner_size] The [height estimate](https://github.com/Protonk/Dovetail/blob/main/reports/scale/points.md#start-with-a-finite-box) gives squared length at least $\tfrac12\log(d^2)-17/6>300$.

**Does that settle the area?** Keep $P$ and replace $Q$ by $Q+nP$. The new squared length is $c+2nb+n^2a$. For $a>0$ it can grow beyond any bound.[^shear_keeps]

$$
\forall a,b,c,n\in\mathbb R,\quad
a(c+2nb+n^2a)-(b+na)^2=ac-b^2
$$

Take $a=c=1$ and $b=0$. At $n=20$ the new squared length is 401 and the area is still one. The long search alone gives us no charge for the distance across the first arrow.

**Where is the missing comparison?** If a split on this curve always supplied an independent pair within the allowance, the two bounds would rule out a split. Our search supplied the same point twice. Sending a second, different point by decree still leaves the bill unpaid.

[^winner_size]: If a different abscissa of denominator $v$ can tie or beat zero at distance $t$ from the origin, $1/v\le2t$. For $t<1/(2M)$ this forces $v>M$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#winner_size) · [Which Ten? p.102](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#was-the-point-in-my-list) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests)

[^shear_keeps]: Adding any multiple of the first vector to the second leaves the Gram determinant unchanged. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#shear_keeps) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips)

<!-- page -->

## 39. The clerk brings back my slip

I gave the clerk two receipts and he gave me a price. I sent a third. His price went up.

**Try his book.** Return to the stranger in §14. We have a positive index $I<8$, a positive even number $m$, and $13\le m^2/I^2\le19$. A receipt bearing a prime rules out indices divisible by that prime. The order is $m^2$. The date is twice the largest power of two dividing $m$. Give the clerk 2 and 7.

I now ask for an estimate of the order. I shall hold him to it whichever slip still on his desk I turn out to have written. His charge is the largest absolute error he can incur. One more condition. **He must bring me one of the slips that gives his estimate.**

By §15 the three slips are as follows.

| $I$ | $m$ | Order | Date | Charge for quoting this order |
|---:|---:|---:|---:|---:|
| 1 | 4 | 16 | 8 | 384 |
| 3 | 12 | 144 | 8 | 256 |
| 5 | 20 | 400 | 8 | 384 |

Had I wanted a number alone, he could have written 208 and charged 192. He brings me the middle slip. From 144 the farther end is 400. To check any proposed allowance $c$ put a mark $c$ below 400 and another $c$ above 16.[^order_charge]

$$
\forall c\in\mathbb R,\quad
(400-c\le144\land144\le16+c)\iff 256\le c
$$

**I send 3.** Please settle the bill again. The clerk returns the slip he had brought me. Neither extreme moved. The ratio on every remaining slip is sixteen and the date is still eight. He must now quote an end. It costs 384.

Keep a purse of 300 on the desk. Send 5 as well. On which visits could he have taken the commission?

[^order_charge]: The three readings $16,144,400$ require $256$ with a slip. Removing $144$ raises the requirement to $384$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#order_charge) · [Which Ten? p.105](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#where-can-i-put-the-pin) · [Other End p.36](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-far-from-the-half-mark) · [String p.16](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#which-piece-did-i-lose)

<!-- page -->

## In which order shall I send them?

I chose $(I,m)=(1,4)$ before sending anything. Every receipt is true. I let the clerk replace his slip at each visit and ask him to accept or refuse on the information then available. Neither the order of delivery nor a missing receipt supplies an exclusion.

Call the receipt for 3 A and the receipt for 5 B. Start as before with 2 and 7. If B comes first, only 16 and 144 remain. The clerk needs 128. After both he needs nothing. Here are the prices in delivery order.

| First new receipt | Opening | One delivery | Two deliveries |
|---|---:|---:|---:|
| A | 256 | 384 | 0 |
| B | 256 | 128 | 0 |

Fix an allowance of $384c$, using the **opening** span at every visit. Write $\mathcal{R}(c)$ if A first gives acceptance, refusal, acceptance, while B first gives three acceptances.[^order_window]

$$
\forall c\in\mathbb R,\quad
\mathcal{R}(c)\iff (2\le 3c\land c<1)
$$

The opening already costs two thirds of the span. It pays for everything on the second line. On the first line the next visit costs the full span. A closed purse containing exactly enough may be opened.

**Which slip did the clerk actually bring?** With B first, he may keep bringing 144 until I disclose 3. With a large enough purse he might have brought 16 at the opening. The date on which 16 became the only possible order is the same in both accounts.

Try changing the job to estimating the date. The opening estimate of eight already costs nothing and has three witnesses. Even if I take the middle one away, another slip with that date will do. Sending a list of dates alone would make the two commissions hard to tell apart.

There is a longer game. Take back the receipts for 2 and 7. I shall let you put all four in the post. What is the least you must leave in the purse?

[^order_window]: For prices $256,384,128,0$ at opening, A alone, B alone and both, the required two delivery patterns hold exactly for $2\le3c$ and $c<1$ at allowance $384c$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#order_window) · [Which Ten? p.106](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-envelope-will-you-open-first) · [Other End p.37](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#would-a-third-contrast-help) · [String p.17](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#did-the-run-end-here)

<!-- page -->

## The purse must last all week

At a fresh desk with no receipts yet, §14 gives eleven slips. In increasing order of index, write down the orders in each drawer.

| Index | Orders |
|---:|---|
| 1 | 16 |
| 2 | 64 |
| 3 | 144 |
| 4 | 256 |
| 5 | 400 |
| 6 | 484, 576, 676 |
| 7 | 676, 784, 900 |

**Keep both copies of 676.** When 7 arrives, one copy goes. You would give the clerk the wrong book if you crossed out the order itself.

At the opening every possible estimate is at most 400 or at least 484. Both 16 and 900 are possible. This gives a lower bound on any purse.[^opening_charge]

$$
\forall x\in\mathbb R,\quad
(x\le400\lor484\le x)\Rightarrow(468\le x-16\lor468\le900-x)
$$

Quote 484. The distances are 468 and 416. A purse of 468 will do today. Try these two postmarks for the week, always starting with 5.

| Delivery order | Start | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|---:|
| $5,7,2,3$ | 468 | 468 | 420 | 128 | 0 |
| $5,3,2,7$ | 468 | 468 | 644 | 660 | 0 |

On the first line bring 484 twice, then 256, 16 and 16. On the second line after three deliveries the open drawers are 1 and 7. Even the nearest order in drawer 7 is 660 away from 16. The purse pays for the greatest error at any visit. No coins are spent between visits.

**To find the cheapest postmarks**, keep a card for each subset already delivered. Write the opening price on the empty card. For each larger subset try each possible last delivery. Take the larger of today's price and the amount on the preceding card. Keep the least result and remember the delivery that gave it. Every order ends somewhere and every predecessor can be continued.[^first_delivery]

The [replay](https://github.com/Protonk/Dovetail/blob/main/experiments/commission.py) keeps the indices. Which card would you trust if someone had kept the orders alone?

[^opening_charge]: With orders $16$ and $900$ still possible, a slip at most $400$ or at least $484$ needs at least $468$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#opening_charge) · [Which Ten? p.105](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#where-can-i-put-the-pin) · [Other End p.36](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-far-from-the-half-mark) · [String p.16](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#which-piece-did-i-lose)

[^first_delivery]: A nonempty file admits a funded order exactly when the opening is funded and some first receipt leaves a funded order for the rest. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#first_delivery) · [Which Ten? p.106](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-envelope-will-you-open-first) · [Other End p.37](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#would-a-third-contrast-help) · [String p.17](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#did-the-run-end-here)

<!-- page -->

## How much for a postmark?

I shall pay for an estimate of a date. It must be a date on my list. I shall judge it against **every** date on that list, in visits. Put your finger on the cheapest date in each of the following two diaries.

~~~text
0  1  3  4   5  10  12  14  17
0  1  3  8  10  12  13  14  17
~~~

A number alone would cost eight and a half on either line. For any choice $x$ on the first line and $y$ on the second, the gaps around the middle give the lower bounds.

$$
\begin{gathered}
\forall x,y\in\mathbb R,\quad
((x\le5\lor10\le x)\land(y\le8\lor10\le y))\\
\Rightarrow ((10\le17-x\lor10\le x)\land(9\le17-y\lor9\le y))
\end{gathered}
$$

Bring 10 on the first line and 8 on the second. The bills are ten and nine.

**Now I hide the line.** I send all thirty-six distances between my dates, without the dates at either end. I also send the lengths of the successive runs, putting the first, third, fifth and seventh in one envelope and the others in a second. I shake each envelope before sending it.

Try the envelopes. Each time the first one holds $1,1,2,5$ and the second $1,2,2,3$. Try the distances too. Even counting repetitions the two files agree.[^postmark_price] If you send me nine on the strength of those two checks I can still present a bill for ten.

**Which job have I given you?** To quote a date on a possible list, bring 8 and the second list. Nine covers every date on either list. To insist on a date occurring on both lists costs ten. Bring 10. To tell me the price I would have paid with my list open, ask whether the third run lasted more than one visit.

In the stranger's book two slips said 676. A clerk who could remember only the number would have had trouble with 7. Here a clerk who remembers all the distances has trouble with the middle.

[^postmark_price]: The two lists of nine marks give equal bags of all 36 distances and equal sorted runs for each envelope. Their least errors using a mark are 10 and 9. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#postmark_price) · [Which Ten? p.107](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-i-put-back-the-names) · [Other End p.38](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-if-the-attendant-moves-the-zero) · [String p.19](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#who-kept-the-ruler)

<!-- page -->

## Turn over one factor

Let the two bills differ by as many visits as you like. Choose positive integers $a,b$ and put $c=3a+b$. Start both lists at zero. Write the lengths of the successive runs.

| First | Second | Third | Fourth | Fifth | Sixth | Seventh | Eighth |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $a$ | $b$ | $a$ | $a$ | $c$ | $b$ | $2a$ | $a+b$ |
| $a$ | $b$ | $c$ | $2a$ | $b$ | $a$ | $a$ | $a+b$ |

**The lengths are the same in a different order.** The odd columns have the same contents just when $b=2a$. Then the even ones agree too. Take $a=1,b=2$ for the two diaries on the preceding page.

Why do **all** the distances agree, even when $b$ is different? Try [Lemke and Werman's calculation, pp.2–3](https://conservancy.umn.edu/server/api/core/bitstreams/128a8e7d-c6e8-4042-a30e-dd4aa99aa955/content#page=3). For each mark $i$ put $z^i$ in a sum $P(z)$. In $P(z)P(1/z)$ the coefficient of $z^d$ for $d>0$ counts the pairs giving distance $d$.

Put $x=z^a$ and $y=z^b$. Call the sum for the seven marks common to both lists $s$. Multiply out the following two products.

$$
\begin{gathered}
\forall x,y,g,h,s\in\mathbb R,\quad
(g=1+x+x^3y\land h=(1+xy)(1+x^5y^2)\\
\land s=1+x+xy+x^6y^2+x^6y^3+x^8y^3+x^9y^4)\\
\Rightarrow (g(h-x^4y^2)=s+x^2y+x^3y\\
\land g(h-x^2y)=s+x^4y^2+x^7y^3)
\end{gathered}
$$

They give the two lists. Keep $g$. Reverse the other factor by replacing $z$ by $1/z$ and multiplying by $z^{6a+3b}$. This keeps $h$ and exchanges the two subtracted terms. In the distance count the two powers used for reversal cancel.[^matched_blocks]

**Send me the bill.** The end is $9a+4b$. On the first line the middle lies between $c$ and $2c$. Bring $2c$. On the second it lies between $4a+2b$ and $2c$. Bring $4a+2b$. The charges are $6a+2b$ and $5a+2b$.[^priced_runs]

I could have kept the whole book of distances. What would have told me which factor the clerk turned over?

[^matched_blocks]: For all positive integers $a,b$ the two lists of nine marks in the family have the same 36 distances, counting repetitions. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#matched_blocks) · [Which Ten? p.107](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-i-put-back-the-names) · [Other End p.38](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-if-the-attendant-moves-the-zero) · [String p.19](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#who-kept-the-ruler)

[^priced_runs]: The separate run inventories agree precisely for $b=2a$. The two least marked errors for positive $a,b$ are $6a+2b$ and $5a+2b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#priced_runs) · [Which Ten? p.105](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#where-can-i-put-the-pin) · [Other End p.38](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-if-the-attendant-moves-the-zero) · [String p.20](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#one-change-on-the-first-visit)

<!-- page -->

## 40. How long a strip shall I buy?

Take back the envelopes from page 46. Leave me the thirty-six distances. I must still tell you what you would pay with your diary open. This time I can buy little strips cut from a copy of the line.

Put a one at each mark and a zero at every other integer from 0 through 17. At allowance $k$ I get every strip of every length from one through $k$. Start at every place where it fits. Shuffle the strips and let each be turned round separately.

~~~text
110111000010101001
110100001010111001
~~~

**Try four.** For length four I get the following counts, writing the earlier of each pair in dictionary order. The missing classes have count zero.

~~~text
0000  0001  0010  0011  0101  0111  1001  1011
   1     2     2     1     4     2     1     2
~~~

Either line gives that answer. They agree at all shorter lengths too.[^turnpike_four_strips] Turning a whole line round preserves every report.

**Try five.** I nearly asked whether 01010 occurred. Count it. On the first line start at 9 and again at 11, counting from zero. On the second start at 7. I can use the count. For a yes or no I ask about 11011.[^turnpike_five_strips]

Let $\mathcal{B}(t,x)$ mean that one of the two lines or their reflections has $t$ copies of 11011 and costs $x$ in marked dates.

$$
\forall t,x\in\mathbb Z,\quad
\mathcal{B}(t,x)\iff((t=0\land x=9)\lor(t=1\land x=10))
$$

That checks four lines. What entitles me to send the bill?

[^turnpike_four_strips]: All four specified nine-mark rulers have the same complete strip reports through length four, including overlapping strips and allowing each strip to reverse independently. Two have marked cost 10 and two have marked cost 9. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_four_strips) · [Which Ten? p.108](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#21-shall-i-send-nine) · [Other End p.39](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#33-which-way-did-the-pencil-slip) · [String p.22](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#15-may-i-cut-up-the-diary)

[^turnpike_five_strips]: On those same four rulers, the palindrome 11011 at length five occurs once for both cost-10 rulers and never for either cost-9 ruler. The palindrome 01010 occurs twice for the former and once for the latter. The full reports through five agree for each reflection pair. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_five_strips) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [Other End p.40](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill) · [String p.24](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#one-more-letter-than-changes)

<!-- page -->

## What else could be in the drawer?

Keep the distances between marks still to be charged, crossing off each pair once both marks are in place. If the largest remaining distance is $m$, a missing end of that pair must be at $m$ or $17-m$. Its distance to the farther outside mark is itself still due and cannot exceed $m$.

From 0 and 17 take 1 up to reflection. Two fourteens force 3 and 14. Try 4 or 13. With 4, both 5 and 12 are forced. Only 10 can follow. With 13, trying 5 leaves neither 6 nor 11 possible for the outstanding eleven. Take 12, then only 10 and finally 8 fit. Check each refusal by subtracting the distances to marks already placed. This leaves exactly the four lines.

**Even a slightly different bill.** Suppose the strips refer to that integer ruler. If the price actually paid differs by less than a half, the very same bit decides whether it is below nine and a half.[^turnpike_cut]

Now imagine the marks are very far apart. Can I check that two reports agree without cutting a single strip of zeros?

Count a pattern $p$ in the word and in the reversed word. Call the sum $Q(p)$. This doubles the count for a palindrome. Let $E(p)$ count the ends at which $p$ starts, reading inward. Every occurrence except a start has a preceding letter. So $Q(0p)+Q(1p)+E(p)=Q(p)$. Write the four figures as $u,v,w,d$ and their rivals as $a,b,c,f$.

$$
\begin{gathered}
\forall u,v,w,d,a,b,c,f\in\mathbb Z,\quad
(u+v+w=d\land a+b+c=f\land d=f\land v=b)\\
\Rightarrow(u=a\iff w=c)
\end{gathered}
$$

The full counts through $k$ give every end count below $k$ by subtraction. In the other direction I can buy the ends and save a great many strips.[^turnpike_ends]

[^turnpike_ends]: For two natural-valued symmetric strip profiles satisfying the extension identities with their respective inward-end profiles, given equal empty and singleton counts, equality through length $k$ is equivalent to equality on strips of length two through $k$ with both ends equal to one and on all inward-end counts of length below $k$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_ends) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [Other End p.39](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#33-which-way-did-the-pencil-slip) · [String p.24](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#one-more-letter-than-changes)

[^turnpike_cut]: For every increasing seven-mark interior realizing the 36 slips between 0 and 17, if an attained price is within $e$ of its grid price and $2e<1$, that price is below $19/2$ exactly when the grid has no 11011. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_cut) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [Other End p.40](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill) · [String p.23](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#what-was-on-the-back-of-my-hint)

<!-- page -->

## A million empty places

Compare lines of the same span $D$ with the same number of marks. Take $1\le k\le D+1$. I keep just two things.

* Read $k-1$ letters inward at each end. Keep the two words together, without saying which is which. Write only the positions of their ones.
* For every pair of marks less than $k$ apart write the successive gaps between them, keeping all intervening marks. Turn the list round if that puts it earlier in dictionary order. Count repetitions.

The first entry gives every shorter end count by taking prefixes. The second gives exactly the strips beginning and ending in one, up to reversal, of lengths two through $k$. A gap of $d$ uses $d+1$ letters.

**Why does that suffice?** We know the single letters. Go up one length at a time. For a strip beginning in zero and ending in one, use the subtraction on the last page. Its companion beginning in one is in the second entry. Turn round to get strips beginning in one and ending in zero. Now the same subtraction gives those with two zero ends. Conversely the full report gives both entries. For the first, use the end counts at length $k-1$. At $k=1$ both end words are empty.

**Set the allowance before I choose.** Given a nonempty file of positive integer distances in binary, list all its normalized realizations. Reject an empty list. Group the survivors by the two entries. A bill is safe exactly when it is constant within every group.[^turnpike_bill] At width zero there is one group. At full width only reflection can remain. If the bill still varies, say so. Otherwise bisect to find the first safe width.

By [Theorem 1.1 on exact turnpike](https://hexagonmath.org/pdf/2612.00321v2#page=2) the listing takes polynomial time in the input length. So does the rest for any bill computable in polynomial time. With $n$ marks there are at most $n(n-1)/2$ gap lists per line, each shorter than $n$. Bisection takes only logarithmically many trials in $D+2$. We never pay for the million empty places one by one.

[^turnpike_bill]: On a nonempty file, a bill agrees for every pair giving the same report exactly when every received report has one possible bill. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_bill) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [Other End p.40](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill) · [String p.24](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#one-more-letter-than-changes)

<!-- page -->

## 41. How far apart can the two cuts be?

The most expensive unit on a bill might have been bought in a very small quantity. Can I make the two cuts, the one with the greatest price per unit and the one with the largest actual charge, fall as far apart as I please? Keep the function and the rule fixed.

Take $f(t)=1/(1+25t^2)$. Fit the polynomial of degree at most $2m$ on the equally spaced sites $i/m$, $-m\le i\le m$. Read it at $1-1/(2m)$. Subtract the true value there. This is the [Runge example](https://www.chebfun.org/docs/guide/guide04.html), read halfway across the last gap.

**Fold the ruler once.** Put $s=-T_2(t)=1-2t^2$, using the second Chebyshev polynomial.[^cut_fold]

$$
\forall s,x\in\mathbb R,\quad s=1-2x^2\Rightarrow27-25s=2(1+25x^2)
$$

Now $g(s)=2/(27-25s)$ increases. Pair opposite samples. There are $m+1$ distinct sites left. Interpolate there in degree at most $m$ and substitute back. This polynomial fits all $2m+1$ original sites and has degree at most $2m$. Uniqueness proves the rule is unchanged. We can use this argument for any even data. Try it on $t$ itself to see where it fails.

Include the folded probe among the sites, with weight $-1$ beside the interpolation weights. Their total is zero. At a cut just before a site add the weights from there to the right in increasing $s$. This is the error on a unit step at that cut. Multiply by the rise in $g$ across the gap and you have its signed charge. Summing the charges gives the error on $g$ itself, since each rise persists through every later site.

A step starting at $s_j=1-2(j/m)^2$ selects $|t|\le j/m$. Count cuts from the centre by $j=0,\ldots,m-1$. There is one more cut, at the probe. The constant step starting at $s_m$ costs zero. Compare absolute values, keeping the signs on the account.

![The first seventeen indices at $m=64$. Each panel divides by its own largest magnitude over all cuts, including the probe.](cut-charge.svg){width=94%}

The full list of unit prices bounds the error on every increasing signal of total rise at most one. To draw the second panel I had to tell you which function we sampled.

[^cut_fold]: With $s=1-2x^2$, the denominator $27-25s$ is twice $1+25x^2$. The folded function takes the same value as the original. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_fold) · [Which Ten? p.112](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#could-he-send-me-every-coefficient) · [Other End p.43](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#leave-the-jump-where-it-is) · [String p.25](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#16-which-piece-did-you-charge-me-for)

<!-- page -->

## Which unit costs the most?

Use grid units and write $a=m-1/2$ for the probe. Divide every signed response by the weight at zero. That weight is nonzero. Let $z_j$ be the result for the interval from $-j$ to $j$. Thus $z_0=1$.

At site $i$ the interpolation weight is the product of $(a-k)/(i-k)$ over all other sites $k$. Divide by the corresponding product at zero. The factorials give the ratio $(-1)^i p_i a/(a-i)$ for positive $i$, with $p_i=\binom{2m}{m+i}/\binom{2m}{m}$. For $-i$ replace $a-i$ by $a+i$.

For $0\le i<m$ put $d_i=a^2/(a^2-i^2)$ and $r_i=p_i d_i$. Adding the pair at $i$ increases $z$ by $2(-1)^i r_i$. So $v_i=(-1)^i z_i$ obeys $v_0=1$ and $v_i=2r_i-v_{i-1}$.

**Take $m\ge3$.** The $r_i$ strictly decrease from one. Indeed $p_i/p_{i-1}=(m-i+1)/(m+i)$. Clear denominators in $r_i<r_{i-1}$. The difference in favour of the right side is $(2i-1)(a^2-i^2-(m-i+1))$. The last factor is smallest at $i=m-1$, where it is $m-11/4$.

Apply the following step with the old and new $r$ as $a,b$.[^cut_rates]

$$
\begin{gathered}
\forall a,b,v\in\mathbb R,\quad
(0<b\land b<a\land2a-1\le v\land v\le1)\\
\Rightarrow(2b-1\le2b-v\land2b-v<1)
\end{gathered}
$$

Thus $|v_i|<1$ for every positive index. The probe step omits just the two outer weights from the zero sum. Its normalized magnitude is $2a^2/((m^2-a^2)\binom{2m}{m})$, below one since the numerator divided by $m^2-a^2$ is below $2m$ and $\binom{2m}{m}>2m$.

The unique worst step asks for the value at zero alone. At $m=2$ try again. The interval reaching the next pair has magnitude $7/5$.

[^cut_rates]: For a positive strictly decreasing sequence $r$ starting at one, start $v$ at one and replace it at each step by twice the new $r$ minus the previous $v$. At every positive index, $2r-1$ bounds $v$ below and $|v|<1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_rates) · [Which Ten? p.110](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#22-did-the-worst-cut-do-it) · [Other End p.41](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#34-read-the-weights-from-the-right) · [String p.27](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-price-she-could-not-name)

<!-- page -->

## Give me a number of places

Name a positive integer $h$. Take $m\ge64h^2$. I can rule out **every** cut from zero through $h$ as the largest actual charge. I need to exhibit only one rival.

At $j$ the rise is $f(j/m)-f((j+1)/m)$, except at $j=m-1$, where we use the probe in place of the endpoint. Leave that exception aside for the moment. Divide the charge in magnitude by the absolute central weight and by $25/m^2$. We must compare

$|v_j|(2j+1)/((1+25j^2/m^2)(1+25(j+1)^2/m^2))$.

Every candidate through $h$ scores at most $2h+1$.

**Try $j=2h$.** This is safely before the exception. In the product for $p_j$ the $i$th factor loses $(2i-1)/(m+i)$ from one. The loss on multiplying numbers in $[0,1]$ is at most the sum of their losses. The first $j$ odd numbers sum to $j^2$. Hence $m(1-p_j)\le j^2$. Put $p=mp_{2h}$ below.

$$
\forall m,h,p\in\mathbb R,\quad
(64h^2\le m\land m-p\le4h^2)\Rightarrow15m\le16p
$$

Then $r_{2h}\ge p_{2h}\ge15/16$ and $v_{2h}\ge2r_{2h}-1\ge7/8$. Both denominator factors at our trial are at most $17/16$ since $20(2h+1)\le m$. Its score is at least $(224/289)(4h+1)$, strictly above $2h+1$.[^cut_away]

**Here is a check on the arithmetic.** These are the maximizing indices, with the probe cut included in the contest.

~~~text
m                   8    9   16   32   64   128   512   2048
unit                0    0    0    0    0     0     0      0
actual              0    1    1    2    4     6    15     31
~~~

**When did they agree for the last time?** Try $m=1$ through 8 by the recurrence. Both maxima are at zero except at $m=2$, when the unit winner is one and the actual winner zero. At $m=8$ they agree. That alone gives us no date.

For $m\ge9$ the first neighbour has $v_1=2r_1-1\ge(m-1)/(m+1)\ge4/5$. Its rise divided by the central rise is $3m^2/(m^2+100)$. The product exceeds one.[^cut_after] So degree sixteen was the last agreement. We needed only one rival to certify it.

The gap in places grows beyond every bound. How far have I moved along the original ruler?

[^cut_away]: For half-degree $m$ at least $64h^2$ with $h$ at least one, a normalized response at $2h$ of at least $7/8$ in magnitude gives a larger Runge charge there than at any index from zero through $h$ with response of magnitude at most one. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_away) · [Which Ten? p.111](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-he-put-under-the-cover) · [Other End p.42](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-many-signals-must-i-try) · [String p.26](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#she-paid-me-back-to-the-penny)

[^cut_after]: For $m$ at least nine, a normalized magnitude $b$ at the first neighbouring cut with $(m+1)b$ at least $m-1$ satisfies $3m^2 b>m^2+100$. Thus its charge beats the centre when their rises have ratio $3m^2/(m^2+100)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_after) · [Which Ten? p.111](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-he-put-under-the-cover) · [Other End p.42](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-many-signals-must-i-try) · [String p.27](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-price-she-could-not-name)

<!-- page -->

## How much did the fold change the count?

We need an estimate good at all the cuts before we choose a winner. Keep $p_j,d_j,v_j$ from page 52. Put $t_j=(1-j/m)p_j$ for $0\le j\le m$. The binomial ratio gives $t_{j-1}=(1+j/m)p_j$. Thus their sum is $2p_j$ and their difference is $2jp_j/m$.

If all the $d$'s were one we should have $v_j=t_j$ exactly. For the real account compare $v_j$ with $t_j d_j$. Here $s,t$ are consecutive $t$'s, $a,b$ consecutive $d$'s and $v,w$ consecutive $v$'s.[^cut_remainder]

$$
\begin{gathered}
\forall v,w,p,s,t,a,b\in\mathbb R,\quad
(w=2pb-v\land2p=s+t)\\
\Rightarrow w-tb=s(b-a)-(v-sa)
\end{gathered}
$$

Pay $t_{i-1}(d_i-d_{i-1})$ for each step $i$ from one through $m-1$. Call the total $K$. The initial error is zero, so $|v_j-t_jd_j|\le K$ everywhere. The $t$'s decrease and the $d$'s increase from one, so $t_j(d_j-1)\le K$ too. It costs at most $2K$ to use $t_j$.

**What have we spent?** Up to $i\le m/2$ both denominators $a^2-i^2$ and $a^2-(i-1)^2$, now with $a=m-1/2$, are at least $4m^2/9$. Subtraction gives $d_i-d_{i-1}\le11i/m^2$. Also $\sum_{i=1}^m i t_{i-1}\le2\sum_{i=1}^m i p_i=m$, by the difference above.

For later steps use $t_j\le p_j\le\exp(-j^2/(2m))$. In each factor bound one minus its loss by the exponential of minus that loss and use $m+i\le2m$. Since $\lfloor m/2\rfloor\ge m/3$ and $d_{m-1}<2m$, the remaining cost is at most $2m\exp(-m/18)$.

Hence $K\le11/m+2m\exp(-m/18)$. We may use the same estimate whoever wins.

[^cut_remainder]: In the recurrence $v_i=2p_i d_i-v_{i-1}$ with $2p_i=t_i+t_{i-1}$, each step adds at most $t_{i-1}(d_i-d_{i-1})$ to the absolute discrepancy from $t_i d_i$ when $t_{i-1}$ is nonnegative and $d$ increases. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_remainder) · [Which Ten? p.110](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#22-did-the-worst-cut-do-it) · [Other End p.41](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#34-read-the-weights-from-the-right) · [String p.27](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-price-she-could-not-name)

<!-- page -->

## Farther by count, nearer by distance

Multiply the actual charges in magnitude by $m^{3/2}$ after dividing by the absolute central weight. Set $x=j/\sqrt m$. On each bounded range of $x$ the resulting scores approach

$50x\exp(-x^2)$

uniformly on the grid. Here are the two factors.

* In $\log p_j$ replace each $\log(1-u)$ by $-u$, with $u=(2i-1)/(m+i)$. On $j\le L\sqrt m$ the losses are eventually below a half. Each remainder is bounded by $2u^2$ by integration. Their sum and the cost of replacing each denominator by $m$ are both $O_L(j^3/m^2)$. Thus $p_j$ approaches $\exp(-x^2)$ there. The factor $1-j/m$ tends uniformly to one. Page 54 pays for replacing $|v_j|$ by $t_j$.
* The rise times $m^{3/2}$ is $25(2j+1)/\sqrt m$ divided by the two factors on page 53. They tend uniformly to one on this range.

**Could a winner escape?** Every rise is at most $25(2j+1)/m^2$, even for the shortened gap by the probe. The cost of $2K$ in the new units is at most $100K\sqrt m$, which tends to zero. The other part is bounded by $25(2x+1/\sqrt m)\exp(-x^2/2)$. The separate probe step vanishes on this scale too, by its formula on page 52 and $\binom{2m}{m}\ge2^m$.

The limiting curve has its unique maximum at $1/\sqrt2$, by differentiation. Try the nearest grid point. Outside any neighbourhood of that maximum there is a fixed loss on a sufficiently large compact interval. The tail estimate deals with the rest. Two errors tending to zero cannot keep paying for a fixed loss.[^cut_peak]

$$
\forall x,y,u,v,e\in\mathbb R,\quad
(v\le u\land u-x\le e\land y-v\le e)\Rightarrow y-x\le2e
$$

Every winning index $j$ therefore satisfies $j/\sqrt m\to1/\sqrt2$. Its radius $j/m$ tends to zero. On the folded ruler the distance $1-s_j$ is asymptotic to $1/m$. What would a clerk with a pencil of fixed precision be able to swear to?

[^cut_peak]: If two scores at every trial are within $e$ of their respective comparison values, a winner can trail the better comparison value by at most $2e$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_peak) · [Which Ten? p.111](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-he-put-under-the-cover) · [Other End p.42](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-many-signals-must-i-try) · [String p.27](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-price-she-could-not-name)

<!-- page -->

## 42. Name a day after which I may stop counting

On page 55 the index went to infinity and the distance went to zero. I should like to choose my accuracy **before** the next sheet arrives.

Name a positive integer $r$. I will give you a day after which the winning cut is more than $r$ places out and less than $1/r$ from the centre in radius. I also promise that if you use the ruler $s=1-2x^2$ and magnify the distance by $m$, you will be within $1/r$ of one. Take every positive half-degree $m$ in order. Keep every winner.

Start with $t_j=(1-j/m)p_j$ from page 54. Give the clerk the easier bill $B_j=(2j+1)t_j$ through $j=m$, including the terminal zero. He can find the maximum without computing a single binomial coefficient.

**Compare neighbours.** The binomial ratio gives $(m+j)t_j=(m-j)t_{j-1}$. Put $a=t_{j-1}$ and $b=t_j$.[^near_slope]

$$
\begin{gathered}
\forall m,j,a,b\in\mathbb R,\quad (m+j)b=(m-j)a\\
\Rightarrow(m+j)((2j+1)b-(2j-1)a)=2(m-2j^2)a
\end{gathered}
$$

Since $a>0$ for $1\le j\le m$, the winning indices are exactly those with $2j^2\le m\le2(j+1)^2$. At $m=128$ both seven and eight win.

Now look back at page 53. On the actual Runge bill at 128 **six** wins. Choosing between the two tied entries would have lost the answer.

I shall pay for replacing every entry. Only then will I choose the one to keep.

[^near_slope]: If $(m+j)b=(m-j)a$, then $(m+j)((2j+1)b-(2j-1)a)=2(m-2j^2)a$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_slope) · [Which Ten? p.116](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-does-a-central-interval-cost) · [Other End p.45](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#put-zero-on-the-account-first) · [String p.28](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#17-which-pins-did-we-agree-to-meet-at)

<!-- page -->

## A price good at every cut

Use $m\ge8$. Let $Q_j$ be the absolute charge in the units of page 53. At an ordinary gap it is $(2j+1)|v_j|g(j)g(j+1)$ with $g(x)=m^2/(m^2+25x^2)$. At either end gap with endpoints $x,y$ in grid units multiply the absolute response by $(y^2-x^2)g(x)g(y)$. Give P index $m$. My target is $m|Q_j-B_j|\le1500(2j+1)$.

**Pay in two ways.** The ratio on page 56 gives

$j t_{j-1}\le m(t_{j-1}-t_j) \le 2j t_{j-1}$ and $2j t_j\le m(t_{j-1}-t_j)$.

Summing gives $j^2t_j\le m(1-t_j)\le j(j+1)$. Also $j^4t_j\le4m^2$. Up to $j^2\le4m$ use the preceding bound. Later, $j^4(t_{j-1}-t_j)\ge4j^3t_{j-1}$ pays for the increase of the fourth power.[^near_fourth]

$$
\forall j\in\mathbb R,\quad 1\le j\Rightarrow j^4-(j-1)^4\le4j^3
$$

Through $2i\le m$, subtraction gives $m^2(d_i-d_{i-1})\le8i$ since $(2m-1)^2-4i^2\ge2m^2$. Later $3(i-1)\ge m$ gives $m^2t_{i-1}\le324$ by the fourth power. Use these in the remainder on page 54. Summing the two allowances gives

$m^2|v_j-t_jd_j|\le8m(1-t_j)+324(d_j-1)$ for $j<m$.

As $d_j\le2m$, this costs at most $656/m$ before scaling. Replacing $t_jd_j$ by $t_j$ costs at most $2/m$ through halfway by the second power, $648/m$ later by the fourth. The factors $g$ cost at most $25/m$ and $100/m$ on $t_j$, since $(j+1)^2t_j\le4m$.

At the two end gaps the multiplier is at most $2j+1$, and $mt_j\le4$. The absolute response at P is $t_{m-1}(2m-1)^2/(4m-1)\le324/m$. Both fit the target.

[^near_fourth]: For $j\ge1$ the increase $j^4-(j-1)^4$ is at most $4j^3$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_fourth) · [Which Ten? p.115](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#it-must-go-down-all-the-way) · [Other End p.47](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#now-start-with-the-missing-weights) · [String p.29](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#they-have-both-come-back-to-my-hand)

<!-- page -->

## Give me the timetable

The following calculation works on **any** bill meeting the target on page 57. Take $m\ge400000000$ and $k=\lfloor\sqrt{m/4}\rfloor$. Then $k\ge10000$ and $4k^2\le m\le5k^2$.

Try $k$. The loss estimate gives $t_k\ge2/3$, so $Q_k\ge k$. For any winner $j$ we have $2B_j\ge k$, since the error anywhere is at most 4500. Using first $t_j\le1$ and then $j^2t_j\le m$ gives $k\le6j$ and $jk\le6m$. Thus $j\le30k$ and $122t_j\ge1$. We have room to try both neighbours.

A rival $i$ satisfies $m(B_i-B_j)\le3000(i+j+1)$. At either neighbour the right side is at most $186000k$. If the rival's comparison value is higher, use the identity on page 56. The multiplier on the difference is at most $2m$. Both $t_{j-1}$ and $t_j$ are at least $1/122$.

Thus $2j^2-m$ and $m-2(j+1)^2$ are each at most $122\cdot186000k$. Adding $4j+2$ to the second and rounding up gives $|2j^2-m|\le23000000k$. Square this to obtain $(2j^2-m)^2\le11500000^2m$.[^near_clock]

**Here is the receipt.** Let $\mathcal{W}(m,j)$ mean that $j$ wins on the actual Runge bill, ties included. Use natural numbers, including zero.

$$
\begin{gathered}
\forall m,j,r\in\mathbb N,\quad
(1\le r\land(11500000r)^2\le m\land\mathcal{W}(m,j))\\
\Rightarrow(r<j\land rj<m\land 2rj^2\le(r+1)m\\
\land rm\le2rj^2+m)
\end{gathered}
$$

Indeed $k\le6j$, $j\le30k$ and the squared bound suffice. The [Lean proof](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Runge.lean) starts with the normalized recurrence. The timetable is extravagant. Page 53 is cheaper if you only need the count. This receipt gives a sufficient day. It does not date the last failure.

[^near_clock]: Given $(2j^2-m)^2\le C^2m$ and $m\ge(Cr)^2$ with $m,r>0$, one has $r|2j^2-m|\le m$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_clock) · [Which Ten? p.113](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#23-would-one-more-coefficient-do-it) · [Other End p.46](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#is-this-the-last-matching-report) · [String p.30](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#send-me-the-number-before-you-name-the-pin)

<!-- page -->

## Where did the half come from?

Try $1-t^2$. The two factors $g$ disappear on rescaling the drops by $m^2$. All the bounds on pages 57 and 58 still work. The signed total is zero from the first sheet onwards.

**Change the first power that costs anything.** Keep the same probe. Take a fixed bounded even signal, continuous at zero. For positive radii $u$ near zero suppose $-f'(u)\sim cp\,u^{p-1}$ with $c>0$ and $p>1$.

Set $x=j/\sqrt m$. The step price on bounded ranges of $x$ still approaches $e^{-x^2}$ in magnitude by page 55. Scale the drops by $m^{(p+1)/2}$. By the mean value theorem they approach $cp x^{p-1}$ uniformly there. The intermediate point in the new units is within $1/\sqrt m$ of $x$.

**Pay for the rest again.** The absolute error from page 54 may cost too much for high powers. Read the normalized sum from the outside. For $j<m$ the price is $1/w$ less the outer pair and the remaining pairs through $m-1$, where $w$ is the central weight. Multiplying the odd numerators in the central Lagrange product gives $|w|=\binom{4m}{2m}\binom{2m}{m}/(4^{2m}(2m-1))$. Thus $1/|w|\le(4m+1)(2m-1)2^{-m}$ by the largest binomial term. The outer pair costs at most $2m\,2^{-m}$, also paying for P.

The remaining sum alternates with decreasing magnitudes. Through $j+1\le m/2$ it costs at most $4e^{-x^2/2}$ by page 54 and $d_{j+1}\le2$. Farther out it costs at most $4m e^{-m/8}$. Near zero the scaled drop is bounded by a constant times $(x+1)^{p-1}$. Outside that neighbourhood exponential decay pays for any fixed power of $m$. This includes both end gaps.

At $y>0$ the derivative of $cp y^{p-1}e^{-y^2}$ has the sign of $p-1-2y^2$. Take $x$ to be the positive root.[^near_peak]

$$
\forall p,x,y\in\mathbb R,\quad 2x^2=p-1\Rightarrow
p-1-2y^2=2(x-y)(x+y)
$$

Thus the limiting charge has just one maximum. The fixed-loss argument on page 55 applies. Thus $j^2/m\to(p-1)/2$. A fourth power gives $3/2$.

[^near_peak]: At a positive root $2x^2=p-1$, the factor $p-1-2y^2$ equals $2(x-y)(x+y)$ and changes sign there for positive $y$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_peak) · [Which Ten? p.117](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#could-the-last-gap-win) · [Other End p.47](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#now-start-with-the-missing-weights) · [String p.31](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#ask-the-string-for-one-bit)

<!-- page -->

## What would a twelfth cost?

The index for a second power and the index for a fourth power both go out beyond every fixed number. Both radii go to zero. If you can afford to measure the radius only to a fixed positive allowance, a reply of zero will eventually do for either.

But now try the same allowance **after** folding and multiplying the distance by $m$. Put $u=2j^2/m$. To promise a twelfth in the magnified distance I need this conversion.[^near_scale]

$$
\begin{gathered}
\forall m,j,p,u\in\mathbb R,\quad
(0<m\land mu=2j^2\land 12(2j^2-m(p-1))\le m\\
\land12(m(p-1)-2j^2)\le m)
\Rightarrow(12(u-(p-1))\le1\land12((p-1)-u)\le1)
\end{gathered}
$$

For the Runge function or $1-t^2$ I can use the receipt on page 58 with $r=12$. Page 59 proves eventual success for $1-t^4$. It gives me no numerical date for that sheet. Supplying the inequality in this display on one day pays for just that day.

**Two cheaper experiments.** Keep the weights. Give the clerk $1-|t|$. Every ordinary drop is the same, the two outside drops are smaller, and the unit price wins at the centre alone from $m=3$ onwards. Counting no longer takes me away.

Instead give him $1-\max(t^2-1/4,0)$. All charges before index $\lfloor m/2\rfloor$ vanish. The probe step still has a nonzero price and a positive drop for $m\ge3$. The winning radius is at least $1/2-1/m$. Measuring no longer brings me home.

These observations used identical sample sites. It was the first drop the function would let me buy that changed.

[^near_scale]: If $m>0$, $mu=2j^2$ and $12|2j^2-m(p-1)|\le m$, then $12|u-(p-1)|\le1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_scale) · [Which Ten? p.118](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-would-i-charge-for-my-answer) · [Other End p.48](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#who-moved-the-crest) · [String p.30](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#send-me-the-number-before-you-name-the-pin)

<!-- page -->

## Thirteen steps out and ten steps back

If the index must eventually exceed every bound, may I retire a cut once the winner has passed it?

Here are two sheets. Put $z=t^2$, $G=1-z^2$ and

$F=G-z(1-4z)(1-16z/9)(1-z)T_7(1-2z)/32$.

They agree at radii $0,1/2,3/4,1$, every reading through degree four. Their coefficients through degree five also agree. The factor before $T_7$ has degree eight in $t$. At $t=\cos\theta$ the last factor is $-\cos(14\theta)$. No frequency below six can enter.

One sheet starts with a drop of order four and the other with $t^2/32$. At every degree from 22 on both predictions are exact.

![Charges on F divided by the largest magnitude on the same sheet. The first twenty-one cuts are shown. Each comparison includes every cut.](near-retreat.svg){width=96%}

**At degree 126 the largest charge on $F$ is at thirteen. At 128 it is at three.** On $G$ it stays at nine. The leads on $F$ over the next largest magnitudes, at twelve and two respectively, exceed 10608 and 2521 millionths of the winning magnitude.[^near_leads]

Write $\mathcal{C}(m,j,k)$ for the [integer test](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Packet.lean). It checks the total weight, both row lengths, both zero bills and strict winners $j,k$ on $F,G$. Clear weights by $(2m)!\,2^{2m}$ and heights by $288(2m)^{22}$.

$$
\mathcal{C}(63,13,9)\land\mathcal{C}(64,3,9)
$$

Replace nine by zero in the first test. The bills still balance but the cut at nine beats zero on $G$. The test fails. What receipt did I have for retiring three on $F$ that day?

[^near_leads]: If the lead over a rival exceeds 2521 millionths of a positive winning magnitude, errors of at most one thousandth of that magnitude in each estimate preserve the order. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_leads) · [Which Ten? p.119](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#let-me-choose-the-questions) · [Other End p.44](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#35-leave-the-coefficient-file-open) · [String p.32](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#a-rehearsal-without-the-receipt)

<!-- page -->

## 43. Can you send me my colour again?

We paid for three slips in §36. There was a white one if nothing arrived by 39, a grey one for 39 alone and a black one if 38 arrived. A remains possible. B is lost on black, on any receipt from 40 through 43, or on the combination of 39 and 44.

I kept the original slip. You took over the desk. Each day I pay you for keeping enough to answer correctly **however the remaining receipts come in**. I should like to add a small duty. Give me back the colour I sent.

Through 43 keep the slip, changing it to black as soon as any of 40 through 43 arrives. At 44 replace it with the final verdict A or AB, which you keep forever. Use no other store. I can check your answer but cannot put my copy in your drawer.

**Price the extra duty.** Fix the later receipts alike for all three original colours. Put originals in the same box when they leave the same record at the desk. If the desired answer is constant in every box you can give it back. In a complete finite file with a test for equal records, search for the first row with today's record and use its answer. If two answers occur in one box you cannot promise both.

Here equal records stay equal. A good day $d$ and **one pair** with unequal answers in the same box on the next day therefore settle the entire calendar.[^again_last] Call the day the pair meet $m$.

$$
\forall d,m,t\in\mathbb Z,\quad d+1=m\Rightarrow(t\le d\iff t<m)
$$

Check the two directions. A pair together before $d$ would still be together at $d$. Our pair together at $m$ will never be separated. The same argument works for one particular slip if you ask only about its box.

**Why keep three colours even once?** At 39, if you confused grey with white I could deliver just 44. You would owe two verdicts on the same record. If you confused black with either of the others I could deliver nothing. All three slips have earned their keep.

The instant 42 arrives, say, you can throw away all that work and keep answering me correctly for ever. Show me you can answer every future question. Have you shown me you can answer yesterday's?

[^again_last]: If equal records stay equal, recovery for every history on day $d$ and a pair with equal records but unequal targets the next day certify all days through $d$ and rule out every later day. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_last) · [Which Ten? p.121](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-day-did-you-lose-it) · [Other End p.52](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#may-i-see-the-terms-of-hire) · [String p.36](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#who-kept-the-fourth-slip)

<!-- page -->

## What did you know at forty-five?

I sent black. My copy of your drawer says black at 39, 40, 41, 42 and 43. From 44 on it says A. What was the last day you could have returned **any** of the three colours?

Let the first receipt among 40 through 43 arrive at $m$. All three colours went into one box that day. If none came, you had all three through 43. At 44 without the last receipt you join white and grey. With it you join grey and black. Either way the extra duty ends.

Here are all 32 choices for 40 through 44, counted once each. My diary survives every one.

| Last day | 39 | 40 | 41 | 42 | 43 |
|---|---:|---:|---:|---:|---:|
| Choices | 16 | 8 | 4 | 2 | 2 |

The auditor is willing to open three envelopes. Try to date the loss before opening the next one.

| Opened | Certified fact | Possible last days |
|---|---|---|
| 45 | 42 arrived | 39, 40, 41 |
| 46 | 40 was withheld | 40, 41 |
| 47 | 41 was withheld | 41 |

With $a,b,c$ recording arrivals at 40, 41, 42, write the alternatives for the last day $d$.[^again_receipts]

$$
\begin{gathered}
\forall a,b,c,d\in\mathbb Z,\quad
((a=1\land d=39)\lor(a=0\land b=1\land d=40)\\
\lor(a=0\land b=0\land c=1\land d=41)\\
\lor(a=0\land b=0\land c=0\land42\le d))\\
\Rightarrow (d=41\iff a=0\land b=0\land c=1)
\end{gathered}
$$

Leave out any one envelope and the date can change. We bought no evidence about 43 or 44. The last good day was 41. The pair met at 42. I could prove it at 47.

On the history with nothing after 39, black alone could be recovered forever. And if I ever give you my copy, the rule that kept the boxes together needs checking all over again.

[^again_receipts]: In the first-receipt rule for 40 through 43, last day 41 is equivalent to 40 and 41 absent and 42 present, whatever happened at 43. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_receipts) · [Which Ten? p.121](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-day-did-you-lose-it) · [Other End p.52](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#may-i-see-the-terms-of-hire) · [String p.36](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#who-kept-the-fourth-slip)

<!-- page -->

## May I charge for looking at forty-four?

Withhold 40 through 43. Let the old colours be equally likely. Try to give me a colour with **exactly the old distribution**, matching my copy as often as you can. You have the final verdict and fresh independent coins.

First I tell you what happened at 44.

| 44 | AB came from | A came from |
|---|---|---|
| Withheld | White or grey | Black |
| Delivered | White | Grey or black |

Pick uniformly from the box you see. Every original colour comes back a third of the time. Your chance of a match is $2/3$. Each box contributes $1/3$. Fix the coins and you can be right on at most one original in each box, so you have done as well as possible.

**Now cover just the receipt.** Leave the verdict in full view. You must use one rule and I shall check your distribution for each ending separately.

Take a single output colour, say grey. Write $u$ for the chance you send grey on seeing AB and $v$ for the chance on seeing A. You have to pass both rows of the table.[^again_blind]

$$
\forall u,v\in\mathbb R,\quad
(2u+v=1\land u+2v=1)\Rightarrow(3u=1\land3v=1)
$$

Every colour can take grey's place in the argument. Whatever verdict I show you, you must draw from all three colours uniformly. Your chance of a match has fallen to $1/3$.

The receipt did not tell you my colour. Reading it doubled your best chance of sending me that colour. You paid to find out **which two colours the verdict joined**.

Would you still pay the full fee if I agreed to check your two accounts together?

[^again_blind]: Checking a single output colour on both endings gives $2u+v=1$ and $u+2v=1$. These force $3u=3v=1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_blind) · [Which Ten? p.122](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#he-has-given-it-back-six-times) · [Other End p.49](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#36-could-you-do-it-again) · [String p.34](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#six-strips-from-the-station)

<!-- page -->

## One account for the two evenings

Choose whether to deliver 44 by a fair coin independent of the old colour. You still cannot see that receipt. I will count your colours **after mixing** the two evenings.

Let $(a,b,c)$ be the probabilities you send white, grey and black on AB. Use $(x,y,z)$ on A. The two verdicts are now equally frequent. Each column must add to $2/3$. White always leaves AB. Black always leaves A. Grey leaves each half the time.

Your chance of returning my colour is $(2a+b+y+2z)/6$. Pay for the two ways you could be wrong on sight, sending white on A and black on AB.[^again_pooled]

$$
\begin{gathered}
\forall a,b,c,x,y,z\in\mathbb R,\quad (0\le x\land0\le c\\
\land3(a+x)=2\land3(b+y)=2\land3(c+z)=2)\\
\Rightarrow(3(2a+b+y+2z)\le10\\
\land(3(2a+b+y+2z)=10\iff x=0\land c=0))
\end{gathered}
$$

Make six tickets for each verdict. On AB write four white and two grey. On A write two grey and four black. You get $5/9$.

![For each ending count every old colour with all six tickets. Read the two rows separately before adding.](again-tickets.svg){width=94%}

I have a particularly good wrong answer for the previous page. It gives me exactly twelve slips of each colour in thirty-six trials and twenty matches. Yet I get eight whites in eighteen trials on the first evening and four on the second. It fails both checks I originally asked for.

The three prices in matches per thirty-six are twelve with the separate checks, twenty with one common account and twenty-four with the receipt and the separate checks. Which change did I make to your instrument when I let you add the accounts?

[^again_pooled]: If two nonnegative rows $(a,b,c)$ and $(x,y,z)$ have corresponding entries summing to $2/3$, then $2a+b+y+2z\le10/3$, with equality exactly at $x=c=0$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_pooled) · [Which Ten? p.123](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#would-two-visits-settle-it) · [Other End p.49](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#36-could-you-do-it-again) · [String p.34](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#six-strips-from-the-station)

<!-- page -->

## 44. How many floors shall I order?

I have been quoted two prices for the same tower. The builder charges by the floor. He promises to catch every traveller, wherever she starts on the circle. She arrives at $x$ on floor one, then at $\{x+jz\}$ on floor $j+1$, in turns. His vane covers $[1-e,1)$. On the second estimate it covers $(1-e,1)$.

Take neighbouring fractions $p/a<r/b$ with positive denominators and $ar-bp=1$. Ask for $0<d=r-bz<e=az-p<1$. Put $N=a+b$. You may try $2/7,7/24$ with any $9/31<z<7/24$.

Buy $N$ floors. Of the first $N$ readings choose the least $u$, at index $i$. If $i<a$, go to $i+b$. Otherwise go to $i-a$. You are still in the building. The new reading $v$ is the old one diminished by $g=d$ in the first case and $g=e$ in the second, with a turn added if necessary.[^seam_cover]

$$
\begin{gathered}
\forall u,v,g\in\mathbb R,\quad
(0<g\land0\le u\land u\le v\land(v=u-g\lor v=u-g+1))\\
\Rightarrow(1-g\le v\land(v=1-g\iff u=0))
\end{gathered}
$$

The first estimate is enough. Only $i\ge a$ with $u=0$ can give the second builder trouble. In that case send her on to index $i+b$. She reads $1-d$, strictly inside. At most $b$ more floors will do.

Can either builder be beaten down?

[^seam_cover]: For the stated neighbours, if no strict hit occurs in the first $a+b$ observations, the start is $-iz$ modulo one for some $a\le i<a+b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_cover) · [Which Ten? p.124](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#25-which-twenty-four) · [Other End p.53](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#37-how-much-of-the-tower-got-wet) · [String p.38](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#would-a-lift-help)

<!-- page -->

## Take the top floor off

Stand on the circle at zero. Put down marks at $\{jz\}$ for $0\le j<N$. The indices in circular order are obtained by adding $a$ modulo $N$. Indeed $a,b$ have no common factor by the determinant. The first $b$ indices in **numerical** order send us forward by $e$ each, the other $a$ by $d$. Since $be+ad=1$ this tour goes round just once.

The mark numbered $N-1$ has an incoming gap $e$ and an outgoing gap $d$. Remove it. Where can I slide the vane so that the remaining floors all miss?

Put the excluded right edge $d/2$ of a turn beyond the absent mark. Write $x$ for that small advance.[^seam_sharp]

$$
\begin{gathered}
\forall d,e,x\in\mathbb R,\quad
(0<d\land d<e\land2x=d)\\
\Rightarrow(0<x\land x<e\land e<e+d-x)
\end{gathered}
$$

The absent mark is well inside the vane. Its predecessor is $e+x$ behind the right edge. Its successor is $d-x$ beyond it. Even with the left edge included, the entire vane fits inside the joined gap. Put the vane back in its old place by starting the traveller at $-(N-1)z-d/2$ modulo one.

She first touches on floor $N$. If you dislike balancing a vane on a point, here is a whole open interval of choices of length $d$ for the same bill. On the second estimate I shall have to be much more careful.

[^seam_sharp]: Under the same hypotheses, the start $-(a+b-1)z-d/2$ first meets the left-closed strip on observation $a+b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_sharp) · [Which Ten? p.125](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#the-slip-already-in-the-drawer) · [Other End p.54](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#keep-the-little-interval-still) · [String p.39](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#a-receipt-for-a-single-pin)

<!-- page -->

## Buy them one at a time

An open vane of width $e$ can still fit in each of the $b$ gaps of size $e$, with both edges on the marks. Name such a gap by its left index $k$, where $0\le k<b$. Its right index is $i=k+a$. To put that edge at zero start at $-iz$.

The first builder catches this traveller on floor $k+1$. His is the only marked point in the half-open vane. The second has yet to catch her.

![One of the long gaps. The next mark for this gap comes a full turn of the index list after its left neighbour.](seam-split.svg){width=96%}

Since $Nz=p+r+e-d$, mark $N+k$ enters this gap $e-d$ past its left end.[^seam_two_dates]

$$
\begin{gathered}
\forall e,d\in\mathbb R,\quad(0<d\land d<e)\Rightarrow\\
(0<e-d\land e-d<e\land(e-d)+d=e)
\end{gathered}
$$

The new marks enter different gaps in order of purchase. None can do the work of another. The second receipt therefore reads $N+k+1=i+b+1$. Choose $k=b-1$ to make the second builder put in his last floor.

How much was the edge worth? The taller building costs $b$ extra floors. Each traveller who had to wait at all for her **first** meeting waited $N$ extra floors. The builder and the traveller have both kept good accounts.

[^seam_two_dates]: At a start $-iz$ modulo one with $a\le i<a+b$, the first inclusive and strict hits are observations $i-a+1$ and $i+b+1$ respectively. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_two_dates) · [Which Ten? p.126](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#the-two-dates-on-each-complaint) · [Other End p.55](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#start-with-the-dry-part) · [String p.40](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#lay-the-string-along-the-gap)

<!-- page -->

## The floor on which you got the bill

Let $z=2-1/\log_2(3/2)$. The comparisons $3^{53}>2^{84}$ and $3^{41}<2^{65}$ give $9/31<z<7/24$. Use the neighbours $2/7,7/24$. The two prices for catching everyone are exactly 31 and 55.[^seam_deadlines]

I can send you the fraction caught to any number of places, or exactly, using ordinary length round the starting circle. From floor 31 on the answer is one on both estimates. Ask instead for the head count of starts still waiting on the second estimate after $n$ floors.

$$
\begin{gathered}
\forall n,i\in\mathbb Z,\quad
(31\le n\land n\le55\land7\le i\land i<31)\Rightarrow\\
(7\le n-24\land n-24\le31\land\\
(n\le i+24\iff n-24\le i)\land31-(n-24)=55-n)
\end{gathered}
$$

Twenty-four, twenty-three, down to one, then none. Every extra floor saved a traveller. None improved the fraction.

Suppose the only messages are the exact fractions each evening. I know the step and width from the start. The builder has sealed his choice of edge and opens the envelope on evening sixty. When can I certify that everyone **has** been caught?

On evening fifty-five, even with the envelope shut. If he shows me the left-closed vane on evening sixty I can then date completion to thirty-one. If he had shown it on the first evening I could have priced the whole building then. I should still have had to wait for the traveller on the last floor.

Take one inequality off the order. At $z=9/31$ the two gaps agree, $e=d=1/31$. The first thirty-one marks form a regular polygon. The fraction caught is still one. Start at zero. The open vane fits exactly between the last mark in circular order and zero. The whole polygon repeats. How many floors would you order now?

[^seam_deadlines]: Under the stated hypotheses every start is caught within $n$ observations precisely for $n\ge a+b$ with the left end included and $n\ge a+2b$ with it excluded. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_deadlines) · [Which Ten? p.127](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#did-eve-ever-join-the-queue) · [Other End p.56](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-comes-with-the-measurement) · [String p.37](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#19-will-you-take-it-taut)

<!-- page -->

## 45. Would you have had to leave a message?

On p.35 I was going home just after entering 37 receipts. I had to leave enough information for you to cross out B exactly when our rules permitted. At 39 it cost me three different slips.

Let me change one rule before either of us starts. You may demand that all the accounts still open describe **the same missing zeros**. I can leave the whole drawer of slips at home.

Use the weights and assumptions of §35. Call the common weight without the cosine factor $W$. Every positive ordinate $t$ and its reflection carry mass $2W(t)$. Set $z=\exp(it/20)$. Remove one lower mass per interval at the true position of the pair. Keep the excess, every repetition and the whole omitted tail. The centre costs nothing.

For B the [calculation](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/joint.md) at 37 gives these bounds, in units of $10^{-12}$.

| Integral against what is left | Bound |
|---|---:|
| $1$ | at least 224959978394 |
| $1-\cos(6t/20)$ | at most 73123755503 |
| $1+\cos(32t/20)$ | at most 55788433282 |
| $1-\cos(26t/20)$ | at most 6396526521 |

Twice the sum of the last three integrands less three is $|1-z^6+z^{32}|^2$. Write $M$ for the mass and $V$ for the sum of those three integrals. Here is the condition on any lower bound $l$ and upper bound $b$.[^exact_desk]

$$
\begin{gathered}
\forall M,V,l,b\in\mathbb R,\quad \\
(l\le M \land V\le b \land 3M\le 2V)\\
\Rightarrow 3l\le 2b
\end{gathered}
$$

We fall short by 404262504570. A can pay, as the producing curve witnesses under our assumptions. B is gone before the editor chooses any of the seven receipts. One possible message suffices on **every** day of the handover.

If you hire me to tell you which rows pass the old 98 tests, I still owe you the distinction between receiving 39 and receiving nothing. I can give the right answer about the zeros and fail the terms of my employment.

[^exact_desk]: If the three integrals sum to $V$ with $3M\le2V$, rounding $M$ down and $V$ up preserves this test. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_desk) · [Which Ten? p.128](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#26-how-soon-could-you-have-told-me-ten) · [Other End p.57](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#38-can-the-unmeasured-part-do-that) · [String p.41](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#20-how-much-calculation-does-the-string-need)

<!-- page -->

## May I have the equation back?

Give the stranger on p.15 the equation of the twist and the height intervals of §7. Even before looking at the four receipts of §10 we can settle the index.

Use $x=u/v$ in lowest terms, $v>0$, as on p.9. We know $d=118081$ divides $v$ and $df(x)$ is a square for $f(x)=4x^3-3x^2-316x+1156$. The cubic has no rational root since it has none modulo $d$ and $d$ is odd. Thus we can keep doubling a finite point.

**How much could we cancel?** The divisor $g$ in §8 divides $4p$, $p=117223$ prime. If $p\mid g$ then $p\nmid v$ by the leading term of $F$. The [residue check](https://github.com/Protonk/Dovetail/blob/main/experiments/twist_index.py) gives just two roots of $f$ modulo $p$, namely 7592 and 72734. Only $a=7592$ also zeros $F(x,1)$. There $f'(a)=0\bmod p$ and $f(a)/p=43107\bmod p$. Thus $f(x)=f(a)\bmod p^2$ throughout that class. Exactly one factor of $p$ is impossible in $df(x)$.

So $g\le4$ every time. Without the equation $(7592,1)$ really cancels 468892. Now complete two squares in the numerator.

$F=u^4/32+31(u^2-32v^2)^2/32+((220uv-1156v^2)^2+9184v^4)/220$.

Hence $F\ge M^4/32$ and $F>41v^4$. One doubling loses at most $\log128$ below $4h_x$. Sum the geometric series as on p.9, using the second bound on the first step. In the full height of §7 we obtain

$H\ge\log d+(\log(41/4)-(\log128)/3)/4>\log d>45/4$

since $(41/4)^3>128$, $\exp(1)<11/4$ and $11^{45}<4^{45}d^4$.

In the saturation of $K,T$, §9 and $D<619$ give this restriction.[^exact_index]

$$
\forall I\in\mathbb Z,\quad (1\le I \land 3\cdot45^2I^2<64\cdot619)\Rightarrow I=1 \lor I=2
$$

An even index makes $K,T$ or $K+T$ twice a point. Its height would exceed 45. All three are below 44.403. Thus $I=1$, and with the rank cap two we have the full group.

**Give back only the ruler.** Add to p.15 the lattice with the intervals of §7 and the old minimum $H>3.67$, withholding the equation. Put $Q=i^2+j^2$. Since the two diagonal entries are between 24 and 26 and the pairing has magnitude below three, $21Q<H(iK+jT)<29Q$ for $Q>0$.

If $7\mid I$, one of $(1,0),(0,1),(1,\pm1),(1,\pm2),(2,\pm1)$ gives a seventh multiple. These represent all eight lines modulo seven. Its seventh part has height below $145/49$, impossible. Receipt 2 now suffices for the date by §15.

It is still needed. Keep the same Gram matrix on $K,T$. Allow their lattice or enlarge it by $K/2$. Even there $Q\ge1/4$ off zero. The slips $(I,m)=(1,4),(2,8)$ give the same ratio and dates 8 and 16. The stranger of p.15 received neither the ruler nor the equation.

[^exact_index]: A positive integral index with $3\cdot45^2 I^2<64\cdot619$ is one or two. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_index) · [Which Ten? p.129](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-many-of-the-eight-did-you-need) · [Other End p.58](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#charge-the-square-before-rounding) · [String p.44](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#may-i-lift-the-string-off-a-joint)

<!-- page -->

## 46. The last time a twelfth failed

On p.60 I could supply a day for two sheets. On the fourth power I could only promise that such a day existed. Let the half-degree $m$ be the day. Count a failure if **any** winner $j$ has $12|2j^2-cm|>m$, with P numbered $m$.

| Sheet | $c$ | Last failure | $j$ | First safe forever | $j$ |
|---|---:|---:|---:|---:|---:|
| $1-t^2$ | 1 | 966 | 21 | 967 | 22 |
| $1/(1+25t^2)$ | 1 | 1969 | 30 | 1970 | 31 |
| $1-t^4$ | 3 | 3266 | 69 | 3267 | 70 |

On the last sheet try stopping at 3264. You have had ninety-one successes in a row. The [exact calculation](https://github.com/Protonk/Dovetail/blob/main/reports/exact-cuts/README.md) continues through 4095. A second count checks every cut, including P, and finds the same winners and ties. What lets us stop there?

**Come in from both ends.** Take $m\ge100$, $a=m-1/2$ as on p.52, $d_i=a^2/(a^2-i^2)$. Start $t_0=v_0=1$ and use $t_i=t_{i-1}(m-i)/(m+i)$, $v_i=(t_{i-1}+t_i)d_i-v_{i-1}$ for $1\le i<m$. I want a price between $t_j d_j$ and $t_j d_{j+1}$, strictly below the latter.

Put $E_i=v_i-t_i d_i$ and $\delta_i=t_{i-1}(d_i-d_{i-1})$. Then $E_i=\delta_i-E_{i-1}$. The $\delta_i$ rise then fall. Indeed with $A=a^2-1$ and $x=i^2$, clearing denominators gives $\delta_{i+1}\ge\delta_i$ just when

$(m-2x)(A-x)+(4m-2)x\ge0$.

This convex quadratic is positive at 0 and 1 and negative at $(m-2)^2$. It crosses once in the range. Starting at $E_1=\delta_1<\delta_2$ work forwards on the rise. On the descent work backwards from the far end. Each step uses the following subtraction.[^exact_turn]

$$
\begin{gathered}
\forall x,d,b\in\mathbb R,\quad \\
(0<x \land x<d \land d\le b)\\
\Rightarrow 0<d-x \land d-x<b
\end{gathered}
$$

So $E_i>0$ for $1\le i<m$ provided $0<E_{m-1}<\delta_{m-1}$. Then $E_j<\delta_{j+1}$, just the strict inequality we wanted.

[^exact_turn]: If $0<x<d\le b$, the reversed recurrence gives $0<d-x<b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_turn) · [Which Ten? p.130](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-of-the-winning-place-do-i-need) · [Other End p.58](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#charge-the-square-before-rounding) · [String p.42](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-fifth-appointment)

<!-- page -->

## Watch the two shortened gaps

The absolute central weight on p.59, the sign $(-1)^{m-1}$ of that weight and $t_{m-1}=2/\binom{2m}{m}$ let us read $v_{m-1}$ from the outside. The weights before inserting the probe sum to one. Take off the outer pair as on p.52.

$\displaystyle\frac{v_{m-1}}{t_{m-1}}=\frac{(2m-1)4^{2m}}{2\binom{4m}{2m}}-\frac{a^2}{m^2-a^2}$.

For $n\ge1$, $\sqrt{n+1}\le4^n/\binom{2n}{n}\le2\sqrt n$ by induction using the ratio $(2n+2)/(2n+1)$. Thus the displayed ratio lies between $2m$ and $3m^{3/2}$. Also $m-1<d_{m-1}<m$ and $d_{m-2}<m/2$. Hence

$\delta_{m-1}/t_{m-1}>(2m-1)(m/2-1)>3m^{3/2}$.

This proves the missing endpoint estimate. We now have $t_jd_j\le v_j<t_jd_{j+1}$ for $0\le j\le m-2$.

**Multiply by the drop.** On an ordinary gap the magnitude is $v_j D_j$ up to a common positive factor. Take $D_j=(j+1)^p-j^p$ for powers $p=2,4$. For Runge take $(2j+1)/[(m^2+25j^2)(m^2+25(j+1)^2)]$. We have suppressed the same positive factor on every gap of a sheet.

On $[m-1,a]$ and $[a,m]$ use the corresponding shorter drops. Each is at most twice $D_{m-3}$ by the derivative ratio $(m/(m-3))^3<2$ and the decreasing Runge multiplier. Both responses are below $3m^{3/2}t_{m-1}$, including P at $t_{m-1}a^2/(m^2-a^2)$. Both lose to $m-3$ since $t_{m-3}=(m-1)(2m-1)t_{m-1}$.

For neighbours write $x,y$ for the two charges. Use magnitudes throughout. To prove a strict rise compare the upper estimate $b$ on the first with the lower estimate $c$ on the second.[^exact_strict]

$$
\forall x,b,c,y\in\mathbb R,\quad (x<b \land b\le c \land c\le y)\Rightarrow x<y
$$

Even equality of the estimates pays for the rise.

[^exact_strict]: A strict upper estimate on the first charge suffices even if it equals the lower estimate on the second. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_strict) · [Which Ten? p.129](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-many-of-the-eight-did-you-need) · [Other End p.58](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#charge-the-square-before-rounding) · [String p.41](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#20-how-much-calculation-does-the-string-need)

<!-- page -->

## How much room is there for a tie?

Write $(c,B,C)=(1,2,0),(1,2,25),(3,4,1)$ in the order of the table on p.72. Every winning $j$ for $m\ge100$ satisfies

$2j^2<cm+2B,\qquad 2(j+1)^2>cm-2C$.

For $1\le k\le m-2$ put $x=k^2$. The magnitude strictly rises from $k-1$ to $k$ if $(m-k)D_k\ge(m+k)D_{k-1}$. The estimates share the factor $d_k$. Clear denominators. The differences have the signs of

* $m-2x$,
* $(m-2x)(m^2+25(x+1))-50x(2m-1)$,
* $(6x+1)m-4x(x+1)$.

All are nonnegative through their respective $x\le cm/2-C$. On the fourth power use $4(x+1)\le6m$.

**Coming down**, it suffices that $(m-k)D_k d_{k+1}<(m+k)D_{k-1}d_{k-1}$. Substitute $d$ and multiply out. With $A=a^2-1$, sufficient tests from $x\ge cm/2+B$ are

$(2-m/x)(A-x)>4m$ for the square and Runge,

$(4-6m/x)(A-x)>8m$ for the fourth power.

Both left sides are concave in $x$. At the lower end $A-x>0.97m^2$ and the first factors are $4/x$ and $16/x$. At $x=(m-2)^2$, $A-x>2.95m$ and $m/x<0.011$. Runge only decreases the ratio on the square. This proves the claim, including ties.

For $m\ge4096$, $|2j^2-cm|\le4\sqrt{cm/2+B}+2+2C\le5\sqrt m+4\le81\sqrt m/16$. Put $e=|2j^2-cm|$.[^exact_clock]

$$
\begin{gathered}
\forall m,e,r\in\mathbb R,\quad \\
(0\le m \land 0\le e \land 0\le r \land 256e^2\le 6561m \land 26r^2\le m)\\
\Rightarrow re\le m
\end{gathered}
$$

Thus $m\ge\max(4096,26r^2)$ buys $1/r$ for every positive integer $r$. At twelve we need only check the first 4095 days. A winning cut on the last bad day is the other half of each date on p.72.

[^exact_clock]: For nonnegative $r,e,m$, $256e^2\le6561m$ and $26r^2\le m$ give $re\le m$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_clock) · [Which Ten? p.130](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-of-the-winning-place-do-i-need) · [Other End p.60](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#a-drawing-with-a-price-for-every-ray) · [String p.42](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-fifth-appointment)

<!-- page -->

## 47. Did I need a fair coin?

Look again at the clerk on p.65. Give him equal numbers of old white, grey and black slips. White always leaves AB, black always leaves A. Let a fraction $p$ of grey leave AB. Have him use a fixed table, with the same number of numbered tickets tried on **every** slip. He sees the verdict and the ticket.

In one output column let $u$ be the fraction of tickets returning that colour on AB and $v$ the fraction on A. To give me back the old numbers of slips he needs $(1+p)u+(2-p)v=1$. Change the fraction of grey leaving AB and test again with the same table.[^exact_mixture]

$$
\begin{gathered}
\forall p,q,u,v\in\mathbb R,\quad \\
(p\ne q \land (1+p)u+(2-p)v=1 \land (1+q)u+(2-q)v=1)\\
\Rightarrow 3u=1 \land 3v=1
\end{gathered}
$$

Two different mixtures already cost him the full fee on p.64. Each verdict must return each colour one third of the time. A third of all returns match. Choose the ticket count divisible by three to attain it.

**Keep just one mixture.** As on p.65 use $(a,b,c)$ for the three fractions on AB and $(x,y,z)$ on A in order white, grey, black. In units of one colour we have $a+pb+(1-p)y+z$ matches. Put $b=1-a-c$ and $y=1-x-z$. That leaves $1+(1-p)(a-x)+p(z-c)$.

Solve the white and black column equations for $a,z$. Divide by three to get the fraction of all slips matched.

$\displaystyle\frac59+\frac{2(2p-1)^2}{9(1+p)(2-p)}-\frac{(1-p)x}{1+p}-\frac{pc}{2-p}$.

Take the two rows $(1,p,0)/(1+p)$ and $(0,1-p,1)/(2-p)$. They fit all three columns and attain the upper bound. Clear denominators to make tickets. Every fraction made by a finite pile of slips is rational.

It is exactly the half and half mixture that makes his best return smallest. I could have ordered the deliveries myself. If I order that same mixture twice he can use the six tickets on p.65 again. If I change even one grey delivery in one direction, while keeping the numbers of original colours, he cannot pass both counts with those tickets.

[^exact_mixture]: Matching a colour count for two distinct grey fractions by the same two entries forces both entries to be one third. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_mixture) · [Which Ten? p.131](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#two-visits-without-drawing-lots) · [Other End p.59](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#keep-the-totals-and-lose-the-pairings) · [String p.43](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-attendant-hands-back-ten-pins)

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
