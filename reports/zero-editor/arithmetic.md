# Read eight factors without the centre

[Experiment](README.md) · [Inputs fixed before the first screen](inputs.md) · [Positive intervals](positive.txt) · [Integer prices](../../clients/Client/ZeroEditor.lean)

## Conditions and units

For any rational elliptic curve with conductor $N=234446$ use $Q=\sqrt N/(2\pi)$,
$g(z)=Q^z\Gamma(1+z)L(E,1+z)$ and $\theta(t)=t\log Q+\Im\log\Gamma(1+it)$ continued from zero. The producer uses Stein's equation with sign $+1$. The reader uses the exact conductor, the declared positive intervals and any expressly retained traces. It needs neither a sign nor a central multiplicity. Its conclusion applies to every such curve satisfying GRH for its own $L$-function and the observations. There is no distributional or independence assumption. Weak BSD is unnecessary.

Use [Bober, Lemma 2.1, printed pp.137–138, PDF pp.4–5](https://msp.org/obs/2013/1-1/obs-v1-n1-p07-s.pdf#page=4) [BOBER@4–5]. Shift the unitary centre by $1/2$. If $F(t)=\int p_F(x)e^{ixt}dx$ is one of the even tests below, Bober's Fourier transform is $2\pi p_F(2\pi y)$. Let $\alpha_p,\beta_p$ be arithmetic roots with sum $a_p$ and product $p$ at a good prime, zero product at a bad prime. Then
$$
\sum_\gamma F(\gamma)=C(F)-2\sum_{q=p^k}
 \frac{\log p}{q}\,c_q\,p_F(\log q),\qquad
 C(F)=\frac1\pi\int_{\mathbb R} F(t)\theta'(t)\,dt,
 \qquad c_{p^k}=\alpha_p^k+\beta_p^k.
$$
The sum includes both signs and the centre, with multiplicities. Dividing the arithmetic roots by $\sqrt p$ and using the denominator from the explicit formula gives $1/q$. At good primes $c_{p^2}=a_p^2-2p$, whereas the Dirichlet coefficient is $a_p^2-p$. At 2 the conductor has valuation one, giving $a_2=\pm1$. Use the integral Hasse range at each other displayed prime.

## A weight which erases the centre

Take
$$
 W(t)=(t/9)^2\left(\frac{\sin(t/9)}{t/9}\right)^6,\quad W(0)=0,\quad
 G_j(t)=W(t)\cos(jt/20),\qquad F_{j,\pm}=W\pm G_j .
$$
The two tests are nonnegative for real $t$ and entire with $O((1+|t|)^{-4})$ decay on fixed horizontal strips. GRH permits their use at real ordinates. **Any number of zeros at the centre costs zero in both tests.**

Put $D=2/3$. The density of the sixth power of sinc is the sixfold convolution of the uniform probability density on $[-1/9,1/9]$. For $x\ge0$ this is
$$
 h(x)=\frac{(9/2)^6}{5!}\sum_{i=0}^2(-1)^i {6\choose i}
       \big(D-2i/9-x\big)_+^5 .
$$
This follows by translating the six intervals and using inclusion and exclusion on the simplex of their sum. Extend evenly. Multiplication by $t^2/81$ gives $p=p_W=-h''/81$, supported in $[-D,D]$. In particular $p(0)=9/8$ and $\int p=0$. The signed density is compatible with a nonnegative test. Differentiating the cubics and bounding the three terms separately gives $|p'|<130$ everywhere.

Since $D<\log 2$, the term $C(W)$ contains the entire sum for $W$. For $w=j/20$ the density of $G_j$ is $(p(x-w)+p(x+w))/2$. At $x=\log q$ the second term vanishes. As $49/20+D<\log 23$, all relevant prime powers belong to
$$
 2,3,4,5,7,8,9,11,13,16,17,19.
$$
In particular 19 enters when moving from $j=45$ to $46$. For each trace vector form
$$
 A_j=\sum_{q=p^k}\frac{\log p}{q}\,c_q\,p(\log q-w).
$$
Let $P_j,M_j$ be sums of lower contributions of the observed pairs to $F_{j,+},F_{j,-}$. Even a sign-change bracket witnessing several roots is spent only once. The entire omitted contribution on either side is nonnegative. For each $j$ the necessary condition is
$$
 M_j-C(W)+C(G_j)\ \le A_j\le\
 C(W)+C(G_j)-P_j. \tag{1}
$$

## Arithmetic of the reader

[Weights](../../experiments/zero_weights.py) · [Enumeration](../../experiments/zero_reader.py). All endpoints entering (1) use integer units of $10^{-12}$, rounding lower bounds down and upper bounds up. Each multiplier is enclosed before multiplying by its signed integer $c_q$. Use upper $A_j$ against the lower constraint and lower $A_j$ against the upper constraint. Equality passes. This defines the precise finite reader, including its rounding.

* For $t$ in a bin of width $1/d$ with midpoint $m$ and right end $b$, use $W(t)=\sin^6(t/9)/(t/9)^4$. Decrease a lower bound for $|\sin(m/9)|$ by $1/(18d)$, clip at zero, raise to the sixth power and divide by $(b/9)^4$. Multiply by two for the reflected pair and round down. This works across all lobes. Enclose $\cos(wm)$ and allow $j/(40d)$ on either side. Multiply the lower bounds by the clipped lower bounds for $1\pm\cos(wt)$ and round down again. Sine and cosine use adjacent Taylor sums through degrees 101 and 103, or 100 and 102, with initial arguments at most 9. The alternating tails decrease there. Propagate the cosine intervals from $m/20$ by the Chebyshev recurrence with outward integer arithmetic at $10^{-60}$.
* For $\log q-w$, evaluate $p$ at the midpoint of the enclosure and allow 130 times its radius on either side. Use exact zero when the interval falls outside the support. The power recurrence starts at $2,a_p$ and multiplies the earlier trace by the local root product.
* For an even density $r$ supported on $[-b,b]$, insertion of the digamma integral gives
$$
 C(F)=2r(0)\left(\log\frac{Q}{1-e^{-b}}-\gamma_E\right)
 +2\int_0^b\frac{r(0)-r(x)}{e^x-1}\,dx .
$$
Indeed $\Re\psi(1+it)=-\gamma_E+\int_0^\infty (1-\cos(tx))/(e^x-1)\,dx$. The term above $b$ has been integrated exactly. The decay and the quadratic bound for $1-\cos$ justify interchange. Use $b=w+D$, splitting at all translated cubic knots including the origins of reflection. Check every join and the zero half-integral of the density.
* Approximate $x/(e^x-1)$ by its degree-56 Taylor polynomial $B$. Multiply by $(e^x-1)/x$ to bound the residual on $[0,16/5]$. Through degree 56 the product is one by construction. For degrees 57 to 100 sum the absolute coefficient bounds. For higher degrees the exponential series index in $(e^x-1)/x$ is at least 45, so twice its first term suffices before multiplying by the absolute polynomial. The checked bound is $2\cdot10^{-16}$. The divisor is at least one. Multiply this error by 130 and the interval length (bounded by 4) before doubling. Integrate $B(x)(r(0)-r(x))/x$ exactly on each piece using a separate logarithm for the constant-over-$x$ term. Its coefficient vanishes on the piece starting at zero.
* For the remaining exponential use 60 terms beyond degree zero and twice the next term. For logarithms scale to $[1,2]$, shorten the argument downwards to 21 decimal places and use $2\operatorname{atanh}((y-1)/(y+1))$ through degree 51 with tail below $10^{-25}$. The $10^{-19}$ allowance also covers argument rounding and up to 24 copies of the log-two error. Use adjacent Machin sums for $\pi$. For $m=100000$ the difference $H_m-\log m-\gamma_E$ lies between $1/(2(m+1))$ and $1/(2m)$. Integrate $(j+1-t)/(t(j+1))$ over $[j,j+1]$ and sum from $m$ on. Each harmonic term is rounded down to 19 places with a matching upper allowance.

Enumerate the Cartesian product of the eight local trace ranges. There are 78,108,030 initial assignments. A branch fixes a prefix of primes. For each row take the extrema of the remaining columns, retaining every power of a prime together. Reject a branch only if every completion fails one row. Accept the entire branch only if even its worst endpoints pass every row. Otherwise split on the next prime. The [checks](../../experiments/test_zero_editor.py) also compare with direct enumeration on three free coordinates.

## Why 101 cannot work

[Exact losses](cuts.txt) · [Host computation](../../experiments/zero_cuts.py) · [Sublist bound](../../Dovetail/Deletion.lean) · [Lean client](../../clients/Client/ZeroEditor.lean)

Fix the eight-coordinate board, all 49 modes and the [195 visible candidates for retention](positive.txt). Keep no Euler factors. The target's first six entries are $(-1,-3,-4,-5,-6,-6)$. Append the three alternative pairs
$$
 A=(-6,-7),\qquad B=(-7,-3),\qquad C=(-7,-4).
$$
Here $A,B,C$ name rivals for the last two slots. Their arithmetic realization is unknown. Each vector is excluded on the full file.

Deleting a receipt increases the permitted upper bound in (1) by its plus contribution and decreases the permitted lower bound by its minus contribution. Let $m$ be the total deleted minus contribution at mode 49, and $p_j$ the total deleted plus contribution at mode $j$. A currently accepting test stays accepting. For a test rejecting by $s>0$ integer units, rejection persists exactly when the corresponding loss is at most $s-1$. Evaluating every test gives these exact conditions to keep each rival excluded.

Rival | At least one of these inequalities must hold
---|---
$A$ | $m\le7521034308$
$B$ | $m\le700123020$, $p_{46}\le547218549$, $p_{47}\le6396324385$, $p_{48}\le5500123015$
$C$ | $p_{46}\le576296956$, $p_{47}\le7394021926$, $p_{48}\le10335123882$, $p_{49}\le255798048$

If $B$ is excluded through a plus row, combine that row with $A$. Otherwise combine its minus row with any excluding row for $C$. This gives seven pairs of limits $(u,v)$ for $(m,p_j)$. For each pair set $c_i=m_i+\lambda p_{j,i}$ on the individual receipts. Use $\lambda=1$ except for the first case with $j=48$, where $\lambda=7$. With $r$ the 94th smallest combined price, any deletion of at least 94 receipts costs at least
$$
 94r-\sum_{i=1}^{195}\max(0,r-c_i) .
$$
In all seven cases this exceeds $u+\lambda v$. The smallest excess is 76,651,323 integer units. Lean checks the general bound and the seven contradictions on the explicit columns. The analytic derivation of the columns and budgets and the enumeration are separate. The Python test regenerates every column entry and checks the budget literals against the client.

For attainment, sort by $m_i+p_{48,i}$, breaking ties by the original order. Discard the first 93 in that ordering. The reader on the [remaining 102](selected.txt) excludes **all** rivals, including ones outside the three used for the bound. This selection and the three rivals were found after exploring the full file. The exploratory search used a floating optimization to look for small selections. The certificate uses only integer comparisons. No optimality is claimed across choices of weights, interval widths, reader or universe of actual curves.

## Producing witnesses

[Source](../../experiments/zero_producer.py) · [All endpoint boxes](witnesses.txt) · [Earlier bounds](../../notes/strip.md). Use the fixed Stein curve, $c=1/Q$, $v=ce^u$, $H(u)=v\sum_{n\ge1}a_n e^{-nv}$. Fricke gives even reflection. Modularity and Mellin transformation give $g(it)=\int_{\mathbb R}H(u)e^{itu}du$, real for real $t$. Opposite signs across an open interval force at least one positive zero and its reflection. They imply neither simplicity nor completeness.

* Work in units of $2^{-1024}$ with the existing directed grid operations. For each nonnegative node $u=k/48$ through 10 use the series and point counts from [strip.py](../../experiments/strip.py) through at most 50700. The factor $e^{1/48}$ is enclosed on both sides because 48 does not divide $2^{1024}$. With $l$ the lower bound on $v$, sum $M=\lceil650/l\rceil$ terms. Before multiplication by $v$, the omitted bound is $2(M+1)80^2 10^{-280}$ from $|a_n|\le2n$. See the [rounding ledger](../../notes/strip.md#each-finite-sum).
* Add the zero node once and positive nodes with twice the cosine. Use adjacent Taylor sums through degrees 224 and 226 at $t/48$ and the Chebyshev recurrence with signed interval products. This argument can exceed $\pi/2$, so the initial lower endpoint uses floor even for negative values.
* For $|\Im u|\le1$ use $|H(u)|\le624e^{-|\Re u|}$ from $Q<78$ and $\cos1>1/2$. Periodize at step $1/48$ as in the [earlier proof](../../notes/strip.md#an-error-bound-for-the-infinite-grid). Shifting contours for the nonzero frequencies bounds the two alias tails by $2496 e^{80}/(e^{96\pi}-1)$, below $2496/(10^{95}-1)$. At $u=10$ one has $v>280$. Integrate the decreasing bound $8v e^{-v}$ from there for both omitted grid tails, costing below $16/10^{121}$.
* The log rounds both endpoint boxes outward in units of $10^{-80}$. All 195 intervals pass, as do the earlier 29 coarser sites used by the depth reader. These are two different resolutions of overlapping observations. Never add the two files as independent witnesses.

## Replay

From the Dovetail root with ordinary Python 3.9 or later, compare the outputs in order with [witnesses](witnesses.txt), [ledger](ledger.txt) and [cuts](cuts.txt).

~~~sh
python3 -B experiments/zero_producer.py
python3 -B experiments/zero_editor.py
python3 -B experiments/zero_cuts.py
python3 -B -m unittest discover -s experiments -p test_zero_editor.py -v
lake build Client.ZeroEditor
./scripts/check.sh
~~~

The exploratory PARI sites and initial floating screen guided the choices. The checks use neither service nor a private zero cache. No averaging over curves, zero indices or simulated worlds enters the inference.
