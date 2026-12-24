# Start at the Other End

*Running integrals, vanishing moments and the rank of an elliptic curve*

Adam (<adam@adampunk.com>)

## Abstract

Two observers integrate the same signal, one from each end. Each integrates the result again. After each pass a third person chooses where to compare their answers. For the signal obtained from the local point counts of an elliptic curve, the number of consecutive agreements from the start is the order of vanishing of its $L$-function at one. The rank assertion of Birch and Swinnerton-Dyer says that this is the number of independent real additive readings on the rational points.

We allow the person choosing the meeting place to see both answers first. They cannot conceal the first disagreement. They can conceal it from a later reader. After $d$ pages are lost we recover the first missing comparison at $d+1$ positions on the next page, provided every earlier comparison gave equality. For arbitrary finite signed impulses this many positions can be necessary even if the reader gets both totals each time.

---

Where must we agree to meet tomorrow if we are to be permitted to forget whether we met today?

Write these ten numbers in a row.
$$
0\quad 1\quad 2\quad 3\quad 4\quad 5\quad 6\quad 7\quad 8\quad 9
$$
Take three neighbours. Add the outside two and subtract twice the middle one. Start at the left and move one place at a time. You get eight zeros.

I have two more answers for you. They are $-10$ and $10$. What did I write after the nine?

| First | Middle | Last | Answer |
|---:|---:|---:|---:|
| $7$ | $8$ | $9$ | $0$ |
| $8$ | $9$ | $0$ | $-10$ |
| $9$ | $0$ | $1$ | $10$ |

Here is a reason to write zero. On the curve
$$
E\colon y^2+xy=x^3-x^2-79x+289
$$
take the four points, in order,
$$
P_1=(-10,7),\quad P_2=(-9,19),\quad P_3=(-8,23),\quad P_4=(-7,25).
$$
Start at $S=-5P_1-10P_3$. Keep adding $D=2(P_3-3P_2)$. At 5 and 11 we stay at the point at infinity $O$. At 17 we stay at $(7,7)$. At 13, read from the left.
$$
O,\ (6,8),\ (4,3),\ (3,3),\ (8,11),\ (7,3),\ (8,7),\ (3,7),\ (4,6),\ (6,12),\ O,\ (6,8).
$$

Write under each point the number of the first visit at which you saw it. That gives my answers.

Write the number of the visit you are making. That gives two more zeros.

**Could we try a longer clock?** Let the numbers on a clock be arbitrary reals. If every triple gives zero, the change from one number to the next is constant. Go round once. All those changes add to zero, so the constant is zero. On a clock of *any* length, taking one difference and taking two differences have exactly the same inputs on which they return all zeros.

On a line the instruction “add one” will obey the second test forever and fail the first test at every step.

I should like to write 10 under that second $O$ without keeping a count of my visits. May I get the 10 from the point itself?[^period_rival]

[^period_rival]: A common period permits two distinct steps with identical records at every visit. With steps 1 and $1+m$ for period $m>0$, even their squares differ. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#period_rival) · [Which Ten? p.1](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-ten) · [How Deep? p.18](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#17-which-way-did-i-go)

<!-- page -->

## 1. A number on each point

At 13 I cannot. Even the four replies together have returned. Give me the rational point.

I want a real number $F(P)$ at every rational point. Adding $Q$ must change the number by the same amount wherever I start. Set $F(O)=0$. Starting at $O$ tells me the amount. Thus
$$
F(P+Q)-F(P)=F(Q).
$$
Conversely every such function does the job. Along our walk I can read $F(P)-F(S)$. It remains to arrange $F(D)=1$.

