# When does the quadratic coefficient speak?

18 December 2026 · [Same row](row.md) · [Two determinants](component.md) · [Ledger](../CLAIMS.md)

Let $F(T)=\sum c_k T^k$ be the ordinary 5-adic series on the trivial Teichmüller branch, with generator 6. The [two equations](row.md) give the same five masses at denominator 25. Here is the successive evidence for $E'$ of conductor 53771.

Denominator | Modulus | $c_0,c_1,c_2,c_3,c_4$ reduced | Record
---:|---:|---|---
25 | 5 | $0,0,0,0,1$ | [First row](row-run.txt)
125 | 25 | $0,0,0,0,1$ | [Both equations](quadratic-run.txt)
625 | 125 | $0,0,0,0,26$ | [Direct sums](deeper-run.txt)
3125 | 625 | $0,0,0,0,526$ | [Segments](segments-run.txt)
15625 | 3125 | $0,0,625,1250,2401$ | [Eight missing paths](segments-run.txt)

The last three rows were follow-ups after the first comparison. On Stein the first two rows end in 1 and 11 respectively. The fourth coefficient already separates the two at the second digit. Its first four **lower** coefficients vanish exactly by [the four points and Kato](charles.md#why-a-nonzero-coefficient-caps-rank). On $E'$ the [two points and surjectivity](row.md#checks-on-the-equation) give $2\le a\le b_5$ by the same theorems [IWASAWA@20] [IWASAWA@22]. This supplies $c_0=c_1=0$. The fifth digit gives $v_5(c_2)=4$ and hence $a=b_5=2$. Independently, the complex order is two.

## What the precision means

Use [Stein–Wuthrich §3](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=6) [IWASAWA@6] [IWASAWA@7] with the period including both components. For $m=5^n$, $h=m/5$, $0\le j<h$ and $\alpha$ the common unit root, set
$$
w_j=\sum_{a=1}^4
 \frac{\alpha z_m(x)-z_h(x)}{4\alpha^{n+1}},
 \qquad x=a^h6^j\bmod m,\qquad
c_k\equiv\sum_{j=0}^{h-1}\binom jk w_j\pmod h\quad(0\le k\le4).
$$
Reduce the lower numerator mod $h$. All finer masses are integral and sum to the mass of their parent. Since $k!$ is a unit, every omitted lift has the same binomial weight mod $h$ as that parent. This is the entire error budget for the passage to $F$ at these five indices. The computation checks the folding of the weights from each successive level. With the two lower vanishings, replacing the exponent $j$ by $uj+b$ for a 5-adic unit $u$ scales $c_2$ by $u^2$. The difference of the two quadratic polynomials has degree at most one after this scaling. Without the lower vanishings even a translation can change the zero verdict.

At denominator 125 the [direct sums](../experiments/quadratic.py) use 200000 coefficients on Stein and 100000 on $E'$. In the first invocation a size check inherited from the 380000-term run at 7 stopped the calculation before any cusp intervals. I made the size explicit and kept the previous default at 7. The two charged tails per cusp are each at most $18534\cdot10^{-9}$ on Stein and $3558\cdot10^{-9}$ on $E'$ before scaling. At 625 on $E'$ take 380000 terms and at most $3230461\cdot10^{-9}$ per half. Each interval contains one integer.

## Using short paths to go further

Here $N=53771$. Write $z(a/b)=z_b(a)$ with $z(0)=0$. For $ad-bc=1$ and $b,d$ units mod $N$ put
$$
E(t)=z(a/b)-z(c/d),\qquad t=b/d\bmod N.
$$
This is $-2/\Omega^+$ times the real part of [Wuthrich (12), pp.13–14, PDF same](https://arxiv.org/pdf/1608.06423#page=13) [NUMSYM@13] [NUMSYM@14]. Equal ratios give the same projective bottom row, so the matrices differ by left multiplication in $\Gamma_0(N)$. Invariance of the differential gives the same integral between the endpoints. Real parts allow changing the sign of both numerators, so determinant $-1$ works too. Negating one fraction leaves its real symbol unchanged. Thus
$$
E(-t)=E(t),\qquad E(1/t)=-E(t).
$$
The 50592 unit ratios give 12649 orbits under sign and inversion. Four ratios square to 1 and none to $-1$ by reduction at 17 and 3163. Keep the signs in each orbit.

For $t+1$ a unit, cutting at the mediant gives the first equation below. Applying $T_2$ gives the second.
$$
\begin{aligned}
E(t)&=E(t+1)+E(t/(t+1)),\\
a_2 E(t)&=E(2t)+E(t/2)+E(2t/(t+1))+E((t+1)/2).
\end{aligned}
$$
Indeed the [Euler recurrence](arithmetic.md) gives $a_\ell z(r)=z(\ell r)+\sum_{j=0}^{\ell-1}z((r+j)/\ell)$ for a good prime, first on the Fourier primitive above the axis and then at the cusps. For $\ell=2$ the three matrices have as kernels mod 2 the three distinct lines. Our two primitive endpoint columns give two distinct lines. Two images therefore simplify one endpoint each by 2. In the third image both columns are primitive and equal mod 2. Split that determinant-two pair at their half-sum, obtaining two determinant-one pairs. Reading the four denominator ratios gives the formula.

1. Seed every reduced denominator $2\le m\le115$ prime to $N$ using $520m$ coefficients, [the same signed intervals](charles.md#computing-the-integers) and $q=\exp(-2\pi/(m\sqrt N))$. Each half has tail at most $2q^{520m+1}/(1-q)$ with upper bounds for the power and $q$. The [record](segments-run.txt) stores each integer up to reflection and the maximum enclosure distance per denominator, at most 0.019904 after scaling. For each coprime pair $b,d$ use $a=d^{-1}\bmod b$ and $c=-b^{-1}\bmod d$ up to integer translations.
2. Insert known values and solve a relation only when one entry remains with coefficient $\pm1$. Check all fully assigned relations and reject any conflict. Numbers of assigned ratios after seeding and successive passes are $14622,23150,26974,49458,50592,50592$. Reversing the sign of $a_2$ already fails with seeds through 16.
3. To recover $z(a/m)$ choose $0<d<m$ with $ad=\pm1\bmod m$ and $d$ prime to $N$. Put $b=(ad\mp1)/m$. Add $E(m/d)$ and continue from $b/d$. The denominator decreases strictly. Both choices can fail our coprimality test even on a squarefree conductor. Wuthrich's broader condition of a unitary cusp allows more choices. The [code](../experiments/segments.py) checks all 624 unit symbols at $5,25,125,625$ against direct Fourier intervals.
4. At $m=15625$ eight paths fail during recursion. In each fibre there is at most one such value. Recover it from
$$
\sum_{j=0}^4 z((a+jm/5)/m)=a_5 z(a/(m/5))-z(a/(m/25)).
$$
Check each of the eight separately by $T_3$ at $3a/m$,
$$
z(a/m)=a_3 z(3a/m)-z(9a/m)-\sum_{j=1}^2 z((3a+jm)/(3m)).
$$
All four paths on this right side split directly. The two checks share the same table of edges. Every fibre sum, reflection and total is checked at the last level. No symbols remain unresolved. This calculation supplies no bound on where another curve's first nonzero digit will occur.

Replay with `python3 -B experiments/quadratic.py`, then with `--deeper`, and `python3 -B experiments/segments.py`. The [tests](../experiments/test_component.py) compare the outputs byte for byte.
