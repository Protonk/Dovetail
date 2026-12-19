# Can we get even the first witness?

18 December 2026 · [The two readers](../reports/sol-unsigned-01/README.md) · [The total](balance.md) · [The estimate](height.md) · [Exact controls](../experiments/test_witnesses.py)

Suppose a witness proves $A\ge16K$ on Stein. We could still have a shortfall on $B$. Could the first proof arrive before we know whether the second one exists?

## One at a time

Use the normalizations of [the two lists](balance.md#build-the-two-lists), $M=16K$, $x=L''(E,1)/4$ and $h=800x/\Omega^+$. The two files have positive functional equation sign and the stated lower vanishings. We know $|h|<M$.

File | Anchor | $A-M$ | $B-M$ | First witness $A\ge M$
---|---|---|---|---
Stein | $-M$ | $-h$ | $h$ | $x\le0$
53771 | $M$ | $h$ | $-h$ | $x\ge0$

A later witness $B\ge M$ on the same file forces $x=0$ since $A+B=2M$. On Stein that would leave order four. A proved shortfall gives order two. The question for the first witness is weaker than vanishing in this algebra. Its cost depends on where the evidence comes from.

[Sol II's example](../reports/sol-unsigned-01/return/02-check.md) gives the reader a signed $X$ and only the rule $|X-x|\le E$, with $E>0$. At $X=-E$ the permitted interval is $[-2E,0]$. This signs the first bound on Stein. A separate $X'=E'$ would give $[0,2E']$. Together they isolate zero even if neither alone does. With only $|X|=E$ the possibilities reflect across zero, so the first bound alone cannot be signed.

## Make the first witness fail

The original 53771 control catches a false proof of equality. It would accept a rule that blindly certified $A\ge M$ on every file. Can we keep the question on Stein exactly the same and make that rule fail on 53771?

Keep the full lists and the three primes with their original multiplicities. In the construction of $C$ replace $12/25$ by four paths with numerators $1,1,2,7$ at 25. Count the first one twice. The [isolated integers](quadratic-run.txt) give

File | $z_{25}(1)$ | $z_{25}(2)$ | $z_{25}(7)$ | $2z_{25}(1)+z_{25}(2)+z_{25}(7)$
---|---:|---:|---:|---:
Stein | $-10$ | $16$ | $12$ | $8$
53771 | $2$ | $4$ | $0$ | $8$

The [lift calculation](unsigned.md#three-primes-that-work-together) applies separately to each unit path, since the primes are all $\pm1$ modulo 25. Take the magnitude **after** summing. The new anchor is $-2K\cdot8=-M$ on both files. On Stein this leaves both measurements exactly as they were, for every admitted $x$. On 53771 it exchanges them. Since $x>0$ there, we now have
$$
A_{\rm new}=M-h < M < M+h=B_{\rm new}.
$$
Even the total stays fixed. Thus the very first claim has a negative control with the same anchor, the same measuring instructions and a strict shortfall. This construction alone gives no sign on Stein.

The [question fixed before the search](anchor-input.md) asks for a common multiset of unit paths at 25 with positive integer multiplicities. In this class four is minimal. Up to reflection the [first run](anchor-run.txt) exhausted $10+55+220$ multisets of lengths one to three. Length four succeeded at the fifteenth. The inputs are the [previously isolated symbols](unsigned.md#replay-and-scope), with displayed enclosures in millionths and each tail at most $10^{-9}$. Everything after isolation is exact. Replay with `python3 -B experiments/anchor.py`. The tests independently try every shorter ordered list including reflected paths.

## Where the endpoint went

Now use the [actual common-height proof](height.md#what-can-the-reader-certify). For $m=5^j$, $j\ge2$, write $J=(m/5+1)/2$, $c=2\pi/\sqrt N$. The first omitted term alone gives strict slack. Its multiplier is $\cos(2\pi/5)$, so its distance to one is strictly less than two. Even if its Fourier coefficient vanishes, its budget $4e^{-cJ}/(c^2J^2)$ is positive. Alternatively $\log Y<Y-1$ for $Y>1$ gives strictness for every nonzero omitted term. All the remaining budgets sum absolutely. Thus

$$
|X_m-x| < E_m=\frac{4e^{-cJ}}{c^2J^2(1-e^{-c})}.
$$

This works also with any certified upper bound for $E_m$. Exact $X_m=-E_m$ would give $-2E_m<x<0$. Even a certified upper endpoint $X_m\le -E_m$ suffices for $x<0$. A box extending to both sides of that threshold does not suffice. With just $|X_m|\ge E_m$ one still proves nonvanishing. A search by numerical refinement alone need never recognize exact contact with the threshold.

At 3125 the [Stein interval](height-refine.txt) expanded by $0.324$ contains the entire old interval $|x|<3.4\cdot10^{-9}$ used to obtain the report. The [direct 53771 interval](height-run.txt) less $0.000432$ still has lower endpoint $2.875514897924$. All numerical tails are included in those records. We made no new measurements.

### What a finite reader misses

Give a reader exact signed contrasts at finitely many levels and just the strict error rule above, with $x$ free in the old symmetric interval. On a run with $x=0$, the number
$$
d=\min\left(\{3.4\cdot10^{-9}\}\cup\{E_m-|X_m|:\ m\text{ read}\}\right)
$$
is positive. Both $d/2$ and $-d/2$ satisfy every one of those same reports, by the triangle inequality. Weak signs in either direction therefore lack a certificate. Removing orientation or rounding the reports outwards cannot help. This also applies if the reader chooses the next level from earlier replies. A terminating run used only a finite list. In this abstract model fill unread levels with the new target itself, then apply [finite replay](../Dovetail/Reader.lean) to the chosen list.

The continuation argument concerns a reader using only the error rule. It gives no second elliptic curve with the same reports. A reader with extra arithmetic constraints could have fewer continuations. Even the identity of the input curve can matter. At infinitely many unbounded levels $E_m\to0$ and the old [limit argument](height.md#what-can-the-reader-certify) still works.

## What if we sample the density itself?

[Sol I](../reports/sol-unsigned-01/return/01-check.md) asked for an additional observation of the form at a specified physical height. For each reduced path with $(m,N)=1$, put
$$
u=\log(m\sqrt N y),\qquad D_{m,a}(u)=\frac{4\pi}{\Omega^+}y\operatorname{Re}f(a/m+iy).
$$
Then $I_{m,a}(t)=\int_{\mathbb R}e^{tu} D_{m,a}(u)\,du$. At the base take $m=1,a=0$. The density observation is different from an integral over the upper path or the full path.

For the [formal lift system](balance.md#how-much-room-do-the-lift-identities-leave), use its even factors $b_m(t)$, with $b_1=1$. Add the same $b_m(t)H(t)$ to every transform at denominator $m$. Choose $H$ even with $H(0)=H^{(4)}(0)=0$ and $H''(0)=\delta$. The lift identities and centered reflections still hold. All unweighted symbols, first moments and the base fourth moment stay fixed. The base second moment changes by $\delta$, corresponding to a change of $\Omega^+\delta/8$ in $x$. The three-prime cancellations and total stay fixed as long as the sign margin holds.

Sol I chose $H(t)=\delta t^2 e^{t^2}(1-t^2)/2$. It decays rapidly on the imaginary axis. Its density is $\delta(g''-g^{(4)})/2$ with $g(u)=e^{-u^2/4}/(2\sqrt\pi)$. The saved reply has a numerical slip here. Since $g''(0)/g(0)=-1/2$ and $g^{(4)}(0)/g(0)=3/4$, the density shift at zero is $-5\delta g(0)/8$. The proposed test only needs it to be nonzero.

There is a test for this change. Measure $Q_1=D_{1,0}(0)$ and the differences of $Q_m(a)=D_{m,a}(\log m)$, all at $y=1/\sqrt N$. With the [same zero-total weights](height.md#a-sum-with-zero-total-weight) and $r=e^{-c}$,
$$
\left|\sum_a w_a Q_m(a)-Q_1\right|
\le \frac{4\pi}{\Omega^+\sqrt N}\,4r^J
\left(\frac{J}{1-r}+\frac{r}{(1-r)^2}\right).
$$
Indeed the first $J-1$ modes agree and the rest cost at most $4\sum_{n\ge J}nr^n$ before scaling. The change cancels in every difference and moves $Q_1$ by a fixed nonzero amount if $\delta\ne0$. As $J$ grows the budget goes to zero. Refinable measurements eventually detect each fixed nonzero change. There is no uniform stopping level in this argument.

### A change tailored to the heights

Here is our extension. Fix **any finite list** of positive scaled heights $Y_i=\sqrt N y_i$. All numerators and all good denominators may be sampled there. Take
$$
W(u)=g(u)\prod_i
\sin^6(\pi e^u/Y_i)\sin^6(\pi e^{-u}/Y_i),
\qquad \mu_k=\int_{\mathbb R}u^k W(u)\,du .
$$
This is even, nonnegative and positive off a discrete set, so $\mu_0>0$. Each derivative is bounded by a polynomial times a fixed exponential in $|u|$ times the Gaussian, with constants depending on the derivative and the chosen heights. Define
$$
G(u)=\frac{\delta}{2\mu_0}
\left(W''(u)-\frac{\mu_2}{2\mu_0}W^{(4)}(u)\right),
\qquad H(t)=\int_{\mathbb R}e^{tu}G(u)\,du .
$$
The transform is entire. Integration by parts gives moments zero, $\delta$, zero at orders $0,2,4$. At order four the two terms before scaling are $12\mu_2$ and $24\mu_0\cdot\mu_2/(2\mu_0)$. Odd moments vanish. The empty list recovers Sol I's example.

For a prime power $q^k$, the recurrence for $b_{q^k}$ uses only the three exponentials $1,q^t,q^{-t}$. By multiplication each term in $b_m$ has the form of a constant times $e^{\lambda t}$ with $\lambda=\sum_{q\mid m}\epsilon_q\log q$ and $\epsilon_q\in\{-1,0,1\}$. Hence $m e^{-\lambda}$ is a positive **integer**. The density contribution is a translate $G(u-\lambda)$. At $u=\log(mY_i)$ the corresponding sine vanishes to order at least six in $W(u-\lambda)$, so even its fourth derivative vanishes there. Every requested density sample is unchanged. In particular the preceding test at one height misses this version when $Y_1=1$.

At any denominator the added density is common to every numerator, so all upper-path differences at a common cut are unchanged, even as the cut varies. To retain any **finite** list of the strict comparisons with $x$, choose $|\Omega^+\delta/8|$ smaller than the minimum slack there and inside the old enclosure. At a hypothetical zero, either sign works. For any fixed nonzero displacement some higher comparison must fail, since the contrasts themselves still converge to the original $x$.

The distinction matters. A genuine Fourier series with real coefficients is determined by its real part on even one full horizontal line. Reduced fractions with denominators powers of five are dense, continuity fills the line and integrating against cosines recovers every coefficient. A nonzero change preserving all those samples cannot come from another such form. The construction identifies exactly where the formal lift rules and finitely many error comparisons fall short of that requirement. It leaves the arithmetic sign on Stein open.

Replay the finite controls with `python3 -B -m unittest discover -s experiments -p test_witnesses.py -v`. The analytic arguments here are on paper. The tests use exact fractions and formal derivatives, with no quadrature of $W$ or rounded value of $\mu_2/\mu_0$.