**How much freedom have I got?** By [Mordell's theorem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=1), for any elliptic curve $C$ over the rationals,
$$
C(\mathbb Q)\simeq \mathbb Z^r\oplus T,\qquad T\ \text{finite}.
$$
If $mP=O$ for some positive $m$, then $mF(P)=0$. The reading vanishes on $T$. On the $r$ generators of the free part we may write arbitrary real numbers. Addition gives all the other readings uniquely. The space of instruments therefore has dimension $r$, the rank.

Here are four points at which we may write whatever we like. Put $U=3P_1+P_2+P_4$ and $V=2P_1+P_2+P_3$. At each prime identify two points when their difference is a double. Write 0 for the class of a double.

| Point | At 17 | At 5 | At 11 |
|---|:---:|:---:|:---:|
| $P_1$ | $A$ | 0 | 0 |
| $P_2$ | $B$ | 1 | 0 |
| $U$   | 0 | 1 | 1 |
| $V$   | 0 | 0 | 1 |

One can [list the doubles](https://github.com/Protonk/Dovetail/blob/main/experiments/directions.py) by adding each point to itself. At 17 we find
$$
O,\ (1,2),\ (1,14),\ (2,16),\ (4,3),\ (4,10).
$$
Neither $(7,7)$ nor $(8,2)$ nor their sum $(6,16)$ is on that list. Thus $A,B$ are independent modulo doubles.

The group at 3 has order seven. Good reduction there is injective on rational 2-torsion, so $T$ has odd order and consists of doubles. In a relation modulo $T$, reading 17 forces the first two coefficients even. Now read 5 and then 11. All four coefficients are even. Divide in the free quotient and repeat. Only the zero relation survives.

The four integer vectors in the free part are consequently independent over the reals, by row reduction over the rationals. Extend them to a basis of $\mathbb R^r$. Put $0,0,0,1/2$ on the displayed four and zero on any added vectors. Restrict the resulting linear function to the free part. We have
$$
 D=2V-4P_1-8P_2,\qquad F(D)=1,\qquad F(P_3)=1/2,\qquad F(S)=-5 .
$$
At the second $O$ read $5-(-5)=10$. We used free coordinates to prove the reading exists. In §13 we shall read any rational point without being given those coordinates.

The finite observations that could never display this reading helped prove we could have it.

<!-- page -->

## 2. Use the three weights again

Put one unit at $-1$, take two away at 0 and put one at 1. Call this signal $p$. It consists of three impulses. Anywhere else there is nothing to add.

Start well to the left with a total of zero. Move to the right. Pass $-1$ and the total becomes 1. Pass 0 and it becomes $-1$. Pass 1 and it becomes zero again.

I start well to the right with zero. Moving to the left I **subtract** what I pass. Between 0 and 1 I have $-1$. Between $-1$ and 0 I have 1. Even at a mark we can agree. Give the impulse there to the traveller from the left. I will subtract it as soon as I move past it.

![The height of an impulse gives the amount to add. On the next pass we add signed areas.](tent.svg){width=100%}

Now cover up the three impulses. Each of us keeps the entire graph of our own running total. On the next pass start again from our respective ends and accumulate signed area under that graph.

Approaching 0 from the left, you have accumulated a rectangle of area 1. Approaching it from the right, I have subtracted a rectangle of area $-1$. The two drawings of the tent agree everywhere.

**Once more.** Cover the rectangles. Start from our respective ends of the tent. Stop at zero.

| Pass | From the left | From the right | Left less right |
|---:|---:|---:|---:|
| 1 | $-1$ | $-1$ | $0$ |
| 2 | $1$ | $1$ | $0$ |
| 3 | $1/2$ | $-1/2$ | $1$ |

I propose that we meet somewhere else.

Suppose we meet at $x$. You have the area of the tent to the left of $x$. I have the negative of the area to its right. The difference is the area of the whole tent, wherever you put $x$.[^equal_changes]

If we go all the way through, you finish with 1 and I finish with $-1$. Can either of us still make a fourth pass? At my starting end my own third total is still zero. At yours so is yours. We can both start again.

[^equal_changes]: Adding the same amount to two readings preserves their difference. Every pair with the same difference arises this way. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#equal_changes) · [Which Ten? p.98](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-the-thirty-seventh-line-say) · [How Deep? p.27](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#26-can-both-of-your-measurements-be-wrong)

<!-- page -->

## 3. Let me choose where we meet

Each observer draws one graph on each page of a notebook. Page one holds the first running total. On every new page they integrate their own preceding graph.

I choose one position per pass, after seeing both graphs if I wish. A reader gets just the page number and whether the two values there agree. The reader gets every report in order. I may move the meeting place each time.

For a continuous input $H$ write $A_0=B_0=H$. For $k\ge0$ set
$$
 A_{k+1}(x)=\int_{-\infty}^x A_k(u)\,du,\qquad
 B_{k+1}(x)=-\int_x^\infty B_k(u)\,du.
$$
The minus sign makes both derivatives point the same way. Write $D_k=A_k-B_k$ for the gap on pass $k$. We count from pass one.

Finite impulses work too. On pass one use the sums over $u\le x$ and $u>x$ with the signs above. Thereafter use the integrals. We assume absolute integrability with all polynomial weights for the original input. This suffices at every fixed position, as the formula below shows.

**One comparison per pass.** If my first $n$ reports all say equal, the two graphs agree everywhere on each of those passes. If my next report says unequal, they differ everywhere on that pass.

Indeed $D_1$ is the total input, independent of position. For $k\ge1$ and any $x,y$,
$$
 D_{k+1}(y)-D_{k+1}(x)=\int_x^y D_k(v)\,dv .
$$
Whenever a gap vanishes everywhere the next gap is constant. One reading decides whether that constant is zero. This proves both assertions by induction. The choice of the next position never entered the proof. [`Dovetail.Meeting`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Meeting.lean) uses just this transfer of agreement.

**Lose one page.** For the tent $D_3=1$. Thus $D_4(x)=x+D_4(0)$. The input is symmetric. On pass three reflection interchanges the graphs and reverses the sign. On pass four the sign reverses again, so $D_4(0)=0$. In fact we both have $1/6$ there.

I can publish three truthful agreements, on passes one, two and four. A reader who knows we used the three impulses can even tell where I chose to meet on pass four. A reader who knows only that we used an even signal and agreed twice cannot infer what was on the third page.

For example, I could have started with no impulses at all. This also gives three agreements on the published pages, and would have given a fourth on the missing one. In §9 both candidate inputs will be nonzero.

**What was spent?** Neither observer was allowed to reset a total at a convenient interior position. Adding 1 to my third graph would make it agree with yours. It would also give me 1 all the way out to $+\infty$, where I need to start my next integral.

<!-- page -->

## 4. What is left on a page?

Follow a single unit put down at $u$. To the right of $u$ it contributes 1 to the first total from the left, $x-u$ to the second, $(x-u)^2/2$ to the third. On the other side the traveller from the right gets $-1$, then $-(x-u)$, then $-(x-u)^2/2$.

Write $d\mu(u)=H(u)\,du$ for a continuous signal. For impulses read $\int f\,d\mu$ as the sum of each weight times $f$ at its position. Superposition gives, for $k\ge1$,
$$
\begin{aligned}
 A_k(x)&=\int_{u\le x}\frac{(x-u)^{k-1}}{(k-1)!}\,d\mu(u),\\
 B_k(x)&=-\int_{u>x}\frac{(x-u)^{k-1}}{(k-1)!}\,d\mu(u),\\
 D_k(x)&=\int_{\mathbb R}\frac{(x-u)^{k-1}}{(k-1)!}\,d\mu(u).
\end{aligned}
$$
The power zero is 1, including at a mark. Integration of the single contribution proves the next formula on each side. For a fixed $x$ the same calculation with absolute values is bounded by the integral of $(|x|+|u|)^{k-1}/(k-1)!$ against the absolute input. This justifies changing the order of integration.

Each individual graph can have corners. **The gap is a polynomial.** Put $m_j=\int u^j\,d\mu(u)$. The first three gaps are
$$
m_0,\qquad xm_0-m_1,\qquad \tfrac12 x^2m_0-xm_1+\tfrac12m_2 .
$$
Agreement on pass one sets $m_0=0$. Agreement also on pass two sets $m_1=0$. In general, if $m_0,\ldots,m_{r-1}$ vanish and $m_r\ne0$, we agree $r$ times. The next gap is the nonzero constant $(-1)^r m_r/r!$. This includes $r=0$.

**Try an arbitrary polynomial.** Feed a polynomial $q$ through the filter
$$
 (\mu*q)(x)=\int q(x-u)\,d\mu(u).
$$
For our three impulses this is $q(x+1)-2q(x)+q(x-1)$. Every line disappears. The square $x^2$ comes back as 2.

In general, if the first nonzero moment is $m_r$, exactly the polynomials of degree below $r$ disappear, including the zero polynomial. Indeed a leading term $a x^d$ with $d\ge r$ contributes $a\binom dr(-1)^r m_r x^{d-r}$. No lower power can cancel it. Thus the space of invisible polynomials has dimension $r$. We can measure it by running the integrals.

<!-- page -->

## 5. Make the signal from the curve

Return to 13. We saw ten points. Substitute $x=0,\ldots,12$ in $(2y+x)^2=4x^3-3x^2-316x+1156$. Count the square roots and include $O$. We get 20. Which ten we visited drops out of the next measurement.

For an elliptic curve $C/\mathbb Q$ of conductor $N$, at each good prime $p$ put $a_p=p+1-\#C(\mathbb F_p)$, counting $O$. Here are two of the [point counts](https://github.com/Protonk/Dovetail/blob/main/notes/directions-run.txt) on our curve $E$.

| $p$ | $\# E(\mathbb F_p)$ | $a_p$ | $a_{p^2}$ |
|---:|---:|---:|---:|
| 13 | 20 | $-6$ | 23 |
| 17 | 24 | $-6$ | 19 |

Can we interchange the two sixes? We still need to know which prime to subtract when computing $a_{p^2}=a_p^2-p$.[^prime_square]

Start with $a_1=1$. Multiply on coprime arguments, so $a_{13\cdot17}=36$. For $j\ge1$ at a good prime use
$$
a_{p^{j+1}}=a_p a_{p^j}-p a_{p^{j-1}} .
$$
At bad primes take $a_p=1,-1,0$ for split multiplicative, nonsplit multiplicative and additive reduction, respectively, and $a_{p^j}=a_p^j$ for $j\ge1$. These are the coefficients of the [full $L$-series](https://wstein.org/books/bsd/bsd.pdf#page=12). On $E$, $N=234446$ and the bad coefficients are $a_2=-1$, $a_{117223}=1$.

**Where is the centre?** Give coefficient $a_n$ the weight $t e^{-nt}$. Set
$$
 c=\frac{2\pi}{\sqrt N},\qquad t=c e^u,\qquad
 H_C(u)=t\sum_{n\ge1} a_n e^{-nt}.
$$
A step of one on the paper multiplies $t$ by $e$. Moving from $u$ to $-u$ replaces $t$ by $c^2/t$. This choice of zero has an arithmetic consequence.

By modularity, the [weight-two form attached to $C$](https://wstein.org/books/bsd/bsd.pdf#page=13) satisfies the [Fricke relation](https://arxiv.org/pdf/1608.06423#page=9). With $f(y)=\sum a_n e^{-cny}$ and root number $w=\pm1$, this reads
$$
 f(1/y)=w y^2 f(y),\qquad H_C(-u)=wH_C(u).
$$
Indeed take $y=e^u$. At $-u$ we get $(c/y)f(1/y)=wcyf(y)$. The factor $t$ has absorbed both powers of $y$ in the reflection. To calculate far to the left we may start at the other end.

Indeed $|a_n|\le d(n)\sqrt n\le 2n$ by the Euler factors and Hasse's bound, with $d(n)$ the number of divisors. On the right $|H_C(u)|\le 2t e^{-t}/(1-e^{-t})^2$. Reflection supplies the other tail. Even after multiplication by $e^{b|u|}$ for any fixed real $b$, both tails are integrable.

[^prime_square]: With a common trace $a$, moving from prime $p$ to $q$ changes the square-index coefficient $a^2-p$ by $p-q$ and the power trace $a^2-2p$ by $2(p-q)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#prime_square) · [Which Ten? p.3](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-does-the-l-series-count) · [How Deep? p.36](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#35-were-the-receipts-really-that-expensive)

<!-- page -->

## 6. How many passes?

Before integrating, turn up the right side by multiplying the signal at $u$ by $e^{zu}$. For real $z>0$ the left side is attenuated. Measure the total
$$
 g(z)=\int_{\mathbb R} e^{zu} H_C(u)\,du .
$$
The tail estimate on the preceding page permits differentiation under this integral to every order, locally uniformly for complex $z$. It gives $g^{(j)}(0)=m_j$. At $z=i\omega$ we get the Fourier transform with the positive sign in the exponential.

Try the filter of §4 on a single frequency $q(x)=e^{i\omega x}$. The output is the same wave multiplied by $g(-i\omega)$. For the three impulses the multiplier is
$$
 e^{i\omega}-2+e^{-i\omega}=-4\sin^2(\omega/2).
$$
It has a double zero at frequency zero. A first difference gives $e^{i\omega}-1$, with a simple zero. On the clock at 13 only frequencies satisfying $e^{10i\omega}=1$ give single-valued waves. Among those frequencies the two tests erase exactly the same waves. On the line we can vary the frequency continuously and measure the order of the zero.

**Identify the total.** Initially take $\operatorname{Re}z>1$. Substitute $t=ce^u$, so $du=dt/t$, and integrate each exponential.
$$
\begin{aligned}
g(z)&=c^{-z}\sum_{n\ge1}a_n\int_0^\infty t^z e^{-nt}\,dt\\
    &=c^{-z}\Gamma(1+z)\sum_{n\ge1}\frac{a_n}{n^{1+z}}\\
    &=c^{-z}\Gamma(1+z)L(C,1+z).
\end{aligned}
$$
Our bound $2n$ suffices for absolute convergence here. Analytic continuation gives the identity at the centre. We have avoided summing the Dirichlet series there. The multiplier of $L$ is 1 at zero. The function is not identically zero since $a_1=1$ and the Dirichlet series tends to 1 far to the right.

**Two answers to one count.** Write $\rho$ for the order of $L(C,s)$ at $s=1$. The first nonzero moment has index $\rho$. Thus for *any* sequence of meeting places, the first unequal report is on pass $\rho+1$. It gives a gap of $(-1)^\rho g^{(\rho)}(0)/\rho!$. The comparison uses actual equality of the two real numbers.

[Birch and Swinnerton-Dyer's rank assertion, as stated by Wiles](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2), now reads as follows.

> On every elliptic curve over the rationals, the number of independent real additive readings on rational points equals the number of consecutive agreements from the start.

Equivalently it equates the dimensions of two spaces, the additive readings in §1 and the polynomials erased by $H_C$ in §4. Omitting finitely many Euler factors as in the Clay statement preserves $\rho$. At one each omitted good denominator is $\#C(\mathbb F_p)/p>0$ and each bad one is $1-a_p/p>0$. Use the full series for the signal and the size of a gap.

The two dimension calculations can be made separately. OpenAI presents a proof of rank equality in [Theorem 1.1 of its 19 December 2026 preprint](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1). Equality of dimensions assigns no particular polynomial to a particular rational direction.

<!-- page -->

## 7. A curve we can finish twice

Take $C\colon y^2+y=x^3+x^2-2x$, of conductor 389. Try to obtain the first unequal report without looking at any rational points except $O$.

The discriminant is 389 and $c_4=112$ is a unit there. We have multiplicative reduction at 389 and good reduction elsewhere. Counting on the singular fibre gives $a_{389}=1$. The [local sign](https://arxiv.org/pdf/2303.07883#page=5) is $-1$ there and $-1$ at infinity, so $w=+1$.

**A small total.** Here are the two intervals obtained in the [first calculation](https://github.com/Protonk/Dovetail/blob/main/notes/first-run.txt), converted from the half-coefficients used in that calculation.
$$
 -8\cdot10^{-6}\le g(0)\le 10\cdot10^{-6},\qquad
 0.743782\le g''(0)/2\le0.775164 .
$$
We cannot sign the very first report from these inequalities. Yet the second one already rules out agreement everywhere through pass three. For that would require $m_2=0$.

How can one do the first measurement on a laptop? Reflect the left half onto the right, then use $dt=t\,du$. The two sides contribute equally, giving
$$
 g(0)=2\int_c^\infty \sum_{n\ge1} a_n e^{-nt}\,dt
     =2\sum_{n\ge1}\frac{a_n}{n}e^{-nc}.
$$
After 48 terms we can bound what is left by a geometric series. The resulting interval still includes zero. What would permit us to report equality?

For a semistable curve [Wuthrich, §2, p.4](https://arxiv.org/pdf/1608.06423#page=4) bounds the denominator of $L(C,1)/\Omega^+$ by 24, with $\Omega^+$ the least positive real period. On the arc $1\le x\le2$ with $2y+1>0$,
$$
 0<2y+1=\sqrt{4x^3+4x^2-8x+1}\le\sqrt{33}<6 .
$$
This arc continues to infinity. Its integral of $dx/(2y+1)$ exceeds $1/6$ and is less than the period of that real component. Hence a nonzero $|g(0)|=|L(C,1)|$ would exceed $1/144$. Our first interval excludes that possibility. We can sign the first report.

Reflection kills the first moment. Put $C_2=g''(0)/2$. The first two gaps are zero and the third is $C_2$ everywhere. The two intervals have now settled the question.

**Count directions separately.** Take $(0,0)$ and $(1,0)$. Their sum is $(-2,-1)$. The first is outside the doubles at 11, the second and the sum outside the doubles at 3. The 2-division polynomial in $2x$ is $f(t)=t^3+2t^2-8t+2$, Eisenstein at 2. The argument of §1 gives rank at least two.

For the upper bound use [Brumer and Kramer in Klagsbrun, Sherman and Weigandt, Proposition 3.1](https://arxiv.org/pdf/1606.07178#page=5). The cubic field is totally real of discriminant $4\cdot389$ and the sole bad prime has discriminant valuation one on the curve. The bound here is two plus the 2-rank of the class group. The [Minkowski calculation](https://github.com/Protonk/Dovetail/blob/main/notes/small.md#can-either-side-finish) leaves ideals of norm at most eight. The unique primes of norms two and three are principal by $f(0)=2$ and $f(1)=-3$. There are no roots modulo 5 or 7. This gives rank two.

<!-- page -->

## 8. Move the meeting place

Give me the page after the failure on 389a1. I know the derivative of the fourth gap. To find the gap I still need its value somewhere.

Reflection $H(-u)=H(u)$ gives $B_k(x)=(-1)^k A_k(-x)$ by changing variables in the two integrals. So $D_4(0)=0$. As $D_3=C_2$,
$$
 D_4(x)=x C_2.
$$
Here are the individual readings. Find a place on the last panel where the two readings differ by exactly as much, with the same sign, as they do anywhere on the preceding panel.

![The four passes on 389a1. Each panel has its own vertical scale. The broken line lies on the solid one throughout the first two panels.](both-ends.svg){width=100%}

The answer is $x=1$. At $-1$ we have the opposite difference. At zero each total is about $0.27824$. No increase in the precision of the gap at zero could recover the erased third report.

The [drawing](https://github.com/Protonk/Dovetail/blob/main/experiments/other_end_figures.py) uses 128 terms, log positions from $-6$ to 6, binary64 arithmetic and Simpson quadrature at step $1/400$. The two sides were integrated separately. The bounds in §7 come from a different calculation.

Twist the curve on the first page by 118081. Its first two gaps vanish, its sign is positive and [its third gap](https://github.com/Protonk/Dovetail/blob/main/reports/one/bounds.md) lies between $145.759190$ and $196.293512$. At the centre on pass four we get exactly the same report of equality. At one the erased gap returns in full.[^slope_site]

Now take away that page too.

[^slope_site]: For a gap $tx$ at site $x$, knowing it at one nonzero site determines $t$. At zero all slopes agree. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#slope_site) · [Which Ten? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-the-coefficient-force-the-first-failure) · [How Deep? p.12](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#11-two-mistakes-that-fit)

<!-- page -->

## 9. May I have both answers?

You are told that the first two graphs agreed everywhere. Pages three and four have gone missing. On page five you may ask whether the two graphs agree at zero.

They disagree.

You ask for the actual numbers. I have kept them.
$$
A_5(0)=\frac12,\qquad B_5(0)=-\frac12.
$$
Did they first disagree on page three or page five?

Here are two possible inputs. Make the first by turning up the three impulses of §2 by a factor of twelve. Make the second by passing those original impulses through the original filter. For each pair of positions add the positions and multiply the weights. Collect equal positions. At zero this gives $1+4+1=6$.

| Position | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $12p$ | 0 | 12 | $-24$ | 12 | 0 |
| $p*p$ | 1 | $-4$ | 6 | $-4$ | 1 |

Try the centre. On page five an impulse to the left contributes its weight times the fourth power of its distance divided by 24. You get $12/24$ in the first case and $(16-4)/24$ in the second. Reflection supplies my answer. There is no rounding here.

Try the **whole** page. In each case the mass and all odd moments vanish. The second moments are 24 and 0. Both fourth moments are 24. Expand $(x-u)^4$ in §4.

| Input | $D_3(x)$ | $D_4(x)$ | $D_5(x)$ |
|---|---:|---:|---:|
| $12p$ | 12 | $12x$ | $1+6x^2$ |
| $p*p$ | 0 | 0 | 1 |

Even if I let you ask at every position on page five **which of the two totals is larger**, you will always get the same answer on the two inputs. The left is larger.

[Hazel, a Sol reader](https://github.com/Protonk/Dovetail/blob/main/paper/other-end-inputs.md#the-fifth-page), asked us to lose the earlier comparison and supplied two smooth inputs with identical individual fifth readings at zero. The integer impulses above let us do the calculation by hand.

I am willing to publish one more comparison. You may tell each observer how to prepare the two numbers to be compared, one number from each observer. They cannot look at one another's page.

What would you ask them to do?

<!-- page -->

## 10. Before you show me anything, move one place

From your own reading at 1 subtract your own reading at 0. Bring me the difference.

| Input | $A_5(0)$ | $A_5(1)$ | Change | $B_5(0)$ | $B_5(1)$ | Change |
|---|---:|---:|---:|---:|---:|---:|
| $12p$ | $1/2$ | $7$ | $13/2$ | $-1/2$ | $0$ | $1/2$ |
| $p*p$ | $1/2$ | $23/24$ | $11/24$ | $-1/2$ | $-1/24$ | $11/24$ |

Publish just whether the changes agree. This single answer separates the two histories. A reader who kept only which side was larger could never prepare it, even with the answer at every position.

**What did we use?** After two agreements everywhere write
$$
 C_2=m_2/2,\qquad M=-m_3/6,\qquad K=m_4/24 .
$$
We know the exact shape of the three successive gaps.
$$
 D_3(x)=C_2,\quad D_4(x)=xC_2+M,\quad
 D_5(x)=\tfrac12 x^2 C_2+xM+K.
$$
Reflection of an even signal gives $M=0$. Thus the difference of the two changes is $C_2/2$. Equality of the changes recovers the missing third comparison. To say that the *first* failure is five we still need a nonzero fifth gap somewhere.

**Move the signal instead.** Slide every impulse of $12p$ to the right by half a unit. The gap on page five becomes $1+6(x-1/2)^2$. The changes now agree. Yet the third gap is still 12. We have lost the right to put $M=0$.

Take one more reading at $-1$. Each observer uses the three weights from the first page of this paper, this time on their own graph. Call the two results $a$ and $b$. Then
$$
 a-b=D_5(-1)-2D_5(0)+D_5(1)=C_2 .
$$
For the shifted signal we get $77/32$ and $-307/32$. Their difference is 12. Neither $K$ nor $M$ was needed.[^bend] If we want $M$ as well, take half the difference of the gaps at 1 and $-1$.

[^bend]: For $q(t)=a+bt+ct^2$ the weights $1,-2,1$ at $x-h,x,x+h$ give $2ch^2$, independently of $x$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#bend) · [Which Ten? p.1](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-ten) · [How Deep? p.12](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#11-two-mistakes-that-fit)

Adam Hyland's *The Watched Pot* (working draft, §2, p.2) asks a second difference to distinguish a quadratic from a line. Here even a very steep line must be allowed to pass for zero. Only the quadratic term is wanted.

In [`Dovetail.Meeting`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Meeting.lean) use `second` on each triple and `recover` for the comparison. The [two examples](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Meeting.lean) use integer units of $1/24$ for the unshifted inputs.

<!-- page -->

## 11. How long may we leave the page unread?

One observer still has a later graph. The other has the corresponding graph made from the opposite end. Their older pages are gone. We know the two graphs agreed everywhere through pass $j-1$, with $j\ge1$. We want the gap on pass $j$.

We may use **any** later pass $j+d$, with $d\ge0$.

Take $d+1$ equally spaced positions beginning at any $x$, with any nonzero spacing $h$. Have each observer form $d$ successive differences of their own readings, always subtracting the present entry from the next one. One number remains on each side. Subtract the right result from the left and divide by $h^d$. The result is $D_j$, the constant we wanted.

**Proof.** Each new gap is a primitive of the preceding gap. Starting with $C=D_j$, the gap $d$ pages later has the form
$$
 D_{j+d}(x)=C\,\frac{x^d}{d!}+q(x),\qquad \deg q<d
$$
with $q=0$ allowed. Each step of $\Delta_h f(x)=f(x+h)-f(x)$ lowers the degree of a nonconstant polynomial by one and multiplies its leading coefficient by its degree and by $h$. Therefore
$$
 \Delta_h^d A_{j+d}(x)-\Delta_h^d B_{j+d}(x)=h^d C .
$$
We may compare the two results for equality without doing the division. For example, lose pages three, four and five. Take four readings $a,b,c,d'$ on page six, one unit apart. Each observer can do the subtraction in this order.
$$
\begin{array}{cccc}
a&b&c&d'\\
b-a&c-b&d'-c&\\
c-2b+a&d'-2c+b&&\\
d'-3c+3b-a&&&
\end{array}
$$
If the first two pages agreed, the difference of the last entries is the gap on page three.

**Why all the earlier agreements?** Put a single unit at zero and try to recover the third page from the fifth. The actual third gap is $x^2/2$. At zero it vanishes. The second difference of the fifth gap $x^4/24$ at $-1,0,1$ gives $1/12$. The missing hypothesis already failed on page one.

**Why keep the spacing?** A test for zero tolerates any common nonzero spacing. A measurement of size needs the scale. Using $-2,0,2$ on the shifted signal in §10 returns 48 before division. Unequal spacings can even let a line through. The weights $1,-2,1$ applied to the positions $-1,0,2$ give 1.

**What does delay cost?** Suppose each reading has absolute error at most $\epsilon$. A difference can double the error. After the final subtraction and division the error is at most $2^{d+1}\epsilon/|h|^d$. Alternating errors of opposite signs on the two sheets attain the bound. Moving farther apart helps only to the extent that we can still supply the promised accuracy there.

<!-- page -->

## 12. May I charge for the positions?

After two agreements I lose pages three and four. You let me inspect page five at $-1$ and 1. You give me both totals at both places. Each time I see $(0,-6)$.

Here are two possible inputs. All the impulses are to my right.

| Position | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| First | 6 | $-24$ | 36 | $-24$ | 6 |
| Second | 119 | $-416$ | 546 | $-320$ | 71 |

Multiply each row by the successive powers of the positions and sum. The moments of orders zero through four are $(0,0,0,0,144)$ and $(0,0,24,0,0)$. Thus the fifth gaps are $6$ and $6x^2$. Both give 6 at my two positions. The left observer has yet to encounter a single impulse, so both individual readings check out. At zero I could tell immediately which row I had. Could I have chosen two better places?

**No two places always work.** More generally, suppose the only information about the input is that it consists of finitely many signed impulses and that the graphs agreed through pass $j-1$. On page $n=j+d$, $d\ge1$, the reader names a position and receives both totals there. Allow the next position to depend on every earlier answer. To decide in all cases whether pass $j$ agreed takes exactly $d+1$ positions in the worst case.

Section 11 gives sufficiency. For necessity reply $(0,-6)$ to every request. Write $x_1,\ldots,x_d$ for the positions requested, padding a shorter list if necessary. On page $n$ realize the two gaps
$$
 6,\qquad 6\left(1+\prod_{i=1}^d(x-x_i)\right).
$$
Their $d$th derivatives are 0 and $6d!$. These are the respective gaps on page $j$.

Choose $n$ distinct impulse positions $u_i$ strictly to the right of all requests. With weights $w_i$ they produce
$$
 D_n(x)=\sum_{i=1}^n w_i\,\frac{(x-u_i)^{n-1}}{(n-1)!}.
$$
We can prescribe any polynomial of degree at most $n-1$. Its coefficients prescribe the $n$ moments in reverse order, each multiplied by a known nonzero factor. The matrix taking weights to moments has columns $(1,u_i,\ldots,u_i^{n-1})$. Its determinant is a product of nonzero differences. Solve once for each polynomial.

Both degrees are at most $d$, so the first $j-1$ gaps vanish identically by differentiation. Every requested position lies before every impulse. Each left total is zero and each right total is $-6$. Either fixed input would therefore have elicited the very same requests. [Try your own list](https://github.com/Protonk/Dovetail/blob/main/experiments/other_end.py). The lower bound concerns arbitrary impulses. The symmetry in §10 already permits a saving.

<!-- page -->

## 13. Put the third page of Stein's curve away

Use the curve on the first page. We know the first two comparisons. Already $P_1,P_2$ are independent. The [low-order theorem on Wiles's p.4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) would give rank at most one if $\rho\le1$. Thus $\rho\ge2$. The sign is $+1$. We may use the three formulas of §10 with $M=0$.

The [independent coefficient bounds](https://github.com/Protonk/Dovetail/blob/main/notes/strip.md) give
$$
 C_2=\frac{g''(0)}{2}=\frac{L''(E,1)}{2},\qquad
 |C_2|<3.02\cdot10^{-268},\qquad K=\frac{g^{(4)}(0)}{24}>8 .
$$
The equality of the ordinary and completed second derivatives uses the two lower zeros. The interval for $C_2$ contains zero.[^unit_probe]

Here are four requests. Make each on a fresh copy with the third page missing.

| Request | Left less right |
|---|---:|
| Meet at 0 on page four. | $0$ |
| Meet at 1 on page four. | $C_2$ |
| Meet anywhere in $[-1,1]$ on page five. | $K+x^2 C_2/2>7$ |
| Compare the changes from 0 to 1 on page five. | $C_2/2$ |

The first and third requests are settled. The other two ask exactly the question left open by the interval. Comparing two changes that are very nearly equal has given us no new lower bound on a nonzero difference.

**Can we use the step that took us back to $O$?** Try the three points $P_1,P_2,D$. Read them modulo doubles at 17, then 5, then 11. Every reading of $D$ is zero. Try any other good prime. It will stay zero. We made $D$ by doubling.

But we kept the instruction. Before doubling we had
$$
 R=P_3-3P_2=V-2P_1-4P_2 .
$$
Read $P_1,P_2,R$ at 17 and 11 in §1. At 17 the first two give $A,B$ and $R$ gives zero. At 11 it gives 1. These three points are independent modulo torsion. Doubling the third preserves independence. Thus $P_1,P_2,D$ will do.

**Admit one more result.** Take only the direction from points to vanishing in [OpenAI, Theorem 1.2, p.2](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2) as an external input. Three independent points modulo torsion force the first three Taylor coefficients of $L(E,1+z)$ to vanish. Applying it to $P_1,P_2,D$ gives $C_2=0$. Reflection gives agreement through pass four. Pass five has constant gap $K>8$. Remove this input and the calculations leave three and five as possible first failures.

**Give me the rational point.** Independently, the fourth direction and the [rank cap](https://github.com/Protonk/Dovetail/blob/main/notes/charles.md) give rank exactly four. So the four points in §1 generate a subgroup of finite index. Given $P$, enumerate integer tuples in increasing sum of absolute values until
$$
 mP=iP_1+jP_2+kU+\ell V,\qquad m>0 .
$$
Some multiple must work. Applying $F$ shows every success gives the same $F(P)=\ell/(2m)$. For $S+10D$ we have $-25P_1-70P_2+10V$. Read $10/2+5=10$.

[^unit_probe]: For an even fifth gap $K+Cx^2/2$ the difference from the value at zero vanishes at $x=1$ exactly when $C=0$. At $x=0$ every $C$ gives the same value. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#unit_probe) · [Which Ten? p.22](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#the-next-two-coefficients) · [How Deep? p.12](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#11-two-mistakes-that-fit)

<!-- page -->

## 14. Which two visits could have the same gap?

Return to the fifth pass after two agreements at every position. We may have lost the third and fourth sheets. Choose three sites on one common grid, $x-h,x,x+h$, with $h>0$. On each sheet take the last reading less the first, and take the weighted sum with weights $1,-2,1$. Subtract the right sheet's answers from the left sheet's answers. Keep the two signed differences in the following order.
$$
 F=D_5(x+h)-D_5(x-h),\qquad B=D_5(x-h)-2D_5(x)+D_5(x+h).
$$

**I will give you no more readings.** Try $F=-12,B=12$, with $x=0,h=1$. Which visits tie? Would ties remain if you kept the even visits only?

By the two earlier agreements, $D_5(t)=K+Mt+C_2t^2/2$. So $F=2h(M+C_2x)$ and $B=C_2h^2$. On the grid,
$$
 2[D_5(x+hj)-D_5(x+hi)]=(j-i)[F+(i+j)B].
$$
The constant reading has disappeared. Thus for distinct indices we must have $F+(i+j)B=0$, and that is sufficient.[^grid_tie]

[^grid_tie]: For a quadratic gap $g$, set $F=g(x+h)-g(x-h)$ and $B=g(x-h)-2g(x)+g(x+h)$. Distinct integer indices $i,j$ give equal gaps at $x+hi,x+hj$ exactly when $F+(i+j)B=0$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#grid_tie) · [Which Ten? p.79](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-you-make-the-marks-add) · [How Deep? p.22](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#21-which-three-readings-must-i-keep)

If $B=0$ and $F=0$, all pairs have equal gaps. If $B=0$ and $F\ne0$, none do. If $B\ne0$, write $s=-F/B$. A pair exists exactly when $s$ is an integer. When it is, the reflection $i\mapsto s-i$ gives every partner apart from a visit paired with itself. For example use $0,s$ when $s\ne0$, or $-1,1$ when $s=0$. If only nonnegative indices are offered, a distinct pair exists exactly when $s$ is a positive integer.

**Keep every second visit.** More generally keep precisely $i=r+mn$, with integers $r,m$ and $m>0$. In the nonzero curvature case a pair of different retained visits exists exactly when the integer $s$ is congruent to $2r$ modulo $m$. Indeed their sum must be $2r+m(n+n')$. Every integer is a sum of two different integers. Changing the origin to $x+rh$ and stride to $mh$ gives differences $m(F+2rB)$ and $m^2B$. The new sum required is $(s-2r)/m$.

~~~sh
python3 -B experiments/reflection.py -12 12 --stride 2
python3 -B experiments/reflection.py -12 12 --origin 2 --stride 3
~~~

<!-- page -->

## 15. Keep half the visits

Try the shifted signal of §10, with fifth gap $1+6(t-1/2)^2$. Use $x=0,h=1$. The signed differences are $-12,12$, so the two integer positions 0 and 1 tie. Here are both sheets.

| Visit | Left | Right | Gap |
|---:|---:|---:|---:|
| $0$ | $1/32$ | $-79/32$ | $5/2$ |
| $1$ | $79/32$ | $-1/32$ | $5/2$ |

Both individual readings have changed. Keep only the even visits and no two tie. Keep the integer visits congruent to 2 modulo 3 and the visits $-1$ and 2 tie. Try the unshifted $12p$ on the original grid and $s=0$. The visits $-1$ and 1 tie there.

**Could I keep only the change?** The signals $(12p)$ shifted by $1/2$ and by $1/3$, with the latter scaled by $3/2$, have the same $F=-12$ but different $B$, 12 and 18. The first ties and the second would require sum $2/3$. Try keeping the bend alone. Move the same $12p$ by $1/2$ and by $1/3$. The bend is 12 in both cases. Only the first has a pair of distinct integer visits with equal gaps.

**Move half a step.** Keep $h$ but change the central visit to $x+h/2$. Now the signed differences are $F+B,B$.[^reflection_half_step] For $B\ne0$ the required sum changes from $s$ to $s-1$. Each of the two separate grids has a tie exactly when $s$ is an integer. With $B=0$ the constant and linear cases stay as they were. If we join the two grids, the new step is $h/2$. For nonzero $B$ the required sum is $2s$. When $s\in\mathbb Z+1/2$, a tie now joins one visit from each old grid. For instance the signal $12p$ shifted by $1/4$, with $x=0,h=1$, has $s=1/2$. Neither old grid admits a tie. In their union $0$ and $1/2$ tie.

[^reflection_half_step]: For a quadratic gap, moving the common centre from $x$ to $x+h/2$ while keeping the spacing $h$ changes the signed outside difference $F$ and second difference $B$ to $F+B$ and $B$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#reflection_half_step) · [Which Ten? p.78](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#16-can-eight-marks-replace-forty-rows) · [How Deep? p.23](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#22-may-i-keep-the-half-step-secret)

The two earlier agreements are essential inputs. Take the fifth gap for a single impulse at zero, $t^4/24$, and choose $x=1,h=1$. Then $F=2/3$, $B=7/12$. Their ratio predicts no integer sum, yet visits $i=-2,0$ tie.

**How much have we learned about Stein's curve?** In §13 reflection of the signal gives $M=0$, so choose $x=0,h=1$. Always $F=0$. If $C_2\ne0$, precisely opposite signed visits tie, and no distinct nonnegative visits tie. If $C_2=0$, every pair ties. Consequently either establishing a single exact tie between different nonnegative visits or certifying that their gaps differ would decide the missing third comparison. The independent enclosure of $C_2$ still contains zero. At 0 and 1, the difference is $C_2/2$ with interval contained in $(-1.51\cdot10^{-268},1.51\cdot10^{-268})$. Overlapping enclosures of the fifth gaps are no certificate of equality. The exact opposite-visit tie is guaranteed even by the unresolved alternatives. If the external rank implication in §13 is admitted, we have the constant case.

<!-- page -->

## 16. How many places must I change?

After the first two agreements I ask for the fifth gaps at zero and one. You have two authenticated readings, 1 and 7. I have the input $12p$, with third gap 12 and fifth gap $g(t)=1+6t^2$. Suppose I want to give you the impression that the third gap was zero. I must give you a single signal satisfying the two earlier agreements and keep the two readings you already have.

What should I tell you at $-1$, at $1/2$ and at 2? Could I tell the truth at even one of these places?

The fifth gap of my counterfeit must be $\tilde g(t)=1+6t$. This gap really can come from a signal. Subtract the unit translate of $12p$ from $12p$, divide the result by two and add four copies of $p*p$. The two earlier agreements still hold. The new gap has zero quadratic coefficient.

At $-1$ the actual and counterfeit gaps are 7 and $-5$. At $1/2$ they are $5/2$ and 4. At 2 they are 25 and 13. Every one differs. Yet the signed outside change from $-1$ to 2 is 18 on both signals.

**Keep two authenticated sites $r,s$ with $r\ne s$.** Write $c=C_2/2$ for the actual quadratic coefficient and $c'$ for the asserted one. For two quadratics agreeing at the authenticated sites,
$$
 \tilde g(t)-g(t)=(c'-c)(t-r)(t-s).
$$
The difference has two distinct roots and the indicated quadratic coefficient.[^two_anchors] If I change that coefficient, the error vanishes exactly at the two sites. Outside the anchors the error has the sign of $c'-c$. Between them it has the opposite sign.

[^two_anchors]: If two quadratic rulers have quadratic coefficients $c,c'$ and agree at two distinct sites $r,s$, their difference (second ruler less first) at every site $t$ is $(c'-c)(t-r)(t-s)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#two_anchors) · [How Deep? p.22](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#21-which-three-readings-must-i-keep)

Take any two new sites $x,y$ and request the signed change between them. The error in that change is
$$
 (c'-c)(y-x)(x+y-r-s).
$$
For different sites and changed curvature the signed change is correct exactly when the two sites have the same midpoint as the anchors. This explains the outside answer 18. Choose the new midpoint elsewhere to force an error even in this difference. A second difference at any three equally spaced sites forces an error too, by §10.

One more authenticated reading at any site outside the two anchors settles the quadratic. A single unverified additional reading supplies a claim for that site. Even when I keep my counterfeit compatible with the earlier agreements, a comparison to an independent reading is needed to expose it.

~~~sh
python3 -B experiments/anchors.py
~~~

<!-- page -->

## 17. Keep just one radius

Suppose you have also established that the signal is even. Keep the value at zero from the previous exercise. The actual gap is $1+6t^2$. I could now claim the third gap was zero using $p*p$. What must I tell you at every nonzero radius?

Both gaps are even quadratics. In general if the two agree at $r$, then
$$
 \tilde g(t)-g(t)=(c'-c)(t^2-r^2).
$$
If $c'\ne c$, every site outside the authenticated radius has a false reading. Two sites of the same absolute value still give the same reading within either ruler. Their signed change is zero on both. More generally the error in a signed change from $x$ to $y$ is $(c'-c)(y^2-x^2)$.[^even_anchor]

[^even_anchor]: If two even quadratic rulers have different quadratic coefficients and agree at a site $r$, they agree exactly at the sites with square $r^2$. The signed differences taken between sites $x,y$ on the two rulers agree exactly when $x^2=y^2$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#even_anchor) · [Which Ten? p.85](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#must-a-false-answer-come-along-when-i-double) · [How Deep? p.25](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#24-tell-me-only-the-magnitude)

The outside difference in §14 is an example of what can survive a common change of sign in both readings. Its magnitude survives a common reversal. For the distinct readings 1 and 7, the signed change is 6, and negating both gives $-6$. Negating only the first gives 8. A witness who is free to reverse the two readings independently gives us no such invariant.

**Return to Stein's curve.** The even signal gives
$$
 D_5(t)=K+(C_2/2)t^2 .
$$
Suppose we had one authenticated value at zero. Any asserted change of $C_2$ would then change the reading at every nonzero radius. An independently authenticated reading at one different radius would distinguish the alternatives and determine $C_2$ with the known spacing. A certified nonzero difference would settle nonvanishing. To settle vanishing from this test one needs authenticated equality. Two overlapping intervals about the two readings do not give it. The enclosure in §13 remains compatible with both zero and nonzero $C_2$.

The synthetic signals here keep the earlier agreements and can be chosen with either curvature. They supply no second modular form on Stein's curve.

<!-- page -->

## 18. The witness brings five readings

I no longer give you any authenticated reading from my input. You may trust that its fifth gap is a quadratic because the two earlier agreements have been established independently. At the five sites $0,1,2,3,4$ I report
$$
 1,\quad 7,\quad 26,\quad 55,\quad 97.
$$
What can you prove if I have made at most one false report? What can you prove with no bound on the number of false reports?

Take the third differences on the two consecutive blocks of four readings. The results are $-3,3$. A true quadratic gives two zeros. A single nonzero error $e$ at positions 0 through 4, respectively, contributes $e$ times one of the five pairs
$$
 (-1,0),\quad (3,-1),\quad(-3,3),\quad(1,-3),\quad(0,1).
$$
They have different directions. This pair identifies position 2 and error 1 if there was at most one. The corrected record is $1,7,25,55,97$, giving third gap 12 by the second difference.

With no error bound the nonzero check proves there was at least one false report, since a genuine quadratic cannot give these five values. It does not prove position 2 was false. The gap $1-t/2+13t^2/2$ gives the same first three readings, and 58 and 103 at positions 3 and 4. The reported 26 can be right. For any three of the five positions there is a quadratic passing through those reports. Such a quadratic is itself realizable as a fifth gap satisfying the first two agreements. A linear combination of $12p$, its unit translate and $p*p$ supplies arbitrary constant, linear and quadratic coefficients, just as in §16. If the check is nonzero and in a direction different from all five displayed ones, at least two reports must be false.

Try the given record and then one for which both check values vanish.

~~~sh
python3 -B experiments/anchors.py --samples 1 7 26 55 97
python3 -B experiments/anchors.py --samples 1 1 1 1 1
~~~

A witness can supply an internally consistent record with third gap zero when the actual signal has third gap 12. There need be no inconsistency to expose. In §16 the two authenticated values were what allowed us to track a change of the coefficient through the rest of the record. An interval calculation of these two third differences can certify an inconsistent record when one of the intervals excludes zero. An interval containing zero is not an exact identity, and the direction test for one false report also requires sufficient exactness to distinguish its proposed explanations.

<!-- page -->

## 19. Can every reading be false?

This time I give you two readings at $-2$ and 2, in either order, after adding the same unknown number to both. The genuine fifth gap is $g(t)=1+6t+6t^2$. You may trust that my two readings are jointly related to these genuine readings in the stated way. After this I consistently use a single reported quadratic.

I give you the ruler
$$
 \tilde g(t)=g(t)+1+t^2 .
$$
Every reading has changed, at the two anchor sites by five each. At $-1,1$ the genuine readings are 1 and 13, while mine are 3 and 15. Yet the signed change is 12 in both records. If I reverse the sites first and then add $1+t^2$, my signed change is $-12$. Can you still extract its magnitude?

For a quadratic $g(t)=a+bt+ct^2$, the change between $-r$ and $r$ is $2rb$. A report that keeps the two genuine values up to a common additive shift and an exchange must preserve the magnitude of this change. When $r\ne0$ this fixes $|b|$ and hence the magnitude of the outside change at every other radius $h$.[^outside_anchored]

[^outside_anchored]: If two quadratic rulers give the same pair of readings at $-r,r$ up to a common additive shift and possible exchange, with $r\ne0$, the magnitudes of their signed changes from $-h$ to $h$ agree for every real $h$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#outside_anchored) · [Which Ten? p.85](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#must-a-false-answer-come-along-when-i-double) · [How Deep? p.27](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#26-can-both-of-your-measurements-be-wrong)

Try moving the midpoint to one. Between 0 and 2 the extra term $1+t^2$ adds four to the change. Separately changing the two anchor values also breaks the guarantee. If the addition is common, its size is immaterial. If it is separate, even its difference could be an entirely false signed change.

The hypothesis about the two anchor readings is an extra input. The compatibility of a reported quadratic with its own readings supplies no certificate that their shifts from the genuine numbers are equal.

<!-- page -->

## 20. Keep the instrument and change the walk

Begin again with the fifth gap of $12p$, namely $g(t)=1+6t^2$. Choose a centre $x$ and a distance $r>0$. Two readers each choose a sign. The first takes the departure $x+\sigma r$. The second keeps it or reflects it in $x$. Record the gap at $x+\sigma\tau r$ for all four choices.

Start with $x=1,r=1$. Take rows in order $\sigma=+1,-1$ and columns in order $\tau=+1,-1$. On the left are the expected readings. On the right we have added 3 to row one, subtracted 5 from row two, added 7 to column one and subtracted 2 from column two.
$$
 \begin{pmatrix}25&1\\1&25\end{pmatrix}
 \qquad\qquad
 \begin{pmatrix}35&2\\3&18\end{pmatrix}.
$$
Now hide the first table. Could we make every entry of the second table zero by adjusting just the four zeros of the instruments?

For entries $a,b,c,d$ in row order keep the diagonal contrast $D=a-b-c+d$. Each of the four adjustments contributes twice, with opposite signs.[^diagonal_contrast_invariant] Both tables therefore give 48. If every entry had magnitude less than 12 their contrast would have magnitude less than 48.

**Can we get down to 12?** Write $k=D/4$. Add row constants $0,a-c-2k$ and column constants $k-a,-k-b$. The remaining entries are $k,-k,-k,k$. Thus $|D|/4$ is exactly the smallest possible maximum magnitude.[^diagonal_residual_sharp] For our faulty table try row constants $0,8$ and column constants $-23,-14$.

Repeat the experiment with $x=0$. The contrast is zero although our signal has third gap 12. For any quadratic $g(t)=A+Bt+Ct^2$ the reversals at centre $x$ give[^shifted_quadratic_contrast]
$$
 D=2[g(x+r)-g(x-r)]=4r(B+2Cx).
$$
At centre zero we measure $B$ after dividing by $4r$. When reflection gives $B=0$, move the centre. For our fifth gap $C=C_2/2$, so at any $x\ne0$ we recover $C_2=D/(4rx)=12$. At centre two and distance one the contrast is 96. We can leave every faulty zero where it was.

[^diagonal_contrast_invariant]: Adding arbitrary row and column offsets to a two-by-two table preserves its diagonal contrast $a-b-c+d$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#diagonal_contrast_invariant) · [Which Ten? p.89](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-a-digit-go-the-wrong-way) · [How Deep? p.27](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#26-can-both-of-your-measurements-be-wrong)

[^diagonal_residual_sharp]: For any real two-by-two table with diagonal contrast $D$, row and column offsets can bring every entry to magnitude at most $e$ exactly when $|D|/4\le e$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#diagonal_residual_sharp) · [How Deep? p.27](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#26-can-both-of-your-measurements-be-wrong)

[^shifted_quadratic_contrast]: For a quadratic ruler $a+bt+ct^2$, the diagonal contrast of the four readings at $x+\sigma\tau r$ for all four sign choices is $4r(b+2cx)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#shifted_quadratic_contrast) · [Which Ten? p.88](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-you-change-the-journey-before-you-count) · [How Deep? p.29](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#28-can-the-bottom-survive-the-rounding)

<!-- page -->

## 21. Will the error follow us?

Suppose the instrument also has an error $w(t)$ at the place where we take a reading. Reaching the same position by two reversals brings back the same error. The measured contrast contains the additional term
$$
 2[w(x+r)-w(x-r)].
$$
We doubled the signed change. We doubled this error too. At centre one, distance one, try $w(t)=t^2$. Its contribution is 8 and the inferred third gap is 14.

**Take a second walk.** Keep the centre one and use radii 1 and 2. Suppose the diagonal contrasts read 56 and 104. If we can certify that the two contrasts have the same additive error, subtract and divide by four times the radius difference. We recover $B+2Cx=12$.

Try it again with the error tied to position.

| Error | Radius 1 | Radius 2 | Inferred $B+2Cx$ |
|---|---:|---:|---:|
| None | 48 | 96 | 12 |
| Add 2 on the diagonal, subtract 2 elsewhere | 56 | 104 | 12 |
| Add $t^2$ at every site | 56 | 112 | 14 |

At radius one the last two errors give tables with entries $27,-1,-1,27$ and $29,1,1,29$. Adding 2 to both rows of the first makes them identical. At radius two the second error contributes 16 to the contrast. The reported values are perfectly consistent with a different quadratic. Even infinitely many such readings cannot distinguish $1+6t^2$ with this error from $1+7t^2$ with none.

Write $E_r,E_s$ for the two contrast errors. If we can bound their discrepancy by $\delta$, subtracting and dividing by $4(r-s)$ for $r\ne s$ gives a radius $\delta/(4|r-s|)$ about the inferred $B+2Cx$.[^matched_contrast_drift] What could supply that bound?

**Take the analytic signal of §13.** Reflection gives $B=0$. Put $x=r=1$, measuring at 0 and 2. Since $D=4rx C_2$, the independent enclosure gives $|D|<1.208\cdot10^{-267}$. This includes zero with the same precision and omitted tail as before. Enlarging $|rx|$ scales this uncertainty along with the contrast.

Suppose instead we could certify an absolute error at most $e$ per entry after row and column offsets, uniformly at the new sites. The observed contrast $\widehat D$ would determine $C_2$ to within $e/|rx|$ of $\widehat D/(4rx)$ for $rx\ne0$. A reading with $|\widehat D|>4e$ would then prove nonvanishing. The calculation in §13 gives us no such reading.

[^matched_contrast_drift]: With two distinct radii $r,s$, if their reported diagonal contrasts equal $4rM+E_r$ and $4sM+E_s$, subtracting and dividing by $4(r-s)$ returns $M$ within $|E_r-E_s|/(4|r-s|)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#matched_contrast_drift) · [Which Ten? p.90](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-part-did-you-multiply-by-eight) · [How Deep? p.27](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#26-can-both-of-your-measurements-be-wrong)

<!-- page -->

## 22. Move the marks by half a step

Draw two marks one unit apart on a strip. Lay the strip on the ruler $g(t)=1+6t^2$, with the midpoint at zero. Read both marks, then reverse their order. Record the readings in two opposite rows, with the right mark on the diagonal. The diagonal contrast is zero even though the ruler is curved.

Slide the strip half a unit to the right. At sites 0 and 1 the readings are 1 and 7. The right reading is greater. The contrast is 12. Give each site its own unknown error of magnitude at most $e$, used on both visits. Allow arbitrary row and column offsets too.

At $e=3$ I can add 3 to the reading at 0 and subtract 3 at 1. Both readings then equal 4 before the offsets, and the contrast vanishes. Four cells have bought no improvement in this error tolerance over the two original readings.

Keep the same budget $e=3$ and slide the strip another half unit. The sites are now $1/2$ and $3/2$, with readings $5/2$ and $29/2$. The change is 12, so every permitted pair of errors leaves a change of at least 6. The opposite rows give a reported contrast of at least 12 regardless of the offsets.

~~~sh
python3 -B experiments/tuning.py signal
~~~

For a left reading $a$, a right reading $b$ and respective errors $h,k$, the table before offsets gives
$$
 \begin{pmatrix}b+k&a+h\\a+h&b+k\end{pmatrix}
 \qquad\Longrightarrow\qquad
 2(b-a+k-h).
$$
Thus a strict comparison survives every permitted adjustment exactly when $|b-a|>2e$.[^site_threshold] Otherwise choose $h=(b-a)/2$ and $k=-h$ for a tie. For any quadratic $g(t)=A+Bt+Ct^2$, these unit-spaced marks with midpoint $x$ give $b-a=B+2Cx$. The orientation of the marks has to remain known as the strip slides.

Try the strip on a list of consecutive counts. Put the next count on the diagonal and the previous count off it. Keep just the sign of each contrast. If a negative sign is followed by a positive sign, which count is smaller than both its neighbours?

Take $14,1,14$. The two contrasts are $-26$ and 26. Now add 100 to the first row of the first table and subtract 300 from the second column of the next table. The shared site carries different offsets on different visits. Can you still locate the smaller count? What happens if you interchange the two columns of just the first table?

[^site_threshold]: Put $b$ on the diagonal and $a$ off it. With arbitrary row and column offsets and one error of magnitude at most $e\ge0$ per site, reused at both visits, the contrast always has the strict sign of $b-a$ exactly when $|b-a|>2e$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#site_threshold) · [Which Ten? p.89](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-a-digit-go-the-wrong-way) · [How Deep? p.29](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#28-can-the-bottom-survive-the-rounding)

<!-- page -->

## 23. The editor has both sheets

Keep the first two agreements. Allow every rational triple $(A,B,C)$. The editor reads the whole fifth gap $g(t)=A+Bt+Ct^2/2$, so $C=C_2$ is the third gap. Give a reader just the signed change from zero to one, $d=B+C/2$. The editor also publishes a review by a fixed public method. At every attainable pair of review and first change, both answers to the question "$C=0$?" must remain possible.

A new reader may choose any nonzero rational $x$ after publication. Give them the review and the signed change from $x$ to $x+1$. They must decide whether $C=0$ for every input. Can the editor sign this contract?

**Try an opening.** Take $12p$ from §9, with gap $1+6t^2$, and the signal from §16 with linear gap $1+6t$. Both first changes are 6. At $x=1$ they give 18 and 6 respectively. At $x=-1$ they give $-6$ and 6. The signed change is
$$
 g(x+1)-g(x)=d+Cx.
$$
Publish $d$. The second reader compares their change with the review. The first reader has learned only their own change. At every rational $d$ choose $C=0$ or $C=1$, with $B=d-C/2$. Both gaps are realizable by the impulse construction of §16.

**Must the review give away this number?** Suppose a review could occur with different first changes $d_0,d_1$. The first reader's promise gives us a constant-slope witness at $d_0$ with $C=0$ and a curved witness at $d_1$ with $C=c\ne0$. Ask at $x=(d_0-d_1)/c$. This nonzero rational produces the same signed change $d_0$ in both cases. The second reader cannot distinguish them. Hence every successful review itself determines $d$.[^review_slope_all_sites] For an effectively computable review with decidable equality of outputs, enumerate rational triples until one produces the given review. This terminates for every attained review and yields its unique $d$. An invented message outside the range can keep the search running forever.

**Can I choose the site first?** The collision argument uses a site chosen to fit the two sheets. It defeats a method promising to work at every site. The next page asks how little choice of site we can afford to lose.

[^review_slope_all_sites]: For real quadratics, suppose each review and first unit change $d$ allow both zero and nonzero curvature. If the review with a signed unit change at any nonzero real site settles vanishing of curvature, the review alone determines $d$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#review_slope_all_sites) · [Which Ten? p.95](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-if-one-critic-gets-all-three-files) · [How Deep? p.32](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#31-could-you-send-a-different-review)

<!-- page -->

## 24. Cross out just one request

Mira, a Sol reader, tried leaving just one nonzero rational $y$ off the list of permitted starting sites. Give a special review to the curved gaps with $(d,C)=(0,1/y),(1,-1/y)$ for any $A$, and to the straight gaps with $d=0$ or 1, $A=C=0$. Otherwise publish the ordinary review tagged with $d$. Each special first change admits both answers. Each ordinary review allows $A=1,C=0$ or $A=1,C=2/y$.

For the missing request $y=1/2$, here are four realizable special gaps and their signed unit changes.

| Fifth gap | First | At 1 | At $1/2$ |
|---|---:|---:|---:|
| $0$ | 0 | 0 | 0 |
| $t$ | 1 | 1 | 1 |
| $-t+t^2$ | 0 | 2 | 1 |
| $2t-t^2$ | 1 | $-1$ | 0 |

To make any of these signals, combine $12p$, its unit translate and $p*p$ with the respective weights $(C+B)/12,-B/12,A-C/12+B/2$. Their gaps have exactly the stated coefficients and their first two gaps vanish. For the third row the impulse weights at $-2,-1,0,1,2$ are $-2/3,11/3,-5,5/3,1/3$.

The curved unit changes in the special edition are $x/y,1-x/y$. Neither can equal 0 or 1 except at $x=0$ or $y$. Decide by membership in $\{0,1\}$ for the special edition. The ordinary editions use the published first change as before. The missing request would exchange the two straight changes on the curved sheets. All other nonzero requests work.[^review_slope_missing_site]

~~~sh
python3 -B experiments/review_slope.py --missing 1/2
~~~

The same construction works for any proper subset of nonzero rational sites. It needs just one omitted rational, fixed before publication, without a membership oracle for the permitted set. For integer requests take $y=1/2$. For positive rational requests take $y=-1$. Keeping every nonzero rational request is precisely what forces disclosure of $d$.

**Which field?** [Kit's check](https://github.com/Protonk/Dovetail/blob/main/reports/sol-22/return/review.md) asks what happens with real coefficients and only rational requests. Take the omitted $y=\sqrt2$ in the real construction. Every allowed request works and the review still conceals the first change. The real theorem requires real requests. It states an implication about exact values. The program uses only rational operations.

[^review_slope_missing_site]: Omitting any one nonzero real site permits a review preserving both first answers and settling vanishing of curvature at every remaining nonzero site, while leaving two first changes possible. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#review_slope_missing_site) · [Which Ten? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-we-strike-out-a-prime) · [How Deep? p.34](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#33-which-move-may-i-withdraw)

<!-- page -->

## 25. Let reflection be public

Return to the reflected analytic signal of §13, where $B=0$ follows from the even functional equation and the two lower agreements. Now $d=C_2/2$. Merely knowing the first signed change settles the third comparison if that change is supplied exactly. No review can preserve the first reader's two possible answers. There is no privacy contract to sign on this restricted family. Even without a review, a signed unit change from $x$ to $x+1$ equals $(x+1/2)C_2$. All sites except $-1/2$ therefore settle the comparison, including zero.[^review_slope_reflection]

**Take the strip from §22.** With midpoint zero the reflected inputs $p*p$ and $12p$ both give zero change. Slide half a step and the two changes are 0 and 6. The inference spends the information about reflection. The curved gap $1+6(t-1/2)^2$ from §10 has first change zero as well and defeats the inference when reflection is dropped.

On Stein's curve the sign is $+1$. Given the two lower zeros, $C_2=L''(E,1)/2$ and the signed unit change beginning at zero is $C_2/2$. We only have the independent interval contained in $(-1.51\cdot10^{-268},1.51\cdot10^{-268})$, with the precision and both omitted tails of §13. It includes zero. The construction that omitted just one starting site used arbitrary synthetic gaps, some of which violate reflection. It provides no second analytic function on this curve.

**Keep a different measurement.** If the review gives $d$ exactly but the observed unit change has error at most $e$, dividing their difference by $x$ gives an interval for $C$ with radius $e/|x|$. If the review has error at most $f$, use $(e+f)/|x|$ instead. An interval excluding zero settles nonvanishing. No positive error tolerance alone recovers exact vanishing on all rational quadratics, since arbitrarily small nonzero curvatures are permitted. Try a straight gap and a curved rival with the same $d$, with $0<|Cx|\le e$.

[^review_slope_reflection]: For an even quadratic gap the signed unit change at site $x$ settles whether curvature vanishes exactly when $x$ is different from $-1/2$, and the first change at zero already settles it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#review_slope_reflection) · [Which Ten? p.95](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-if-one-critic-gets-all-three-files) · [How Deep? p.12](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#11-two-mistakes-that-fit)

<!-- page -->

## 26. Can I make the signal run backwards?

On p.6 you gave me the counts at 13 and 17. I made two sixes out of them. From the coefficients I made a signal. At frequency $t$ its integral against $e^{itu}$ is $g(it)$. Suppose all I kept were some places where that last reading was zero. Could I give you back the sixes?

**Take even the middle away.** Keep the conductor 234446. An interval $(l,r)$ promises at least one positive ordinate $t$ in it with $g(it)=0$. Intervals are disjoint. Give the reader no counts, no indices in a list of zeros and no information about $g(0)$. Any number of intervals can have gone missing. We shall make a first trial with three counts restored, then take them away again.

Use the completion of §6, with centre $z=0$ and positive Fourier sign. Assume GRH for each input, so its zeros have real ordinates. A positive ordinate brings its negative along. Count multiplicities in a total over zeros, but spend each printed interval just once on each side of the origin.

I can give the two observers a new pair of weights. For $w>0$ take
$$
 W(t)=(t/9)^2\left(\frac{\sin(t/9)}{t/9}\right)^6,\quad
 G(t)=W(t)\cos(wt),\quad F_\pm=W\pm G.
$$
At zero use the continuous value. What have we arranged?

* Each observer receives a nonnegative contribution from every real ordinate.[^complementary_cost] Omissions can only lower the reported totals.
* Any number of central zeros contribute exactly zero.
* The two observers together receive $2W(t)$, independent of $w$. Move the frequency and a contribution can pass from one observer to the other.

The last feature is worth trying on a single zero. Put $t=19.3489165$. Compare $w=32/20$ and $w=26/20$. Which setting puts more weight on the minus sheet?

These weights decay as $O(|t|^{-4})$ on the real axis and on every fixed horizontal strip. The usual $O(T\log T)$ bound on the number of zeros up to height $T$ suffices for absolute convergence. We shall never need a promise that all the ordinates below some height have arrived.

[^complementary_cost]: At a real ordinate, multiplying a nonnegative weight by one plus or minus a number in $[-1,1]$ gives two nonnegative contributions. Their sum is twice the weight. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#complementary_cost) · [Which Ten? p.97](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#18-which-count-can-i-rub-out) · [How Deep? p.35](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#34-can-i-leave-you-my-answer)

<!-- page -->

## 27. Where did the prime go?

Write $F(t)=\int p_F(x)e^{ixt}\,dx$ and put $Q=\sqrt N/(2\pi)$. Use the [explicit formula of Bober, Lemma 2.1, pp.137–138](https://msp.org/obs/2013/1-1/obs-v1-n1-p07-s.pdf#page=4) with the arithmetic normalization of §5. For our even weights,
$$
 \sum_\gamma F(\gamma)=C(F)-2\sum_{q=p^k}
       \frac{\log p}{q}\,c_q\,p_F(\log q),\qquad
 C(F)=\frac1\pi\int_{\mathbb R}F(t)\left(\log Q+\Re\frac{\Gamma'}{\Gamma}(1+it)\right)dt .
$$
Here $c_q=\alpha_p^k+\beta_p^k$. At good primes the two roots have sum $a_p$ and product $p$. At bad primes use sum $a_p$ and product zero. Bober's Fourier transform is $2\pi p_F(2\pi x)$. Dividing the roots by $\sqrt p$ in his convention accounts for one of the two factors $\sqrt q$ in the denominator. At 9 the number we need is $a_3^2-6$, even though §5 used $a_3^2-3$.

**Make the density on paper.** Take the sum of six independent uniform variables on $[-1/9,1/9]$. This is a convolution calculation. We assign no probabilities to the zeros. With $D=2/3$ the density on $x\ge0$ is
$$
 h(x)=\frac{(9/2)^6}{120}\sum_{i=0}^2(-1)^i{6\choose i}
            (D-2i/9-x)_+^5 .
$$
Extend evenly. The sixth power of sinc has this density. Twice integrating by parts gives $p_W=-h''/81$. Since $D<\log 2$, the prime sum for $W$ is empty. For $G$ translate the density both ways by $w$ and average. At $\log q$ only the translate towards the right can contribute.

Write $J=\sum_{q=p^k} c_q(\log p)p_W(\log q-w)/q$. The two totals are $C(W)\pm(C(G)-J)$. For lower sums $P,M$ on the plus and minus sheets we get
$$
 M-C(W)+C(G)\ \le J\le\ C(W)+C(G)-P .
$$
The width includes the weight of missing ordinates and the uncharged part of each observed contribution.[^omitted_masses] How small must it be to read an integer?

[^omitted_masses]: For totals $C+D-J$ and $C-D+J$, lower sums $P,M$ put $J$ in $[M-C+D,C+D-P]$. The width is the sum of the two totals less $P+M$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#omitted_masses) · [Which Ten? p.98](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-the-thirty-seventh-line-say) · [How Deep? p.36](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#35-were-the-receipts-really-that-expensive)

<!-- page -->

## 28. What can one interval pay for?

For $w=j/20$, $j=1,\ldots,49$, the support ends at $w+2/3<\log23$. Use all primes through 19 and also 4, 8, 9 and 16. Try integral $a_p$ with $a_p^2\le4p$ at the good primes and $\pm1$ at 2. A row survives if it passes all 98 inequalities. Keep equality.

Keep $N=234446$ and GRH. In this trial give away $a_{13}=a_{17}=-6$ and $a_{19}=-8$. Read the first 37 lines of the [interval file](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/positive.txt). An integer $k$ gives the open interval $(k,k+1)/10^6$. The only surviving rows have $a_2=-1$, $a_3=-3$ and $a_{11}=-6$. Decide between
$$
 \text{A}\quad (a_5,a_7)=(-4,-5),\qquad
 \text{B}\quad (a_5,a_7)=(-3,-4).
$$

On the plus sheet the remaining allowance is the upper endpoint from §27 less the lower bound for the prime sum $J$. On the minus sheet subtract the lower endpoint from the upper bound for $J$. Here and below use integer units of $10^{-12}$ and round outwards. Two of the 98 tests give

| | Plus at $32/20$ | Minus at $26/20$ |
|---|---:|---:|
| A can still pay | 286518193750 | 175954637619 |
| B can still pay | 55788433282 | 6396526521 |
| Line 38 costs | 61052504461 | 6974144 |
| Line 39 costs | 48911588158 | 3548124247 |
| Line 44 costs | 1428667220 | 5744627519 |

Line 38 alone settles it.[^strict_charge] Exactly one test excludes B. Now put 38 back in the drawer. Try 39. Before writing your verdict make room for 44.

**How to price a line.** For midpoint $m$, right endpoint $r$ and width $d$, lower bound $|\sin(t/9)|$ by $(|\sin(m/9)|-d/18)_+$. Raise to the sixth power and divide by $(r/9)^4$. Double for reflection. Multiply by $(1\pm\cos(wm)-wd/2)_+$, using lower bounds and rounding down at each stage. This works even across a zero of the sine. Charging the exact midpoint value could overspend.

[^strict_charge]: A new charge selects the first of two rows in one inequality exactly when it exceeds the second allowance and does not exceed the first. Equality with the second still admits it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#strict_charge) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [How Deep? p.35](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#34-can-i-leave-you-my-answer)

<!-- page -->

## 29. May I keep just two frequencies?

Return to the two rows A and B after 37. In units of $10^{-12}$ B has 6396526521 left on the minus sheet at $26/20$. After 39 alone that becomes 2848402274. After 44 alone it is 651899002. In each case the other 97 tests pass too. Supply both and we have a deficit of 2896225245.[^money_left]

Keep any subset of lines 38 through 44 after the first 37. With this choice we can retire 96 of the tests. Line 38 spends too much on the plus sheet at $32/20$. Lines 40 through 43 each spend too much on the minus sheet at $26/20$. The smallest of those four charges is 8271780607. Nonnegative costs make each exclusion permanent.[^spend_once] This leaves just the choices among 39 and 44. We have tried them all. The smallest remaining allowance of A over all tests with **all seven** supplied is 49470847334.

**Could a different pair do it?** With 38 alone, only plus 32 rejects B. With 42 alone, only minus 26 rejects it. Both tests are compulsory.[^force_both]

That is a statement about continuing from **these two rows**. We used all 98 tests to obtain them. We can keep the two balances of B together with the numbers of the lines already used. Reordering the papers cannot change either sum.

**Take the sixes away again.** Erase all three disclosed traces. Start afresh with all 98 tests. With the first 167 lines, only $a_{19}$ is unsettled, at $-8$ or $-7$. The next line leaves, in increasing prime order,
$$
 -1,\ -3,\ -4,\ -5,\ -6,\ -6,\ -6,\ -8 .
$$
We can give back both sixes. We still know nothing from these tests about how many zeros we hid at the origin.

**Reproduce the measurement.** The [two computations](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/arithmetic.md) have different inputs. The producer uses the equation, positive sign and opposite signs of $g(it)$ at interval endpoints. It uses 1024 fractional bits and step $1/48$ to $|u|=10$, charging the omitted series, both grid tails and both alias tails. All 195 intervals pass. The reader uses rational enclosures of the cubic density and the gamma integral. The [replay](https://github.com/Protonk/Dovetail/blob/main/experiments/zero_seven.py) prints the 128 selections with the two balances. These exclusions need no rank hypothesis. Passing a test supplies no curve.

[^money_left]: Two separately affordable charges defeat the same allowance together exactly when either one exceeds the balance left by the other. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#money_left) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [How Deep? p.37](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#36-three-messages-while-the-desk-is-open)

[^force_both]: If two trials are each rejected by just one test and those tests differ, every selection preserving both rejections must keep both tests. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#force_both) · [Which Ten? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-we-strike-out-a-prime) · [How Deep? p.36](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#35-were-the-receipts-really-that-expensive)

[^spend_once]: Nonnegative charges can be added in either order. Exceeding the allowance on a subset rules out every extension. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#spend_once) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [How Deep? p.36](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#35-were-the-receipts-really-that-expensive)

<!-- page -->

## 30. Can I ask for any prime?

Start with a new rational elliptic curve. Give me its conductor. Keep GRH and the explicit formula. This time let every positive ordinate eventually be reported with its full multiplicity and with intervals that can be refined arbitrarily. Give lower counts, never spending an occurrence twice. Keep the centre hidden for ever.

**For every finite list of initial prime powers, a finite part of this record suffices to determine all their power traces.** The reader can recognize success without being told at what height the record is complete.

Put all prime powers in increasing order. Let $q$ be the first one still owed, $q'$ its successor. Recall the density on p.28. For $4/9<x<D$ it is strictly negative, since only the first term of $h$ remains and $h''(x)>0$. Choose a rational frequency between
$$
 \log q-D\quad\hbox{and}\quad
 \min\{\log q-4/9,\ \log q'-D\}.
$$
This interval is open and nonempty. At $\log q$ the coefficient of $c_q$ in the prime sum $J$ is strictly negative. All later prime powers are out of range. Subtract the known earlier terms. We have an interval for a known nonzero multiple of an integer.[^isolate_integer]

Why will it ever be narrow enough? Fix this frequency. The total weight is finite. For any positive tolerance a finite collection of zero occurrences leaves less than half that tolerance unspent. Eventually the observer has them all and can narrow their intervals until the remaining loss on them costs less than the other half. Both lower sums therefore approach their totals. Refine the known constants too. For a density $p_F$ supported on $[-b,b]$, insert the integral for the logarithmic derivative of the gamma function in §27. With Euler's constant $\gamma_E$ this gives
$$
 C(F)=2p_F(0)\left(\log\frac{Q}{1-e^{-b}}-\gamma_E\right)
 +2\int_0^b\frac{p_F(0)-p_F(x)}{e^x-1}\,dx.
$$
The singularity at zero is removable. Integrate on the cubic pieces with increasing precision. Fixed errors as in §28 could prevent success.

Enclose the negative coefficient away from zero. Divide with outward rounding, reversing the inequalities. Stop at one integer. Continue with the next prime power. We have given a stopping rule for each finite request. No date has been promised for an incomplete record. A sign change can miss an even multiplicity.

**What about the comparison on the third pass?** These measurements assigned every central occurrence weight zero. Recovering as many initial coefficients as we ask for has given us no direct certificate of that comparison. Which paper could I afford to lose if it were the last one I would ever receive?

[^isolate_integer]: An interval of width less than the absolute step cannot contain two different integer multiples of a nonzero real step. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#isolate_integer) · [Which Ten? p.19](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-a-finite-set-of-primes-see-the-whole-rank) · [How Deep? p.38](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#37-when-is-it-safe-to-forget)

<!-- page -->

## 31. Which difference did you keep?

On the fifth pass I have saved three gaps in order, at $-1,0,1$. You may send me one signed integer combination of them. I want to know whether we agreed on the third pass.

**Send the last less the first.** Take the even signal of §13. The first two agreements give a quadratic on the fifth pass and reflection removes the linear term. Write $F(t)=K+xt^2$ with $x=C_2/2=L''(E,1)/4$. The letter $x$ now names the coefficient. It stays at home while $t$ travels.

Your message is always zero. Give me the middle slip too, even if you think the constant on it will be useless.[^gap_three]

$$
\begin{gathered}
\forall K,x,l,m,r\in\mathbb R,\quad
(l=K+x\land m=K\land r=K+x)\\
\Rightarrow(r-l=0\land l-2m+r=2x)
\end{gathered}
$$

Send $b=l-2m+r$. The two outside slips each tell me the same change from the middle. I get the change twice. I can lose the common zero of the ruler. I can even interchange the two outside slips.

**What does twice buy?** Somebody offers to pay $C$ units for every unit of $|x|$. I am holding a bill $A$. Can I hand over the whole message $b$ at the same rate?[^twice_price]

$$
\forall A,C,b,x\in\mathbb R,\quad
b=2x\Rightarrow(A\le C|x|\iff 2A\le C|b|)
$$

Try $x=-1$, $C=1$, $A=2$. If we forget to double the bill it passes. Charged correctly it fails. A bill of one passes exactly.

**Was reflection essential?** Put back a linear term $Mt$. The message $b$ still works. The outside difference now gives $2M$. One question has been measuring the slope all along.

**The clerk changes two units.** He writes $2u$ for $u=|x|$ and four copies of a charge $w$ in place of one. Keep the rest of a comparison together as $t$. Can we copy the whole book into his units without dividing any of the integer coefficients?[^same_comparison]

$$
\forall a,c,u,w,t\in\mathbb R,\quad
(2a)(2u)+c(4w)+4t=4(au+cw+t)
$$

Mark every comparison that held with equality on one common set of readings. All the marks stay put. In particular $w\le u$ now reads $4w\le2|b|$. We have permission to translate a charge. Who gave us permission to make it?

[^gap_three]: For $K+xt^2$ the readings at $-1,1$ agree. The second difference is twice the change from zero to one. That change vanishes exactly for $x=0$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#gap_three) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler) · [String p.4](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#3-six-from-three-marks)

[^twice_price]: If $b=2x$, the comparison $A\le C|x|$ holds exactly when $2A\le C|b|$, including equality and either sign. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#twice_price) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler) · [String p.5](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#4-who-put-eight-on-the-bill)

[^same_comparison]: Doubling one reading and quadrupling another permits a change of coefficients multiplying the whole comparison by four. The sign and the equality case survive. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#same_comparison) · [Which Ten? p.102](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#was-the-point-in-my-list) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## I lost the spacing on both strips

This time the clerk gives me three consecutive marks on each of two strips. He has lost both origins and both scales along the strips. He remembers cutting all six marks without changing the opening of his dividers. He may have turned one strip round.

The first strip records $K+Mt+xt^2$. On the second I would like a bill whose leading coefficient is the area $A$ of two specified rational points $P,Q$. Use the canonical height pairing, with half the limiting logarithmic height for squared length. At the integer mark $t$ measure the area of $tP,tQ$. Each column has been multiplied by $t$. Even at a negative mark I get $t^2A$. Move only $Q$ and I get $|t|A$, which spoils the experiment.

Allow the clerk to add any constant and any multiple of $t$ to this second record too. Choose the rate $C$ before opening the strips.

**Keep just two numbers.** Add the outside readings and subtract twice the middle one on each strip. Call the answers $b$ for the gap and $d$ for the bill. With centre $u$ and stride $h$ the three squares give $(u-h)^2-2u^2+(u+h)^2=2h^2$. The constant and slope give zero. Use centre $v$ and stride $k$ on the bill.[^shared_stride]

$$
\begin{gathered}
\forall A,C,x,b,d,h,k\in\mathbb R,\\
(h\ne0\land h^2=k^2\land b=2h^2x\land d=2k^2A)\\
\Rightarrow(A\le C|x|\iff d\le C|b|)
\end{gathered}
$$

The same positive factor multiplies both sides. I can decide the comparison without recovering either coefficient. For the bill at integer marks I need the two points, or somebody able to measure their multiples.

**How do I know he used the same dividers?** He sends $(4,0,4)$ twice. Both strips could show $t^2$ at stride two about zero. At rate one I can pay exactly. Keep the first strip. The second could show $4t^2$ at stride one about zero. The very same six numbers now leave me short. At stride zero both messages vanish whatever I owe.

**What if he remembers the ratio?** Give me the ratio of the two nonzero strides. I can put the messages back on the same footing by multiplying each by the square of the other stride.[^stride_ratio]

$$
\begin{gathered}
\forall A,C,x,b,d,h,k\in\mathbb R,\\
(h\ne0\land k\ne0\land b=2h^2x\land d=2k^2A)\\
\Rightarrow(A\le C|x|\iff h^2d\le Ck^2|b|)
\end{gathered}
$$

Any common rescaling of $h,k$ in this last test cancels. For the second account take $h=2$, $k=1$. My two messages are both eight. With the correction I am asking eight to pay thirty-two.

I still need the two earlier agreements to read the analytic coefficient on the fifth pass. I still need a way to choose the points. Could the zeros choose them?

[^shared_stride]: With nonzero strides of equal magnitude, comparing the two second differences at rate $C$ gives exactly the comparison of the leading coefficients $A$ and $C|x|$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#shared_stride) · [Which Ten? p.103](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-marks-can-the-clerk-rub-out) · [How Deep? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-bills-can-i-bring-back) · [String p.8](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#7-a-visitor-with-a-semicircle)

[^stride_ratio]: For nonzero strides $h,k$ the gap and bill differences $b,d$ give $A\le C|x|$ exactly when $h^2d\le Ck^2|b|$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#stride_ratio) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## Can the two zeros make different requests?

Use the completed signal $g(z)$ with centre zero as in §13. On each of the following two equations its sign is positive. In $|z|<7/5$ there are [four zeros with multiplicity](https://github.com/Protonk/Dovetail/blob/main/notes/disc.md). Delete two copies at the centre. The sum of the remaining pair is zero. Write the pair as $\zeta,-\zeta$. Conjugation preserves the pair, so the product is real. On this page call that product $u=-\zeta^2$.

Give each of those two symmetric readings the same job. Choose the nearest abscissa of a rational point, awarding a tie to the left. Write the abscissa as $X=r/d^2$ in lowest terms with $|r|,d^2\le100$. Choose $2y+X\ge0$. Keep the two choices even if they agree.

**First try a pair that has separated.** On $y^2+xy=x^3-30x+41$ the remaining zeros are $\pm it$ with $1.23<t<1.24$. The sum chooses $(1,3)$. The product chooses $(31/25,231/125)$. The dividing mark between the two abscissas is $28/25$. Put the product back at zero and the second point disappears.

**Now use Stein's equation.** For $y^2+xy=x^3-x^2-79x+289$ the sum chooses $(0,17)$. The next abscissa to the right is $6/25$. For any two neighbours $a<b$, compare squared distances. The difference of right and left squares is $(b-a)(a+b-2u)$.[^nearest_midpoint]

$$
\forall a,b,u\in\mathbb R,\quad a<b\Rightarrow(2u\le a+b\iff(u-a)^2\le(u-b)^2)
$$

So each interior choice owns the interval between midpoints, open on the left and closed on the right. The neighbour on the left of zero is $-65/81$. Zero wins throughout $(-65/162,3/25]$. Even the [earlier bound](https://github.com/Protonk/Dovetail/blob/main/notes/disc.md) $|u|<1/(9\cdot10^8)$ fits inside. We get the same answer whether the pair has separated or stayed at home.

**I can arrange two different answers every time.** Delete the first choice before taking the second. Try this on the [two lists](https://github.com/Protonk/Dovetail/blob/main/reports/split/first.txt). The abscissa increases by $6/25$ on both equations. Now erase the product. Neither second answer changes.

**Did the second request pay for itself?** On the first equation the [strip calculation](https://github.com/Protonk/Dovetail/blob/main/notes/strip.md) gives $2.9996<L''(E,1)/4<2.9997$. Squaring the allowance lets us compare with a squared area. The two selected points cost less than $1.162$ in squared area using half the limiting logarithmic height. That bill still passes after erasure if we delete the first choice.

I wanted to be able to tell that the pair had separated. Which rule let me do that?

[^nearest_midpoint]: For $a<b$ the left endpoint is at least as close to $u$ as the right exactly when $2u\le a+b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#nearest_midpoint) · [Which Ten? p.102](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#was-the-point-in-my-list) · [How Deep? p.42](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-if-the-next-arrow-is-very-long)

<!-- page -->

## 32. A spare ruler in the drawer

Someone has left two contrasts on the desk. They are 56 and 112, the last line of the table in §21. I have also found three rulers. One was used for the entire walk.

Each ruler adds $et^2$ at position $t$. The three settings are $e=0,1/2,1$. I want the slope of the true quadratic at one. Write down an estimate. Keep a ruler beside it that could have given the recorded contrasts with that very slope.

**Try it at another radius.** At centre one, read twice the difference between the values at $1+r$ and $1-r$. For a true quadratic this gives four times the radius times the slope at one. For the site error it adds $8er$. At radius one the observed slope is therefore $56/4=14$. At radius two it is $112/8=14$ again.

| Setting | One possible true quadratic | True slope at one |
|---:|---|---:|
| $0$ | $1+7t^2$ | 14 |
| $1/2$ | $1+(13/2)t^2$ | 13 |
| $1$ | $1+6t^2$ | 12 |

I wrote down a possible quadratic for each slope in order to let you continue the walk. Take the new radius as large as you like. You may even see the entire measured signal. Each of my three choices gives $1+7t^2$ everywhere.[^site_receipt]

$$
\begin{gathered}
\forall e,r\in\mathbb R,\\
2((1+(7-e)(1+r)^2+e(1+r)^2)\\
\quad -(1+(7-e)(1-r)^2+e(1-r)^2))=56r
\end{gathered}
$$

I offer an error of one unit on the slope. It must cover every answer the observations still permit. Thirteen does it. Keep the middle ruler and its quadratic.

I am going to let you measure the ruler itself. Would you expect to need a larger allowance afterwards?

[^site_receipt]: At centre one, the contrast of $1+(7-e)t^2+et^2$ is $56r$ for every radius $r$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#site_receipt) · [Which Ten? p.104](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#20-bring-me-the-point) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip) · [String p.15](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#14-keep-the-pieces)

<!-- page -->

## How far from the half mark?

Take a separate standard whose true reading at one is known. Read it with the ruler used on the walk. The excess over the standard is $e$. The attendant compares this excess with a half and tells you just the distance between them.

**The distance is a half.** How much has this helped?

Put $x=14-2e$ for the slope you owe. Double the signed displacement of the excess from the half mark and call it $u$.[^unsigned_gauge]

$$
\begin{gathered}
\forall e,x,u\in\mathbb R,\quad(x=14-2e\land u=2e-1)\\
\Rightarrow (|u|=1\iff(x=12\lor x=14))
\end{gathered}
$$

The middle ruler has gone. If you want to keep thirteen on the desk, find a ruler for which the measured slope fourteen is one more than the true slope. That ruler adds a half at one. The attendant would have reported zero.

At error one, covering twelve requires $x\le13$ and covering fourteen requires $x\ge13$. You can still quote thirteen if you owe me only a number. Returning a ruler and a possible quadratic requires two. This is the full obstruction. In general, if the remaining slopes have extremes $l,h$, a permitted slope between $h-d$ and $l+d$ will do at allowance $d$. When none survives in that closed interval, every possible account fails.[^lost_slip]

**Send me the direction instead.** Suppose the attendant tells you only that the excess was at most a half. The first two rulers remain. Either slope covers them both at cost one. Giving the direction has lost us the high error setting. Giving the distance lost us the middle setting.

There is a charge for the new knowledge in both cases. I supplied a standard outside the walk and promised that the same ruler was used on it. Let the attendant reach into the drawer for a fresh ruler and even a perfectly signed reading can leave all three slopes on the desk.

[^unsigned_gauge]: For $x=14-2e$, the unsigned reading $|2e-1|=1$ permits exactly $x=12$ and $x=14$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#unsigned_gauge) · [Which Ten? p.104](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#20-bring-me-the-point) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip) · [String p.17](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#did-the-run-end-here)

[^lost_slip]: After an affordable opening, refusal with new attained extremes $l,h$ is equivalent to excluding every survivor from $[h-c,l+c]$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#lost_slip) · [Which Ten? p.105](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#where-can-i-put-the-pin) · [How Deep? p.44](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#in-which-order-shall-i-send-them) · [String p.16](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#which-piece-did-i-lose)

<!-- page -->

## Would a third contrast help?

Give the attendant the first ruler, the one without error. Keep its label from the reader. Have the attendant send these two truthful reports separately, in an order arranged before the walk.

* A gives the distance of the excess from a half. It is a half.
* B says that the excess is at most a half.

Judge each visit using only the reports then open. Write down a slope and hand over one compatible ruler and quadratic. Choose again after a disclosure. Keep every answer.

| Reports | True slopes still possible | Least error with a ruler |
|---|---|---:|
| Neither | $12,13,14$ | 1 |
| A alone | $12,14$ | 2 |
| B alone | $13,14$ | 1 |
| Both | $14$ | 0 |

Allow a fraction $c$ of the original difference between the extreme slopes. This fixes the allowance at $2c$ for the entire walk. Say $\mathcal{R}(c)$ if you can accept, must refuse and can accept again with A first, while you can accept at every visit with B first.[^gauge_window]

$$
\forall c\in\mathbb R,\quad
\mathcal{R}(c)\iff (1\le 2c\land c<1)
$$

With A first you need one at the opening and would need two at the next visit. With B first you can use thirteen until both reports arrive. Then bring fourteen. The time you first brought the right ruler may be earlier than the time it was forced.

**Send both reports late.** Let the attendant seal the distance on Monday and the direction on Tuesday. Deliver the direction on Wednesday and the distance on Friday. Which order did you experience? Which date belongs beside your first proof that the true slope is fourteen?

Every contrast on the original walk would have checked a proposed account with slope thirteen. A new radius asks the same question again. The standard asks a different question. If the signal is the one from the curve, what would supply such a standard? The little drawer of three errors is an assumption in this experiment.

[^gauge_window]: For prices $1,2,1,0$ at opening, distance alone, side alone and both, an allowance of $2c$ pays for all stages except distance alone exactly when $1\le2c<2$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#gauge_window) · [Which Ten? p.106](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-envelope-will-you-open-first) · [How Deep? p.44](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#in-which-order-shall-i-send-them) · [String p.17](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#did-the-run-end-here)

<!-- page -->

## What if the attendant moves the zero?

Mark the heights $4,2,1$ on a strip. For each pair let the attendant tell you the distance. Shake the three answers in a cup. If you draw a slip reading two, you know exactly which pair gave it. Let the attendant read each drop as a fraction of its starting height. You now draw a half. Which pair was it?

Moving the zero alone would have done no harm. **The attendant changed the unit as well.**

Here is a whole drawer of strips for which the first instrument works. I give you a finite table of positive heights with each at least twice the next. I circle some of them. You get the distance for each pair of circled heights, all in the same unit. You get no names.

Say the last height on the table is $u$. Distances from different pairs are separated by at least $u$. For the same start, subtract the two finishing heights. For different starts let the lower start be $b$. A drop from the higher start is at least $b$. A drop from $b$ is at most $b-u$.

**How sharp a pencil?** Let $p$ and $q$ be two proposed distances with $p$ the smaller. Write $x$ for the report. Allow error at most $e$ in either direction. Even two of the four inequalities suffice.[^marked_precision]

$$
\begin{gathered}
\forall p,q,u,x,e\in\mathbb R,\quad
(p+u\le q\land x-p\le e\land q-x\le e)\\
\Rightarrow u\le2e
\end{gathered}
$$

If $2e<u$, one report can have at most one pair of names. Compare it with the table. Provided at least two heights were circled, the complete cup gives every circle. At equality go back to the first strip. Let the distances one and two both be reported as a unit and a half. Either could have given the slip in your hand.

This may be an expensive kindness. Halve the last height and my guarantee asks for twice the precision. Take one more reading with the first strip still on the desk. Have I asked you to sharpen your pencil?

[^marked_precision]: On the same positive schedule through visit $N$, with each reserve at least twice the next, a reading within $e$ of two lengths identifies the same endpoints if $2e$ is below the last reserve. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#marked_precision) · [Which Ten? p.107](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-i-put-back-the-names) · [How Deep? p.46](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#how-much-for-a-postmark) · [String p.21](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#how-close-can-i-get-to-the-last-date)

<!-- page -->

## 33. Which way did the pencil slip?

The attendant brings back a drawer of distances. The figures on the slips are very close to integers. Before you sharpen your pencil, ask him **which were the integers**.

First let the distances be integers. He has written his estimates on the slips. Each can be wrong by at most $e$, in either direction. Does one of three distances equal the sum of the other two?

Put the proposed sum last. Add the first two and subtract the third. Call the true result $r$ and the one you see $s$. Then $|s-r|\le3e$. A nonzero $r$ has magnitude at least one.[^turnpike_estimated_equality]

$$
\begin{gathered}
\forall r,s,e\in\mathbb R,\quad
(6e<1\land(r=0\lor1\le|r|)\\
\land r-3e\le s\land s\le r+3e)
\Rightarrow (|s|\le3e\iff r=0)
\end{gathered}
$$

A true sum gives a reading within $3e$ of zero. A false one stays at least $1-3e$ away. This is the gap calculation in [Elder, Marçais and Kingsford, Theorem 15](https://doi.org/10.4230/LIPIcs.WABI.2026.20), here for a single triple. Keep the copies. To use two threes you must have two slips.

**Try equality.** With $e=1/6$ start with $1,1,3$. Add $e$ to the first two entries and subtract it from the last. You read $-1/2$. Start with $1,1,2$ and reverse all three errors. You read $-1/2$ again.

I kept the rest of the figures. They still settle the question. Round each estimate separately. That works all the way up to $e<1/2$. At a half even a single slip can have two parents.

Now the attendant tells me that he wrote the integers himself. The marks could have been anywhere on the strip.

[^turnpike_estimated_equality]: If three real estimates are each within $e$ of their respective integers, their signed addition residual has absolute value at most $3e$ exactly when those integers add, provided $6e<1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_estimated_equality) · [Which Ten? p.108](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#21-shall-i-send-nine) · [How Deep? p.48](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#40-how-long-a-strip-shall-i-buy) · [String p.22](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#15-may-i-cut-up-the-diary)

<!-- page -->

## Can the wrong ruler pay the right bill?

There is one positive integer label for each pair of distinct marks on a real line, with all copies and no names. Each label is within $e$ of the true distance. Take $3e<1$.

Stand at the leftmost mark. Put it at zero on a fresh ruler. Put every other mark at the integer on its slip from there. **Who gave us the names?** Nobody. Try this on any proposed history of the drawer.

For three marks in order the true lengths add. The labels must add too. Their discrepancy is an integer of magnitude at most $3e$.[^turnpike_label_addition] So the fresh ruler is strictly increasing and reproduces every label. At $e=1/3$ try lengths $4/3,4/3,8/3$ with labels $1,1,3$.

Choose a mark as cheaply as possible, paying its farthest distance to any other mark. Write $p$ for the price on the real line and $q$ for the price on the fresh ruler. Try each winning mark on the other ruler. Every distance it incurs changes by at most $e$. Thus $|p-q|\le e$.[^turnpike_grid_price]

$$
\begin{gathered}
\forall p,q,e\in\mathbb R,\quad
(2e<1\land(q=9\lor q=10)\land q-e\le p\land p\le q+e)\\
\Rightarrow (2p<19\iff q=9)
\end{gathered}
$$

**Will nine do?** Use the labels from the line below.

~~~text
0  1  3  8  10  12  13  14  17
~~~

Move 8 a distance $h$ either way, with $0<h\le e$. Leave every label alone. The mark you moved still wins. Moving it right costs $9-h$. Moving it left costs $9+h$. You can settle the question at nine and a half for this ruler and still be unable to settle it at nine.

[^turnpike_label_addition]: If three true lengths add and each is within $e$ of an integer label, the labels also add whenever $3e<1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_label_addition) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [How Deep? p.49](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-else-could-be-in-the-drawer) · [String p.22](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#15-may-i-cut-up-the-diary)

[^turnpike_grid_price]: If every corresponding marked distance differs by at most $e$, the two attained optimal marked prices differ by at most $e$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_grid_price) · [Which Ten? p.108](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#21-shall-i-send-nine) · [How Deep? p.50](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#a-million-empty-places) · [String p.23](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#what-was-on-the-back-of-my-hint)

<!-- page -->

## 34. Read the weights from the right

The attendant has tried a new predictor. He covers the reading at a half and fits a cubic through those at $0,1,2,3$. To try it out he lets me see the true reading too. He gives me the weights of the **error**, estimate less truth, multiplied by sixteen.

~~~text
position        0      1/2       1       2       3
weight          5      -16      15      -5       1
~~~

He reads the heights from the left. I start with the weights at the other end. I add them as I go. From right to left I get $1,-4,11,-5,0$.

Now start the heights at zero and let the successive increases be $a,b,c,d$. The two accounts agree.

$$
\begin{gathered}
\forall a,b,c,d\in\mathbb Z,\quad
-16a+15(a+b)-5(a+b+c)+(a+b+c+d)\\
=-5a+11b-4c+d
\end{gathered}
$$

**Why go backwards?** Suppose the signal increases by one just before the third station, then stays level. The last three weights alone apply to this new unit. Their sum is eleven. Every increase continues to the right end. Once I know its size and the sum waiting for it, I can charge it on arrival.

On any ordered finite file, put weight $-1$ at the probe in addition to the prediction weights. Combine weights if sites coincide. Call the resulting row $r_i$ and put $S_j=\sum_{i\ge j}r_i$. A rule reproducing constants has $\sum r_i=0$. For heights $f_0,\ldots,f_N$ the signed error is the sum of $S_j(f_j-f_{j-1})$ over $1\le j\le N$.[^sr_zero] Expand each height as its starting level plus its successive changes and count where each change occurs.

On a level signal the two of us might wait a long time for a difference. On a rising signal, how many tests will assure us that our error is small?

[^sr_zero]: For every finite signed row of total weight zero, the reading equals the sum of successive increments times suffix weights. Any starting level gives the same result. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#sr_zero) · [Which Ten? p.110](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#22-did-the-worst-cut-do-it) · [How Deep? p.51](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#41-how-far-apart-can-the-two-cuts-be) · [String p.25](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#16-which-piece-did-you-charge-me-for)

<!-- page -->

## How many signals must I try?

Test the steps. For each gap write zero up to it and one thereafter. If every answer is within $b$ of the truth then the same holds for **every** nondecreasing signal between zero and one.[^sr_sharp] Each increment is nonnegative and the increments total at most one. Conversely every test was an allowed signal. A step at a cut of largest absolute response attains the bound.

A row of weights can have a minus sign and still preserve the range of every rising signal. Try $3/4,-1/2,3/4$. The sums from the right are $3/4,1/4,1$. Now feed it $1,0,1$.

**Suppose the net error is zero.** I ask which cut made the largest charge in magnitude. The attendant gives me all the weights. He promises strictly positive increases and no vanishing step response at any gap.

Two charges must tie. With three, find the sign that occurs only once. The charge of that sign must pay for the other two together. Reverse all signs if necessary.[^cut_three]

$$
\forall a,b,c\in\mathbb R,\quad
(0<a\land0<b\land a+b+c=0)\Rightarrow(a<-c\land b<-c)
$$

The signs of the weights accumulated from the right settled my question before I knew any of the heights. Try four gaps. Use the cubic on the preceding page, starting at zero.

~~~text
increases              signed charges in sixteenths
58  35  25   5         -290    385   -100     5
58  25   5  35         -290    275    -20    35
~~~

Everything adds up. The true and predicted readings are both 58 each time. Even the same bag of increases lets me change the winning cut. Four gaps suffice, and the little sign argument tells us why I could not have played this trick with fewer.

**Which signal did the instrument find expensive?** The second unit step, both times. The actual signal once spent more on the first.

[^sr_sharp]: An absolute bound holds on every nondecreasing input between zero and one exactly when it holds on every unit step, for any fixed finite row of real weights. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#sr_sharp) · [Which Ten? p.111](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-he-put-under-the-cover) · [How Deep? p.52](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#which-unit-costs-the-most) · [String p.26](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#she-paid-me-back-to-the-penny)

[^cut_three]: With three nonzero charges summing to zero, if the first two have the same sign, the third has strictly greater magnitude than either. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_three) · [Which Ten? p.111](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-he-put-under-the-cover) · [How Deep? p.53](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#give-me-a-number-of-places) · [String p.26](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#she-paid-me-back-to-the-penny)

<!-- page -->

## Leave the jump where it is

Use $t=\cos\theta$ on $[-1,1]$. Read zero for $t<0$ and one for $t>0$. Either value at zero will do for the integrals. The Chebyshev expansion is the cosine expansion in $\theta$. Sum degrees zero through $n-1$ with $n$ positive and even.

Put $t=\sin u$. The constant term is a half. Integrating each cosine on $[0,\pi/2]$ gives the rest. For each odd $j<n$ add $(2/\pi)\sin(ju)/j$. The positive even degrees contribute nothing.

**Follow the first crest.** Differentiate with respect to $u$. The sum of cosines telescopes on multiplying by $2\sin u$, leaving derivative $\sin(nu)/(\pi\sin u)$. The first maximum to the right of the jump is at $u=\pi/n$. The odd indices are midpoints with spacing $2\pi/n$ on $[0,\pi]$ after rescaling. Thus the limiting height is

$1/2+(1/\pi)\int_0^\pi(\sin v)/v\,dv$, about $1.08949$.

That is the Gibbs overshoot. The station at which we read it moves towards zero.

**Keep all the coefficients I sent.** Average the $n$ sums ending at degrees zero through $n-1$. A mode of index $k$ occurs $n-k$ times.

$$
\forall n,k\in\mathbb Z,\quad (0<n\land0\le k\land k<n)
\Rightarrow(0<n-k\land n-k\le n)
$$

Positive multipliers on the coefficients alone would prove little. Look at the weights on the signal. On its even periodic extension in $\theta$, the averaging kernel against $dv/(2\pi)$ is $|\sum_{j=0}^{n-1}e^{ijv}|^2/n$. Expand the square. Each difference $k$ occurs $n-|k|$ times. The constant term is one. This kernel has total mass one and is everywhere nonnegative. Just as for a finite weighted average, the reading stays between zero and one.[^cut_average]

We have paid for that guarantee by changing the rule to Fejér averaging. We have spent no additional coefficient.

![The horizontal unit is $\pi/32$ in $u$. The first crest moves from two to one. The dashed curves use the averages of the same partial sums.](cut-crest.svg){width=92%}

[^cut_average]: A finite weighted average of readings between zero and one stays in that interval when its weights are nonnegative and sum to one. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_average) · [Which Ten? p.112](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#could-he-send-me-every-coefficient) · [How Deep? p.54](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#how-much-did-the-fold-change-the-count) · [String p.27](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-price-she-could-not-name)

<!-- page -->

## 35. Leave the coefficient file open

One observer gives me every Chebyshev coefficient of his signal. The other reads it at equally spaced points. I ask the second observer for an index. He sends me one report at every positive even degree.

**Which observer will catch a change first?** Try these two evenings. On the first I use $f(t)=1/(1+25t^2)$. On the second I use that same signal everywhere except at zero. There I have added one hundredth.

The first observer can keep his old file. In the integral against each cosine, the two integrands can differ only at $\theta=\pi/2$.

**What the second observer sends.** At degree $2m$ he interpolates from $i/m$, $-m\le i\le m$, and reads at $1-1/(2m)$. Include the probe at weight $-1$ to get prediction less truth. Order by increasing radius, pairing opposite sites. Before each gap add all the weights so far. Multiply this price by the drop across the gap. Each drop enters all the earlier readings. Summing the charges gives the error.

He sends the index of the largest charge in magnitude, reporting every tie. The index is $j$ for a gap starting at radius $j/m$ and P for the gap starting at the probe. I get neither the height, the size of the charge nor the net error.

Divide all the prices by the signed interpolation weight at zero. This gives the first drop price one. It is the only drop I changed. Let $a$ be its old charge, positive, and $b$ the greatest magnitude among its rivals. Call their difference $h=b-a$.[^near_lead]

$$
\begin{gathered}
\forall a,b,h,d\in\mathbb R,\quad h=b-a\Rightarrow\\
((a+d<b\iff d<h)\land(a+d=b\iff d=h))
\end{gathered}
$$

At a positive lead, paying exactly the lead adds zero to the report. Paying more leaves zero alone. How long could the two reports agree if I had to spend the whole hundredth?

[^near_lead]: When $h=b-a$, a revision $d$ leaves $a+d$ below $b$ exactly for $d<h$ and puts them level exactly for $d=h$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_lead) · [Which Ten? p.115](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#it-must-go-down-all-the-way) · [How Deep? p.61](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#thirteen-steps-out-and-ten-steps-back) · [String p.32](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#a-rehearsal-without-the-receipt)

<!-- page -->

## Put zero on the account first

Here is a short way to repeat the clerk's calculation. Measure in grid units. Put $a=m-1/2$ for the probe, and

$p_i=\binom{2m}{m+i}/\binom{2m}{m}$, $\quad d_i=a^2/(a^2-i^2)$, $\quad r_i=p_i d_i$.

Divide the Lagrange product at $i>0$ by the one at zero. Cancelling gives $(-1)^i p_i a/(a-i)$. For $-i$ replace $a-i$ by $a+i$. Thus the pair contributes $2(-1)^i r_i$.

The price through $j$ is $(-1)^j v_j$ with $v_0=1$ and $v_i=2r_i-v_{i-1}$ for $1\le i<m$. The price at P is $-2(-1)^m r_m$, since the whole row sums to zero. Take drops between consecutive radii in

$0,1/m,\ldots,(m-1)/m,\ 1-1/(2m),\ 1$.

**Why won't a unit step farther out cost more?** For $m\ge3$ the $r_i$ decrease strictly through $m-1$. Use $p_i/p_{i-1}=(m-i+1)/(m+i)$. Clearing denominators gives the following difference with $A=a^2$.[^near_order]

$$
\begin{gathered}
\forall m,i,A\in\mathbb R,\quad
(m+i)(A-i^2)-(m-i+1)(A-(i-1)^2)\\
=(2i-1)(A-i^2-(m-i+1))
\end{gathered}
$$

The last factor is smallest at $m-1$, where it is $m-11/4$. Since $2r_0-1=v_0=1$, induction gives $2r_i-1\le v_i<1$ at each positive index before P. In particular $|v_i|<1$. At P use $|d_m|<m$ and $\binom{2m}{m}>2m$.

I can therefore bound the revised bill at every other gap without finding which of them won.

[^near_order]: The difference $(m+i)(A-i^2)-(m-i+1)(A-(i-1)^2)$ factors as $(2i-1)(A-i^2-(m-i+1))$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_order) · [Which Ten? p.116](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-does-a-central-interval-cost) · [How Deep? p.56](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#42-name-a-day-after-which-i-may-stop-counting) · [String p.28](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#17-which-pins-did-we-agree-to-meet-at)

<!-- page -->

## Is this the last matching report?

Here are my reports with outward bounds on the old lead. The units in the last two columns are hundred millionths, after the division on page 44.

~~~text
m           old    revised      lower       upper
8             0          0   -1453941    -1453940
9             1          1    2545990     2545991
138           7          7    1009511     1009512
139           7          7    1000512     1000513
140           7          0     991601      991602
141           7          0     982779      982780
~~~

I used the [rational recurrence](https://github.com/Protonk/Dovetail/blob/main/experiments/near.py) at **every** $m$ from 1 through 500. The centre wins alone through 8 on both sheets. From 9 through 139 the smallest lead is at 139, still above a hundredth. From 140 through 500 the revised centre wins alone and the original one loses. The [integer products](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Packet.lean) check the four contests at 139 and 140 separately.

**I owe you all the later reports.** Between radii $x\le y$ the drop is $25(y-x)(x+y)/((1+25x^2)(1+25y^2))$. Take $u=5x,v=5y$. Complete two squares.[^near_rise]

$$
\forall u,v\in\mathbb R,\quad 2(u+v)\le2+u^2+v^2
$$

So the drop is at most $5(y-x)\le5/m$. All rival prices have magnitude below one. At $m\ge500$ the added hundredth alone pays for every rival. On the original sheet the first neighbour beats the centre for every $m\ge9$. Indeed $v_1\ge(m-1)/(m+1)\ge4/5$ and the ratio of drops is $3m^2/(m^2+100)$. Their product exceeds one.

The last agreement was at degree **278**. If I can choose a smaller positive addition, I can keep any finite opening. Pay less than every positive lead in it. The added amount will still win eventually.

[^near_rise]: For $m>0$ and $0\le x\le y\le x+1$, the drop of $1/(1+25t^2)$ between $x/m$ and $y/m$ lies between zero and $5/m$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_rise) · [Which Ten? p.115](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#it-must-go-down-all-the-way) · [How Deep? p.57](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#a-price-good-at-every-cut) · [String p.31](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#ask-the-string-for-one-bit)

<!-- page -->

## Now start with the missing weights

I want to know whether a distant cut can win if the signal starts very flat. Bounding every price by one is much too expensive. But I know the total weight. Let $w$ be the original interpolation weight at zero. Leave out the probe for a moment. The weights reproduce constants and sum to one. Subtract what lies outside my interval.

$(-1)^j v_j=1/w-2(-1)^m r_m-2\sum_{i=j+1}^{m-1}(-1)^i r_i$.

The last sum costs at most its first magnitude, zero if empty. This is where starting at the other end helps. We pay only for terms we left out. If $h$ pays for the reciprocal weight, $b$ for the outer pair and $c$ for that alternating sum, the account is as follows.[^near_reverse]

$$
\begin{gathered}
\forall x,y,z,h,b,c\in\mathbb R,\quad
(-h\le x\land x\le h\land -b\le y\land y\le b\\
\land -c\le z\land z\le c)
\Rightarrow (-(h+b+2c)\le x-y-2z\\
\land x-y-2z\le h+b+2c)
\end{gathered}
$$

**Price the three entries.** The central Lagrange product gives $|w|=\binom{4m}{2m}\binom{2m}{m}/(4^{2m}(2m-1))$. Multiply the odd numerators, omitting the central factor, and divide by $(m!)^2$. Take the largest term in the binomial sum of order $4m$ and use $\binom{2m}{m}\ge2^m$. Thus $h=(4m+1)(2m-1)2^{-m}$ and $b=2m\,2^{-m}$ suffice. The latter also pays for P.

The ratios on page 45 lose $(2i-1)/(m+i)$ from one. Hence $p_i\le\exp(-i^2/(2m))$. Take $m\ge8$. Through halfway $d_i\le2$, later $d_i\le2m$ until the outer pair. Beyond any fixed positive radius these costs fall exponentially. Even multiplying the bill by a fixed power of $m$ cannot keep a bounded drop there in the contest against a trial of fixed positive size in those units.

[^near_reverse]: If $h,b,c$ bound the magnitudes of $x,y,z$ respectively, the magnitude of $x-y-2z$ is at most $h+b+2c$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_reverse) · [Which Ten? p.117](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#could-the-last-gap-win) · [How Deep? p.59](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#where-did-the-half-come-from) · [String p.29](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#they-have-both-come-back-to-my-hand)

<!-- page -->

## Who moved the crest?

Go back to the jump on page 43. Keep $n$ even, sum degrees zero through $n-1$ and take $t=\sin u$. The derivative in $u$ is $\sin(nu)/(\pi\sin u)$. Neither observer may change the coefficients or average the partial sums.

I give one observer marks at intervals $\pi/n$ and the other marks at intervals $\pi/n^2$. They start at the jump. I ask each to tell me how many intervals it takes to get to the first crest.

**One says one. The other says $n$.** Measure angles in units of $\pi$. The first observer has reached $u$ in these new units, the second has step $s$.[^near_crest]

$$
\forall n,u,s\in\mathbb R,\quad
(0<n\land nu=1\land n^2s=1)\Rightarrow u=ns
$$

![The same sum for eight modes. Dots mark the two observers' samples. The first crest is marked on both scales.](near-crest.svg){width=94%}

I can let $n$ increase. Each pair of reports is about one and the same crest. The two counts get farther apart. The angle goes to zero.

**Keep both allowances.** Suppose the observer converts a count to a position $y$ and then the printer rounds it to $x$. If each misses by at most a twelfth in the final units, what can I promise about the true position $z$?[^near_errors]

$$
\begin{gathered}
\forall x,y,z\in\mathbb R,\quad
(12(x-y)\le1\land12(y-x)\le1\\
\land12(y-z)\le1\land12(z-y)\le1)\\
\Rightarrow(6(x-z)\le1\land6(z-x)\le1)
\end{gathered}
$$

If the printer rounds before the change of units I must convert the error as well. Half a mark costs $1/(2n)$ from one observer and $1/(2n^2)$ from the other, in units of $\pi$. Now magnify each position by $n$. Which observer can still promise me a twelfth?

[^near_crest]: If $n>0$, $nu=1$ and $n^2s=1$, one interval of length $u$ is $n$ intervals of length $s$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_crest) · [Which Ten? p.113](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#23-would-one-more-coefficient-do-it) · [How Deep? p.56](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#42-name-a-day-after-which-i-may-stop-counting) · [String p.28](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#17-which-pins-did-we-agree-to-meet-at)

[^near_errors]: Two successive changes of at most a twelfth each in the same units cost at most a sixth together. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_errors) · [Which Ten? p.118](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-would-i-charge-for-my-answer) · [How Deep? p.60](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-would-a-twelfth-cost) · [String p.30](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#send-me-the-number-before-you-name-the-pin)

<!-- page -->

## 36. Could you do it again?

I once had the third gap. I want you to give it back to me. You may have both individual readings on the fifth pass at $-1$ and 1. My old notebook stays with me.

Call the two rows in §12 $A$ and $B$. At the positions 2 through 6 they were

~~~text
      A       6     −24      36     −24      6
      B     119    −416     546    −320     71
~~~

I use $(u-v)A+vB$, where each of $u,v$ can be one or two. By the moments we computed there the third gap is $12v$ and the fifth is $D_5(x)=6u+6v(x^2-1)$. At either end you receive $(0,-6u)$. You can check both totals. They pass either way.

**Your first offer.** Double the outside gap. Here are four equally likely files if I draw the two numbers fairly and independently.

| $(u,v)$ | $(1,1)$ | $(1,2)$ | $(2,1)$ | $(2,2)$ |
|---|---:|---:|---:|---:|
| My old slip | 12 | 24 | 12 | 24 |
| Your offer | 12 | 12 | 24 | 24 |

I could exchange the two rows of replies without changing either tally. You have given me back my number half the time. Once you have seen the outside readings your offer is fixed. Sending it again gives no fresh draw.

**Your second offer.** Let you have the middle as well. Put $a=D_5(1)$ and $b=D_5(0)$.[^again_outside]

$$
\begin{gathered}
\forall u,v,a,b\in\mathbb R,\quad
(a=6u\land b=6(u-v))\\
\Rightarrow (2(a-b)=12v\land (2a=12v\iff u=v))
\end{gathered}
$$

Suppose I promised to use only the first and last files. Your first offer would have been quite good enough. The promise would have done the work of a third observation.

[^again_outside]: If $a=6u$ and $b=6(u-v)$, then $2(a-b)=12v$, while $2a=12v$ exactly when $u=v$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_outside) · [Which Ten? p.122](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#he-has-given-it-back-six-times) · [How Deep? p.64](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#may-i-charge-for-looking-at-forty-four) · [String p.33](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#18-can-you-put-the-pin-back)

<!-- page -->

## How much of the middle do you need?

Choose one more place $0\le x<1$. This time I give you the gap there, with any error from $-e$ to $e$ allowed. Both end readings are still exact. I promise $e\ge0$. My old third gap must be returned exactly.

You know $u$. The two possible new readings before error are $6u-12(1-x^2)$ and $6u-6(1-x^2)$. Call them $a,b$ in that order. Half their distance is $h=3(1-x^2)$.

What will you do with a reading at $a+h$?

If it is allowed, both files may have sent it. If $e<h$ every allowed reading belongs to just one interval. Choose the corresponding value of $v$ and send $12v$. At equality the ends touch and we lose the guarantee.[^again_touch]

$$
\begin{gathered}
\forall a,b,h,e\in\mathbb R,\quad (a+2h=b\land0\le h)\\
\Rightarrow ((\exists z\in\mathbb R,\quad
a-e\le z\land z\le a+e\\
\land b-e\le z\land z\le b+e)\iff h\le e)
\end{gathered}
$$

I now offer you a more accurate instrument at each visit. There is a condition. Each time you must take it a little nearer the right end.

| Visit $n$ | Position $x$ | Allowed error $e$ |
|---|---|---|
| 1 | $1/2$ | $12/9$ |
| 2 | $2/3$ | $12/10$ |
| 3 | $3/4$ | $12/11$ |
| $n$ | $n/(n+1)$ | $12/(n+8)$ |

I keep every reply. The returning observer has only today's readings and the rule. At which visit would you last take the job on those terms?

[^again_touch]: At $x=n/(n+1)$ for $n\ge1$, the two closed error intervals about $6u+6v(x^2-1)$ for $v=1,2$ meet exactly when their common radius is at least $3(1-x^2)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_touch) · [Which Ten? p.121](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-day-did-you-lose-it) · [How Deep? p.62](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#43-can-you-send-me-my-colour-again) · [String p.35](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-attendant-gets-a-better-gauge)

<!-- page -->

## The better instrument arrives

Clear the positive denominators in $e<h$. The price on the left will overtake the allowance on the right.[^again_fifth]

$$
\begin{gathered}
\forall n\in\mathbb Z,\quad 1\le n\Rightarrow\\
(4(n+1)^2<(2n+1)(n+8)\iff n\le4)
\end{gathered}
$$

Subtract the right side of the inequality from the left. The difference is $(n-5)(2n+1)+1$. It is negative through four. At five we lose by a single unit. From then on the product is nonnegative.

![A close look at the ends of the two intervals for $u=1$. The rulers show displacement from the midpoint of each pair.](again-ends.svg){width=96%}

On the fourth visit the margin $h-e$ is $2/25$. On the fifth it is $-1/156$. At $u=1$ the two possible true readings are $7/3$ and $25/6$. Try $13/4$. It is $11/12$ from each and the allowance is $12/13$.

You can send me the right answer on visit five. You can even know you are right. A reading of $25/6$ rules out the file with true reading $7/3$. But if you accept the job you must also tell me what to do with $13/4$.

There was no need to toss a coin to decide which error to send. The question was whether you could always answer. I had only to be entitled to send the same number twice, once on each of two files.

[^again_fifth]: With radius $12/(n+8)$ at $n/(n+1)$ the two readings for a fixed $u$ cannot coincide for $1\le n\le4$. At five with $u=1$ both allow $13/4$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_fifth) · [Which Ten? p.120](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#24-can-you-give-me-my-point-again) · [How Deep? p.63](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-did-you-know-at-forty-five) · [String p.35](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-attendant-gets-a-better-gauge)

<!-- page -->

## May I see the terms of hire?

At each visit from five onward I can still send the midpoint. Today's two files have the same readings at the ends and a common permitted reading inside. This proves the last date even though the places change. I never had to derive tomorrow's readings from today's.

Here is a second agreement I might have made with the instrument maker. Leave everything through visit five alone. Starting on visit six restrict the error to $1-x^2$.[^again_repair]

$$
\forall x,e\in\mathbb R,\quad
(x^2<1\land e=1-x^2)\Rightarrow e<3(1-x^2)
$$

Now the job can be done at every visit from six on. At any finite visit an **exact** reading would have done it too. We never quite reach the right end.

**Give me your diary.** On one file let the instrument happen to read exactly every time. I have two copies of that whole diary, one made under each agreement. Your calculations from the entries can be correct to the last place. Which maker employed you?

Even an endless diary of these readings will leave open whether there was a last visit on which the job could always be done. The difference between the agreements lives in an error the instrument need never make.

Suppose these are the only two agreements. You know the file is fixed, have my exact diary and on visit seven receive a dated copy of the first agreement covering the whole engagement. You can now certify visit four. An argument from the entries alone would have had to work for the second maker too.

One last alteration. Give each new observer the fourth slip with its position, allowed error and outside readings. It still determines the old answer. What I allowed the observer to remember has just bought as much as all the repairs.

[^again_repair]: From five on the scheduled intervals share their midpoint. Shrinking both radii to $1-x^2$ separates them again at every such visit. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_repair) · [Which Ten? p.121](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-day-did-you-lose-it) · [How Deep? p.62](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#43-can-you-send-me-my-colour-again) · [String p.36](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#who-kept-the-fourth-slip)

<!-- page -->

## 37. How much of the tower got wet?

A drop of water goes round the tower. At every storey it advances the same irrational fraction of a turn. A vane occupies the same arc on every floor. I know what fraction of the floor it occupies. Can I promise **this drop** a meeting with the vane before it comes out at the bottom?

Here is one way to buy a promise. On a circle of length one let $w$ be the integral of the indicator of the wet part. Keep its pointwise total variation $v$, counting whatever values you actually assign to the ends. For a single proper arc of positive length I can use two. For a union of $k$ such arcs I can use $2k$.

Pay attention to the number of floors. At a denominator $q$ of a continued fraction convergent of the step, Denjoy–Koksma bounds the error in the count $t$ of meetings by $v$ on either side of $qw$, for every starting point. I am borrowing this theorem from Herman, theorem 3.1, p.73. I need only the lower estimate.[^seam_cost]

$$
\forall q,w,v,t\in\mathbb R,\quad
(qw\le v+t\land v<qw)\Rightarrow0<t
$$

The carpenter may choose where to start the drop after inspecting every vane. The bill is still good.

There are two ways I can do better with a particular tower. I can save floors by inspecting the positions of the vanes. I can sometimes dispense with the estimate altogether by asking the carpenter **which edge he planed away**.

[^seam_cost]: If a count $t$ satisfies $qw\le v+t$, the strict budget $v<qw$ forces a positive count. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_cost) · [Which Ten? p.124](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#25-which-twenty-four) · [How Deep? p.67](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#take-the-top-floor-off) · [String p.37](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#19-will-you-take-it-taut)

<!-- page -->

## Keep the little interval still

Take the scale on which *Landfall* counts halving reports. In There and Back Again, §12, the new opening is either $9/8$ or $3/4$ times the old one. Put $\theta=\log_2(3/2)$. Divide the change in logarithm to base two by $\theta$. The two answers are $z=2-1/\theta$ and $z-1$. Either gives the same turn.

In the book the opening under investigation stays put while further reports cut up the possible openings. The cut from report seven leaves a shaded interval $[1-e,1)$ with $e=7z-2$. Twenty-four consecutive columns carry the same strokes.

Here I bolt a vane over that interval and **move the opening**. The drop arrives at floor one at $x$, then at $\{x+z\}$, then at $\{x+2z\}$ and so on. The second carpenter leaves the very first point of the interval dry. He has the same width, the same variation and the same step.

Check $3^{53}>2^{84}$ and $3^{41}<2^{65}$ to put $\theta$ between $31/53$ and $24/41$. Thus $9/31<z<7/24$. Irrationality follows by comparing powers of two and three.[^seam_clock]

$$
\begin{gathered}
\forall z,e,d\in\mathbb R,\quad
(9<31z\land24z<7\land e=7z-2\land d=7-24z)\\
\Rightarrow(0<d\land d<e\land e<1\land24e+7d=1)
\end{gathered}
$$

What would the variation estimate have cost me? Check $3^{359}>2^{569}$ and $3^{306}<2^{485}$. This puts $z$ between $61/210$ and $52/179$. The continued fraction begins $[0;3,2,3,1,5]$. The convergent denominators are $1,3,7,24,31,179$ so far. Since $31e<2<179e$, the first of these to pay my bill is 179.

I have two sizes of gap which will exactly fill a circle. I have yet to show you the gaps.

[^seam_clock]: For $z=2-\log 2/(\log 3-\log 2)$ the pairs $(7,2),(24,7)$ have determinant one in the stated order and $0<7-24z<7z-2<1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_clock) · [Which Ten? p.125](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#the-slip-already-in-the-drawer) · [How Deep? p.68](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#buy-them-one-at-a-time) · [String p.38](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#would-a-lift-help)

<!-- page -->

## Start with the dry part

Place marks $\{jz\}$ for $0\le j<31$. Go from index to index by adding seven modulo thirty-one. The move advances the mark by $e$ if $j<24$, by $d$ otherwise. This visits every index once. The positive advances add to one turn, so we have walked the marks in order.

Slide the vane instead of the marks. In a gap of length $g$ the positions in which a vane of width $e$ can miss both ends have length $y=\max(0,g-e)$.[^seam_width]

$$
\begin{gathered}
\forall g,e,y\in\mathbb R,\quad
(0\le y\land g-e\le y\land(y=0\lor y=g-e))\\
\Rightarrow((y=0\iff g\le e)\land(0<y\iff e<g))
\end{gathered}
$$

Remove mark 30. Its neighbours are 23 and 6. There is now one gap of length $e+d$. Both carpenters report dry length $d$ after thirty floors. Put the mark back. Both now report zero.

Will you let me send the drop down?

If both ends of the vane are open I can lodge it exactly between two successive marks in twenty-four ways. If it owns its first point I cannot do it once. Each new mark $31+j$, for $0\le j<24$, goes $e-d$ beyond mark $j$. Each removes just one of the twenty-four difficulties.

For **every** number of floors the two reports of dry length agree. Up to any finite floor only finitely many positions can be affected by the plane.

[^seam_width]: A nonnegative missed length equal to the larger of zero and $g-e$ vanishes exactly for $g\le e$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_width) · [Which Ten? p.126](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#the-two-dates-on-each-complaint) · [How Deep? p.69](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#the-floor-on-which-you-got-the-bill) · [String p.39](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#a-receipt-for-a-single-pin)

<!-- page -->

## What comes with the measurement?

Cut the starting circle at every translated end for a fixed number of floors. If every vane owns its left end and gives up its right, the verdict on a cut belongs to the cell immediately following it. Supply a lower bound $h>0$ on these cell widths and a certified wet fraction $c>1-h$. A missed cell of width $w$ would cost too much.[^seam_finite]

$$
\forall c,h,w\in\mathbb R,\quad
(h\le w\land1-h<c)\Rightarrow1<c+w
$$

At equality one whole cell can escape. Two half circles on one floor, one wet and one dry, will do. Open the wet intervals at both ends and even a wet fraction of one can leave the carpenter his choice of twenty-four dry starts.

![The horizontal trip runs on a joint. The missing lines are exaggerated. The shaded interiors stay put when the joints are removed.](seam-board.svg){width=96%}

Try a square torus. Humbert, Privat and Trélat colour each little **closed** square independently with probability $p$. For fixed travel time greater than zero, the infimum over unit speed straight rays of the fraction of time in colour converges in probability to $p$ as the mesh shrinks (theorem 2, pp.435–436). Even a ray chosen after seeing the board is covered by the bound.

Erase the grid lines. The area of every board survives exactly. A ray running along a joint can now stay dry forever.

I would like the carpenter's drawing back with the measurement. Did he give me the lines?

[^seam_finite]: For a finite list of cells of widths at least $h>0$, total missed width strictly below $h$ rules out every missed cell. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_finite) · [Which Ten? p.127](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#did-eve-ever-join-the-queue) · [How Deep? p.66](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#44-how-many-floors-shall-i-order) · [String p.40](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#lay-the-string-along-the-gap)

<!-- page -->

## 38. Can the unmeasured part do that?

On p.56 I asked for the drawing of the wet squares. Sometimes the different measurements themselves will tell me that no drawing could do what I ask.

Try the signal of §28. At 37 lines row B could pay every charge. Look again at the missing ordinates. There is only **one** set of them.

Write $\theta=t/20$ and $z=\exp(i\theta)$. Keep the conductor 234446, the given three traces, modularity and GRH. Count each pair with weight $2W(t)$, where $W(t)=\sin^6(t/9)/(t/9)^4$ and $W(0)=0$. In each interval remove just the lower mass calculated on p.29 before multiplying by the cosine factor. Remove it at the angle of a pair in the interval. All excess and the whole tail stay in a positive measure.

The total before subtraction is known from the conductor since $2/3<\log2$. The measure left has mass at least 224959978394 in units of $10^{-12}$. Against it integrate $1-\cos6\theta$, $1+\cos32\theta$ and $1-\cos26\theta$. The three upper bounds on B are 73123755503, 55788433282 and 6396526521.

**Put two arrows on the circle.** Take $x+iy=z^6$ and $u+iv=z^{32}$. Their scalar product is the third cosine. Square the length from the first arrowhead to the second translated one unit to the right.[^exact_arrows]

$$
\begin{gathered}
\forall x,y,u,v\in\mathbb R,\quad \\
(x^2+y^2=1 \land u^2+v^2=1)\\
\Rightarrow (1-x+u)^2+(v-y)^2=3-2x+2u-2(xu+yv)
\end{gathered}
$$

Twice the three integrals added together must therefore cover three times the remaining mass. Even their upper bounds miss by 404262504570. B cannot pay. Neither 38 nor the combination of 39 and 44 has arrived.

In §29 you had permission to ask two questions separately. Joining three answers has spared you a wait. How many more questions are in the file?

[^exact_arrows]: Two unit arrows and the unit translation give the three cosine terms by expanding a squared distance. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_arrows) · [Which Ten? p.128](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#26-how-soon-could-you-have-told-me-ten) · [How Deep? p.70](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#45-would-you-have-had-to-leave-a-message) · [String p.41](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#20-how-much-calculation-does-the-string-need)

<!-- page -->

## Charge the square before rounding

I can give you a nonnegative test with a large negative coefficient. Try $|1-2z+z^2|^2$. You get $6-8\cos\theta+2\cos2\theta$. For the middle term I must use a **lower** bound on a cosine total when I want an upper bound on the bill.

Take $q(\theta)=|\sum_{i=0}^{49}h_i z^i|^2$ for any real list. The constant is $\sum h_i^2$. At frequency $j>0$ the coefficient $a_j$ is $2\sum_i h_i h_{i+j}$, with zeros beyond the end. Differences never take us outside the original range. Sections 27 and 28 give both ends for each cosine total by subtracting the unmodulated mass from the plus test or subtracting the minus test from that mass.

**What can I charge for one pair?** At the midpoint angle $b$ keep the value and slope of the whole square. The angular radius is $d=1/(40\cdot10^6)$. A bound for the second derivative in magnitude is $K=\sum_{j>0}j^2|a_j|$. By Taylor's theorem twice the value anywhere in the interval is at least $2q(b)-2d|q'(b)|-d^2K$. Take zero instead if this is negative.

Let $v$ bound the midpoint value below, $s$ the absolute slope above. If $l$ is the rounded lower mass and $p$ the actual mass, here is the rule for a proposed nonnegative debit per unit $w$ and true value $y$.[^exact_debit]

$$
\begin{gathered}
\forall v,s,d,K,l,p,w,y\in\mathbb R,\quad \\
(0\le l \land l\le p \land 0\le w\\
\land 2w\le 2v-2ds-d^2K \land 2v-2ds-d^2K\le 2y)\\
\Rightarrow lw\le py
\end{gathered}
$$

[Try four lists](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/joint.md) at line 14. The old separate tests leave 18018 rows. Charging those squares leaves 12043, 3293, 830 and one. Suppress even the three given traces and five lists suffice at 44. The same eight entries survive.

At lines 13 and 43 an alternative survives **every** such square. Put a full pair at each midpoint. The matrix of the remaining cosine totals at differences of indices is positive definite on the alternative. The check uses outward rounding even on this side of the argument.

[^exact_debit]: A lower mass and a nonnegative debit per unit bounded by the Taylor estimate cannot overcharge the true pair. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_debit) · [Which Ten? p.129](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-many-of-the-eight-did-you-need) · [How Deep? p.73](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#watch-the-two-shortened-gaps) · [String p.41](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#20-how-much-calculation-does-the-string-need)

<!-- page -->

## Keep the totals and lose the pairings

On p.49 my number was $12v$ and yours was $12u$. Use all four files once. You have returned two twelves and two twenty-fours. So have I.

**Can we count the mistakes from totals?** Let a supervisor also keep a second account. Enter every file with my twelve once, every file with my twenty-four twice. Count the very same replies again. You see only the two outside readings as before.

| | My twelves | My twenty-fours | Your twelves | Your twenty-fours |
|---|---:|---:|---:|---:|
| First | 2 | 2 | 2 | 2 |
| Second | 2 | 4 | 3 | 3 |

For any finite set of possible answers assign distinct positive integer weights. Use one for twelve and two for twenty-four. For each answer of weight $t$ keep the two differences $e_t,f_t$, always **returned less original**. On a line whose original has weight $x$ and reply has weight $y$, the contribution to $\sum_t t^2 e_t$ is $y^2-x^2$. To $\sum_t t f_t$ it is $x(y-x)$. Subtract twice the second number from the first.[^exact_books]

$$
\forall x,y\in\mathbb Z,\quad y^2-x^2-2x(y-x)=(x-y)^2
$$

Add down the file. The resulting sum is zero precisely when every line is right. With these two weights each wrong line costs one. The first differences vanish and the second are $1,-1$. We have two mistakes. We can discard all the pairings after posting the entries.

If you have a table of replies indexed by record and ticket, try every ticket on every file. A table giving zero is possible just when the record determines the answer. Otherwise some ticket on a shared record would owe two replies.

**Change clerks between accounts.** Give each six tickets per file. On every file the first returns three twelves and three twenty-fours, the second two twelves and four twenty-fours. Each makes twelve errors in 24 trials. Yet the first ordinary totals are $12,12$ and the second weighted totals are $12,24$. Both match the originals. The square needed the same $y$ twice.

[^exact_books]: On a trial with labels $x,y$, the two changes in weighted totals recover the squared error. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_books) · [Which Ten? p.131](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#two-visits-without-drawing-lots) · [How Deep? p.75](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#47-did-i-need-a-fair-coin) · [String p.43](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-attendant-hands-back-ten-pins)

<!-- page -->

## A drawing with a price for every ray

Take the unit square torus on p.56. I can offer the carpenter a drawing for a specified fraction $0\le p\le1$ and travel time $T>0$. His work has to stand up to **every** straight ray at unit speed, even along a joint.

For a positive integer $m$ mark the places where the fractional part of $m^2F$ belongs to $[0,p]$, with $F(x,y)$ the sum of the squared distances of $x$ and $y$ to the nearest integers. Wet every closed square of side $m^{-3}$ meeting a mark. For rational $p$ the extreme values of $F$ on each square suffice to make the drawing by rational comparisons.

The gradient has length at most $\sqrt2$ wherever defined. By continuity across the seams the variation of $m^2F$ across a cell is at most $2/m$. The drawing therefore lies between two phase tests whose widths differ by at most $4/m$. Take the whole circle if enlargement fills it.

**Follow one ray.** Cut wherever either coordinate crosses a half-integer. A coordinate fixed on a seam takes no cut. There are at most $3+\sqrt2 T$ pieces by adding the two absolute displacements. On each piece $F=(t-a)^2+b$ since speed is one.

Set aside $|t-a|\le1/m$ at cost at most $2/m$ in time. On either side substitute $u=m^2F$. The absolute derivative of the inverse is monotone and at most $1/(2m)$. The periodic interval indicator less its mean has a primitive of oscillation at most one. Start the primitive at zero at the end of larger inverse derivative. Integration by parts then gives cost at most $1/(2m)$ by monotonicity.

Thus each piece costs at most $3/m$. Write $r$ for the number of pieces, $z=\sqrt2$ and $E$ for the absolute error in wet **time**.[^exact_ray]

$$
\begin{gathered}
\forall m,E,T,r,z\in\mathbb R,\quad \\
(r\le 3+zT \land mE\le 3r+4T)\\
\Rightarrow mE\le 9+(4+3z)T
\end{gathered}
$$

Divide by $mT$ for the bound $(4+3\sqrt2+9/T)/m$ on the error in fraction. If I erase the joints as on p.56, even the finest such drawing again admits a dry ray.

[^exact_ray]: If each of $r$ pieces costs at most $3/m$ and the cell allowance is $4T/m$, the stated bound on $r$ gives the time budget. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_ray) · [Which Ten? p.130](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-of-the-winning-place-do-i-need) · [How Deep? p.74](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#how-much-room-is-there-for-a-tie) · [String p.44](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#may-i-lift-the-string-off-a-joint)

<!-- page -->

## What to keep with the sheets

**For the hand calculation.** The [first replay](https://github.com/Protonk/Dovetail/blob/main/paper/other-end-first.txt) includes the twelve rational visits reduced at four primes and the four finite signals. In the [program](https://github.com/Protonk/Dovetail/blob/main/experiments/other_end.py), `pair` takes a list of positions and weights, a pass and a position. The two answers are fractions. Try the shifted signal on page five. First ask for the two changes beginning at zero. Then give both observers the earlier position too.

~~~sh
python3 -B experiments/other_end.py --signal shift --at 0 --order 1
python3 -B experiments/other_end.py --signal shift --at -1 --order 2
~~~

The columns are pass, starting position, number of differences, left, right and gap. Cover the last three columns and decide where equality has to hold before running either command.

**For 389a1.** [Replay the bounds](https://github.com/Protonk/Dovetail/blob/main/notes/389.md) with `python3 -B experiments/dated389.py`. The program reports $g^{(j)}(0)/(2j!)$. It uses 48 coefficients, directed rounding in units of $10^{-16}$ and an upper bound $q$ on $e^{-2\pi/\sqrt{389}}$. The [split integral](https://github.com/Protonk/Dovetail/blob/main/notes/arithmetic.md#what-the-searches-check) charges $2q^{49}/(1-q)$ for the omitted series. For the quadratic coefficient integrate in $y=e^u$ from 1 to 32 with mesh $1/64$ and charge another $8q^{32}/(1-q^{32})$ for the remaining integral. The proof is in [the calculation of the three small curves](https://github.com/Protonk/Dovetail/blob/main/notes/small.md#can-either-side-finish). Keep the two endpoints even after using the period.

**For the last two curves.** The [twist calculation](https://github.com/Protonk/Dovetail/blob/main/reports/one/bounds.md) at 118081 uses conductor $234446\cdot118081^2$, mesh $1/8$ through log height 21, with separate bounds for the missing primes, series, grid and rounding. For Stein's curve the [quartic bound](https://github.com/Protonk/Dovetail/blob/main/notes/four.md) uses 1,600 coefficients and 492 geometric cells. The [second coefficient](https://github.com/Protonk/Dovetail/blob/main/notes/strip.md) uses 1,024 binary fractional places, mesh $1/80$ through log height 12 and bounds both tails and discretization. Its published interval is for $C_2/2$. These are imported enclosures. The [reading copy](https://github.com/Protonk/Dovetail/blob/main/teaching/reading.md) of the proposed rank proof is the 19 December 2026 manuscript at `da599f2cecbc`. We have not independently verified it.

**One last meeting.** I have rubbed out the zero on page four. We can still put our sheets on top of one another and mark the same two distinct places $a,b$ on both. Have we lost the test for agreement on page three? Each of us reports the change between the marks. Subtract the two reports.
$$
 D_4(b)-D_4(a)=(b-a)C_2 .
$$
We have the test. We no longer need reflection, the name of either place or even the distance between them to ask for equality.

Can we answer it from the independent bounds in §13? For a check take the finite signal $(9-\delta/12)(p*p)+\delta p$. It has $K=9$ and $C_2=\delta$. Both $\delta=0$ and $\delta=10^{-270}$ fit those bounds. These signals test the inequalities alone. To answer on Stein's curve we used the three points and the external implication.

Now slide one sheet. Take $p*p$ in §9. On page four you measure from $-2$ to 0. I measure from 0 to 2. Your change is $2/3$. Mine is $-2/3$. Yet we agreed everywhere on page three.

We could forget where zero was. We had to keep the two marks in register.
