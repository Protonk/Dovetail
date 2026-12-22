# Which curve is in the box?

22 December 2026 · [Frozen first rule](inputs.md) · [First account](first.md) · [Separately frozen refinement](refinement-input.md)

Give an editor the actual rational elliptic curve but give a reader only the conductor, sign, central order, and a count of positive critical-line zeros in the interval $(1,3)$. Hide the Euler factors. Ask which factor was at 2. The reader could receive $(307,+1,0,1)$ on either of two different inputs.

Equation | $a_2$ | $a_3$ | $a_{307}$ | Critical-line zeros in $(0,1)$ | In $(1,2)$ | In $(2,3)$
---|---:|---:|---:|---:|---:|---:
$y^2+y=x^3-8x-9$ | 0 | 0 | 1 | 0 | 1 | 0
$y^2+y=x^3+x-1$ | 2 | 0 | 1 | 0 | 0 | 1

The zeros counted are simple. The bracket for the first is $(191/128,3/2)$, for the second $(559/256,35/16)$. There are no zeros at the relevant endpoints. Thus the common coarse observation is an **occupied** bin with count one on both. Reveal how many lie in the left subcell $(1,2)$. This distinguishes the pair. Both $a_3$ and the bad factor at 307 could be retained in the first observation without resolving the question. The two actual local factors at 2 are respectively $(1+2\cdot2^{-2s})^{-1}$ and $(1-2\cdot2^{-s}+2\cdot2^{-2s})^{-1}$.

The earlier frozen rule used parity counts in successive unit cells, not a choice of occupied bin after the run. Its first transcript $(0)$ also collides; the next bit distinguishes it. The [preserved run](first-run.txt) contains all sixteen cells. The later occupancy and refinement calculations strengthen the result for this pair.

## What is identified

For the two-equation candidate universe, the first occupied-bin transcript permits both possible $a_2$ values and the second transcript selects exactly one. On the universe of all rational elliptic curves this is still a genuine counterexample to identification from the first transcript. The later observation is a separation of this pair. It supplies no assertion about exhaustive identification over the larger universe. Both are real curves, as opposed to an unconstrained vector of formal coefficients that satisfies some inequalities. All zeros here are actual zeros on the critical line. The proof uses modularity, the functional equation and the local-factor rules; it needs neither GRH nor a zero table or an assumption about its completeness. It says nothing about other complex zeros off the line.

### If the reader gets the exact complex zero tail

There is an opposite limit to this example. Suppose the complete zero multisets of two normalized elliptic completions agree except for finitely many zeros, with multiplicities. Neither conductor nor any Euler factors need be supplied. The entire completions $g_E(z)=Q_E^z\Gamma(1+z)L(E,1+z)$ have order at most one. Indeed their reflected Mellin expressions integrate against $H(u)$ of double-exponential decay at both ends, so their maximum modulus on the circle of radius $R$ is at most $\exp(O(R\log(R+2)))$. This bound follows by substituting $v=c e^u$ on the positive half and bounding the integrand by a constant times $v^R e^{-v}$ for sufficiently large $v$; the bounded initial segment contributes at most $\exp(O(R))$.

By the Hadamard factorization theorem the quotient is $e^{A+Bz}R_0(z)$ for a nonzero rational function $R_0$. The shared infinite factors cancel and the finitely many remaining genus-one factors contribute a rational function and a linear exponential. The two functional equations imply $e^{2Bz}R_0(z)/R_0(-z)$ is the ratio of their signs, a constant. A rational function cannot equal an exponential with nonzero linear exponent, so $B=0$. Along the positive real axis the ratio of $L$-series is $1+O(2^{-z})$ as $z\to\infty$ by $|a_n|\le 2n$ and $a_1=1$. The gamma factors cancel. Thus

$$e^A R_0(z)=(Q_E/Q_F)^z(1+O(2^{-z})).$$

Rational growth forces $Q_E=Q_F$. Since a nonzero rational function has a Laurent expansion at infinity with a first nonzero term, $e^A R_0-1$ cannot decay exponentially unless it is identically zero. Therefore the entire completions coincide, so the $L$-series and Euler factors coincide. By uniqueness of Dirichlet series this recovers the same coefficients, and Faltings–Tate gives the same rational isogeny class. This is an external mathematical argument, not a formalized theorem or a finite stopping procedure. If only critical-line ordinates are supplied, this application requires GRH for both curves or another premise supplying their full nontrivial zero multisets.

### Even the full Euler product can conceal a model

Take $C:y^2=x^3+x^2+x$ and $D:y^2=x^3-2x^2-3x$. For $C$ define $X=x+1+1/x$ and $Y=y(1-1/x^2)$. Then $Y^2=X[(X-1)^2-4]$, the equation of $D$, by substitution. The nonconstant rational map extends between the smooth projective curves and sends infinity to infinity, so is an isogeny. Their discriminants are $-48,2304$, and $j$-invariants are $2048/3,35152/9$ respectively. They are not isomorphic even over an algebraic closure. Their entire $L$-functions agree by rational isogeny [ISOGENY@22]. The natural target for any zero-data or Euler-product identification is the rational isogeny class, unless other evidence or an isolated class singles out the curve.

## Arithmetic and numeric error ledger

