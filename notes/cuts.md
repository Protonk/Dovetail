# One change of sign on Stein

18 December 2026 · [The two readers](../reports/sol-unsigned-02/README.md) · [First witness](witnesses.md) · [Samples](first-cut-run.txt) · [All intervals](all-cuts-run.txt)

**On Stein the signed integral above a cut changes sign exactly once as the cut moves up from the center.** This holds for the base path and for the sum of the unit paths at 25. On 53771 both integrals are positive at every cut above the center. The two curves have the same unweighted symbol sum in the [four-path construction](witnesses.md#make-the-first-witness-fail). Their behavior along the paths differs.

## What the reader asked to measure

Take the [two fixed equations](row.md) with sign $+1$, $L(E,1)=0$, normalized real Fourier coefficients $a_n$ and $a_5=-4$. Use the scale of [the join](join.md#what-remains). Write $u=\log(\sqrt N y)$, $d=\log 5$ and
$$
H(u)=2\pi y f(iy),\qquad
G(u)=\frac{2\pi y}{25}\sum_{a\bmod 25}^*\operatorname{Re} f((a+iy)/25).
$$
The sum runs over the units. The physical heights are $y$ and $y/25$ respectively. The values in [the readers' packet](../reports/sol-unsigned-02/return/inputs.md) acquire a positive factor $\Omega^+/2$ in this normalization.

Summing the real Fourier terms selects multiples of five. The recurrence $a_{5n}=-4a_n-5a_{n/5}$, taking missing coefficients as zero, gives $a_{25n}=11a_n+20a_{n/5}$. Thus [Sol III's elimination](../reports/sol-unsigned-02/return/01-paths.md) recovers the identity from the join,
$$
G(u)=4H(u-d)+12H(u)+4H(u+d).
$$
Fricke reflection makes $H$ even and the central zero gives it total integral zero. Both facts pass to $G$. Cusp decay at both ends permits the following integrations. Define
$$
T(v)=\int_v^\infty H(u)\,du,\qquad
F(v)=\int_v^\infty G(u)\,du=4T(v-d)+12T(v)+4T(v+d).
$$
Both tails are odd and vanish at zero. For $v>0$ the parameter in the runs is $k=e^v>1$.

The [first witness](../onboarding/first-witness.md) would give $x=L''(E,1)/4\le0$ on Stein. The lower vanishings identify $4x$ with the second moment of $H$. By evenness and integration by parts,
$$
x=\int_0^\infty vT(v)\,dv,\qquad
\int_0^\infty vF(v)\,dv=20x .
$$
For the second identity translate $vT(v\pm d)$ on the whole line. The extra terms integrate to zero by oddness of $T$. Halve the result, as [Sol IV suggested](../reports/sol-unsigned-02/return/02-last.md). Equivalently $\int u^2G(u)\,du=80x=(\Omega^+/2)S_{25}$.

Both tails are strictly positive sufficiently far out, as shown below. Thus $x\le0$ **requires a negative cut** for each tail. A negative value of the density alone would be much less informative. It already follows on both curves from zero total mass and a positive far tail. [Sol IV's response](../reports/sol-unsigned-02/return/02-paths.md) explains the difference.

## The two crossings

Each row concerns all real $k>1$. An interval in the table contains exactly one zero, strictly between its endpoints. The sign is negative before that zero and positive after it.

Curve | $T(\log k)$, base | $F(\log k)$, units at 25
---|---|---
Stein, 234446 | $(387/16,775/32)$ | $(525/16,275/8)$
53771 | always positive | always positive

The exact zero at $k=1$ is excluded. The two crossing intervals on Stein are disjoint. The positive control already had $x>0$ by [direct integration](row.md). Positivity of its base tail gives another proof of the sign.

On Stein let $r$ be the positive zero of $T$ in the **log coordinate**. The precise comparison still needed is
$$
-\int_0^r vT(v)\,dv\ \ge\ \int_r^\infty vT(v)\,dv .
$$
Both sides are strictly positive. Their difference is $-x$, still within $3.4\cdot10^{-9}$ of zero by the [earlier estimate](contrast.md#what-can-be-signed). No new bound on that difference follows here.

### Keep the crossing, move the area

[Sol IV's control](../reports/sol-unsigned-02/return/02-last.md) fixes any $r>0$. For every $a>0$ let
$$
T_a(v)=v(v^2-r^2)e^{-av^2}.
$$
It is the tail of the even density $-T_a'$ of total mass zero and has exactly the prescribed sign pattern. Integration by parts gives
$$
\int_0^\infty vT_a(v)\,dv
=\left(\frac{3}{2a}-r^2\right)\int_0^\infty v^2 e^{-av^2}\,dv .
$$
Thus the very same crossing permits all three signs. These are smooth model tails. They need not arise from modular forms. The weighted area identity survives taking the three shifts, without any assertion about the zeros of the shifted model.

## Checking every cut

[First protocol](first-cut-input.md) · [Sample code](../experiments/first_cut.py) · [Second protocol](all-cuts-input.md) · [Interval code](../experiments/all_cuts.py) · [Tests](../experiments/test_cuts.py)

For $k\ge1$ put $c=2\pi/\sqrt N$. Integrating the absolutely convergent Fourier series gives
$$
T(\log k)=B(ck),\qquad B(t)=\sum_{n\ge1}\frac{a_n}{n}e^{-nt}.
$$
Below one use $T(\log k)=-T(\log(1/k))$. The derivative with respect to $v=\log k$ is even, so reflection keeps its sign. At $t=ck$ that derivative is $-tP(t)$ with $P(t)=\sum_{n\ge1}a_ne^{-nt}$. The same three positive weights apply to the tails and their derivatives at $k/5,k,5k$.

**Far end.** The rational bounds for $c$ on both files give $125c>3/2$. For $k\ge125$ put $q=e^{-ck}<1/4$, since the first four Taylor terms of $e^{3/2}$ already exceed four. Normalization $a_1=1$ and $|a_n|\le2n$ give $B(ck)\ge q-2q^2/(1-q)>0$. At $k\ge625$ all three inputs to the unit sum have this sign.

**First samples.** Use the [same coefficient generation and bounds on $c$](height.md#error-accounting), including the multiplicative primes, with 3200 terms. For each reflected or direct positive argument $t$, bracket $e^{-t/32}$ by the alternating polynomials of degrees 19 and 18 and raise to 32. The arguments of the polynomials lie in $(0,1)$. Round outwards on the $10^{-16}$ grid throughout the powers and signed sum. For an upper endpoint $q$ on $e^{-t}$ charge $2q^{3201}/(1-q)$, rounding the numerator power up. Include the three scaled remainders in $F$. Use the exact zero at $k=1$. The [sampled intervals](first-cut-run.txt) alone give no uniqueness.

**Between samples.** Subdivide each interval between successive marks
$$
1,2,4,5,10,20,24,25,50,100,125,250,500,625
$$
into 32 equal cells, stopping at 125 for the base. No cell straddles the reflection boundary at five. For each needed base evaluation form the entire range $[a,b]$ of $t$ with endpoints rounded outwards to $10^{-16}$. Set $m=(a+b)/2$, $h=(b-a)/2$, $L=\lceil32/a\rceil$. The program checks $L\le3200$, $0<a\le b<128$ and $2h<m$.

* For $n>L$ use $e^{-a(L+1)}<e^{-32}<2^{-45}$ and $1/(e^a-1)\le1/a$. The remainders for $B$ and $P$ are at most $R=2(1+1/a)2^{-45}$ and $R(L+1+1/a)$, respectively.
* For the retained terms expand $e^{-n(t-m)}$ to degree eight. Enclose $e^{-m}$ as in the first run with divisor and power 128. Round outwards on the same grid to bound each $a_ne^{-mn}/n$. For each $j$ sum these signed intervals multiplied by $n^j$, using integer operations. The constant interval is the center estimate. For $1\le j\le8$ charge the larger absolute endpoint times $h^j/j!$. For $P$ increase all powers of $n$ by one.
* Write $\rho=2h/m<1$. The absolute Taylor remainder in $e^{-nt}$ is at most $\rho^9 e^{-mn/2}$, by bounding each term of degree $j\ge9$ using $\rho^j\le\rho^9$ and summing the exponential in $mn/2$. Thus add $4\rho^9/m$ for $B$ and $8\rho^9/m^2$ for $P$. Here $\sum_{n\ge1}e^{-nz}\le1/z$ and $\sum_{n\ge1}ne^{-nz}=1/(2\sinh(z/2))^2\le1/z^2$ for $z>0$.
* Multiply the enclosure for $P$ by $-[a,b]$ using all endpoint products. Test the sign of the value on the entire closed cell. If inconclusive, test the sign of the derivative there. Every entry in the [record](all-cuts-run.txt) gives a lower bound for the absolute value of the quantity tested, rounded down in trillionths. All errors above are included.

The initial cells have a strict derivative sign starting from exact zero. On Stein a single increasing block connects certified negative and positive cells for each tail. On 53771 all cells after the initial increasing one have positive values. All 1,472 cells are covered. No sign or monotonicity check was left unresolved. This is an interval proof conditional on the stated modular inputs, outside Lean.

Run `python3 -B experiments/first_cut.py` and `python3 -B experiments/all_cuts.py`. The offline suite reproduces both records, checks endpoints and sign order, and includes controls for reflection, grouping and the area inference.