The [selection](select_pair.py) enumerates the stated short family using $\Delta=-64a^3-27(1+4b)^2$, $c_4=-48a$ and the coprimality test. Both selected discriminants are $-307$. Primality and the counts at 307 are checked by finite loops. Since $c_4$ is a unit there, reduction is multiplicative and minimal, the conductor exponent is one, and the singular plane cubic has $307+1-1=307$ points including infinity. The trace is $+1$, so split reduction gives local sign $-1$; with the real sign $-1$ the root number is $+1$. The counts at 2 distinguish the curves. See [arithmetic](../../../notes/arithmetic.md) (LocalData and Modularity), [sources](../../../sources/README.md) [ISOGENY@19–23], and [Euler comparison](../../../notes/euler.md).

Let $Q=\sqrt{307}/(2\pi)<3$, $v=e^u/Q$ and $H(u)=v\sum_{n\ge1}a_n e^{-nv}$. For positive sign the Fricke reflection makes $H$ even, continuing throughout $|\Im u|<\pi/2$. The real function whose zeros are observed is $g(it)=\int_{\mathbb R} H(u)e^{itu}\,du$, with the normalization and positive exponent as in [the strip calculation](../../../notes/strip.md). Its central value is strictly positive for both curves in the sign run. Use the exact Euler recurrence with multiplicative factor at 307, counts through 1950 and $|a_n|\le 2n$. The bound $Q<3$ implies all Taylor-Horner samples with $m=\lceil650/v_{\rm lo}\rceil$ fit within 1950 terms. Use Dovetail's existing `strip.sample`, `strip.exp_box` and `strip.multiply` for the directed 1024-bit fixed-point computation. The omitted Fourier tail before multiplication by $v$ is $2(m+1)80^2\,10^{-280}$; all directed arithmetic and the omitted terms are charged by those routines. Their conservative original constants apply since $v>1/3>1/78$ and the sample exponent is below 4096.

For $|\Im u|\le1$, $\cos(\Im u)>1/2$ gives $|H(u)|\le 8Qe^{-|\Re u|}<24e^{-|\Re u|}$ by reflection. With mesh $1/32$ the periodized Fourier argument in the strip note bounds the two alias tails for $0\le t\le16$ by $96e^{16}/(e^{64\pi}-1)<96/(10^{79}-1)$. At $u=7$ one has $v>300$, and the absolute real integrand is bounded by $8ve^{-v}$, decreasing there. Integrating beyond 7 bounds the omitted right-endpoint sums on both sides by $16e^{-300}<16\,10^{-130}$. The cosine of the mesh advance has adjacent Taylor bounds of degrees 180 and 182 for $t/32\le1/2$; the recurrence uses signed interval multiplication. The two grid tails are added to each final enclosure. Displayed endpoints round outward to $10^{-22}$ (a common scale for this small-conductor example).

The sign of a product of two nonzero real values determines parity of the sum of multiplicities inside the interval: each odd multiplicity flips sign and each even multiplicity preserves it. There are finitely many zeros on the compact interval since the analytic function is nonzero. Hence the integer-site signs certify every parity bit in the first run. An even bit does not imply an empty bin.

To certify exact occupancy, differentiate the absolutely convergent integral twice. The strip majorant gives $|d^2g(it)/dt^2|\le24\int_\mathbb R u^2e^{-|u|}\,du=96$. Linear interpolation on a cell of length $h$ incurs at most $96h^2/8$ absolute error. The derivative differs from the secant slope by at most $96h/2$, by integrating its Lipschitz bound. If the interpolation error cannot exclude zero but the derivative bound proves strict monotonicity, the endpoint signs settle exact occupancy and simplicity. These rules certify the first two cells on a mesh of $1/128$ and $(2,3)$ by bisection with at most ten splits on any branch. There are no unresolved subcells. The experiment also reports the unresolved list and fails if it is nonempty.

## Ledger and replay

From the repository root, with standard-library Python and the existing Dovetail experiment files:

```sh
python3 -B reports/zero-editor/which/select_pair.py
python3 -B reports/zero-editor/which/signs.py
python3 -B reports/zero-editor/which/occupancy.py
python3 -B reports/zero-editor/which/refinement.py
python3 -B reports/zero-editor/which/controls.py
```

Result | Quantifiers and premises | Status and replay
---|---|---
Two distinct isogeny classes collide | Both displayed equations; local arithmetic, modularity, prescribed real-line parity; exact $N=307$, sign $+1$, order 0 | Checked with external arithmetic in [sign run](first-run.txt). First prefix is one zero parity bit.
Occupied coarse cell also collides | Same two curves; exact critical-line zero count 1 in $(1,3)$, count 0 in $(0,1)$; optional factors at 3 and 307 | Exact enclosure/derivative certificates [first two bins](occupancy-run.txt) and [refinement](refinement-run.txt). No unresolved mesh cells. Next count on $(1,2)$ separates these two.
Complete complex zero tail determines Euler product | Any two rational elliptic curves whose completed complex zero multisets differ finitely, all multiplicities; ordinary complex analysis and elliptic modularity, Faltings–Tate | Mathematical deduction above, no finite decision procedure. For positive critical-line zeros alone a completeness premise is essential.
L-functions identify at most rational isogeny class | All rational elliptic curves, same complete $L$-function; exact exhibited isogeny with two distinct $j$-invariants | [ISOGENY@22] and substitution above. [Control](controls.py) checks invariants.

The checks distinguish exact inference from two possible mistakes: equality of signs giving absence and sign reversal giving simplicity. A parabola with two roots has like-signed endpoints; a cubic with three roots has opposite-signed endpoints. Neither needs to come from an elliptic completion since the actual curve witnesses are supplied separately. The proof of monotonicity is the extra observation needed for the exact counts. First account and follow-up remain separately dated.
