# What gets through the door?

18 December 2026 · [Fable's visit](../reports/fable-01/README.md) · [The pencil exercise](../reports/fable-01/board.md) · [Ledger](../CLAIMS.md)

Charles reads the ordinary $p$-adic series of the **same equation** Alice and Bob study. Like Bob he keeps the least index of a coefficient proved nonzero. Write $b_p$ for its order in $T$ at zero and reserve $b$ for the complex order at 1. The file here is Stein (1.4.1),

$$y^2+xy=x^3-x^2-79x+289.$$

Keep the [original calculation](four.md#try-to-spend-it-again). It supplies the four independent points, $\Delta=468892$, conductor $N=234446$, global sign $+1$, and $b\in\{2,4\}$. The old complex interval stays intact. All dates below are releases of evidence. No claim of first discovery is intended.

Evidence admitted | At 5 | At 7
---|---|---
Four points and the rank inequality | $4\le a\le b_5$ | $4\le a\le b_7$
[First run](../reports/fable-01/first-run.txt), cusps through denominator $p^2$ | $T^4$ modulo $(5,T^5)$, hence $a=b_5=4$ | $4T^6$ modulo $(7,T^7)$, hence $4\le b_7\le6$
[Second run](../reports/fable-01/second-run.txt), through denominator 343 | No change | $21T^4+7T^5+39T^6$ modulo $(49,T^7)$, hence $a=b_7=4$

Reading the columns independently, Charles at 7 can sign the same cap one release later. In the joint file the first column already protects Alice's four. Her last change can be dated by locating her first four in a retained history. These runs do not reconstruct that historical date. No date for the final **complex pair** follows.

## Why a nonzero coefficient caps rank

Use the ordinary branch and trivial character on the Teichmüller part throughout. Here $p=5,7$ are good ordinary, with traces $-4,-5$. The nonintegral $j=c_4^3/\Delta$ excludes CM. The following small counts verify the Galois hypothesis.

$p$ | Irreducible Frobenius at $r$ | $a_r^2-4r$ mod $p$ | Second prime $s$ | $\#E(\mathbb F_s)$
---|---:|---:|---:|---:
5 | 3 | 2 | 71 | 85
7 | 5 | 3 | 197 | 210

In each row the discriminant is a nonsquare. At $s\equiv1\bmod p$ the group order is divisible by $p$ just once. Frobenius has both eigenvalues 1 modulo $p$ and cannot be the identity since that would make all $p^2$ torsion points rational there. This gives a transvection. By irreducibility a conjugate fixes a different line. The two sets of powers give the elementary upper and lower unipotents in the basis of those lines. Together with the cyclotomic determinant this gives the full mod-$p$ image. Compare [the earlier example](companions.md#borrowing-a-bound).

Apply Stein–Wuthrich, *Algorithms for the arithmetic of elliptic curves using Iwasawa theory*, author offprint. [Proposition 7.2 and Kato's Theorem 7.3, p.1778, PDF 22](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=22) [IWASAWA@22] lift surjectivity for $p\ge5$ and give $L_p=f_E d$ in the ring of power series in $T$ over $\mathbb Z_p$. Here $f_E$ is the characteristic series of the dual Selmer group. [Theorem 6.1, p.1776, PDF 20](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=20) [IWASAWA@20] gives
$$a\le \operatorname{ord}_T f_E\le b_p.$$
A nonzero coefficient at $k$ therefore gives $a\le k$ independently of the points. Once the four points and the fourth coefficient are both in hand, equality throughout gives finite $\mathrm{Sha}(E/\mathbb Q)[p^\infty]$ and nondegenerate $p$-adic height by the same theorem. We do not infer the size of either group. The full main conjecture and complex BSD are unused.

For comparison the authors do this for **446d1** at 5 in §3.3 and §7.1, pp.1766 and 1779 (PDF 10 and 23) [IWASAWA@10] [IWASAWA@23]. Their quadratic coefficient is divisible by 5 exactly once. One digit alone would miss it.

## Computing the integers

We use [Wuthrich, *Numerical modular symbols*, v2, pp.1, 3–4 and 9, PDF same](https://arxiv.org/pdf/1608.06423#page=4) [NUMSYM@1] [NUMSYM@3] [NUMSYM@4] [NUMSYM@9]. Write $\lambda(r)=2\pi i\int_{i\infty}^r f(z)\,dz$ for the integral of the associated normalized newform. Define
$$z_m(a)=2\operatorname{Re}\lambda(a/m)/\Omega^+.$$
The model is minimal and semistable with two real components. Torsion is trivial by good counts 7 and 10 at 3 and 5, using injectivity on rational torsion at odd good primes. The semistable bound following Proposition 1 gives denominator dividing $4\#E(\mathbb Q)_{\rm tors}/2=2$ for the ratio **before** multiplying by 2. Thus $z_m(a)$ is an integer. No assumption that the Manin constant is 1 is required.

Here $\Omega^+$ is the least positive real period. In the old coordinates $u=4x,v=4(2y+x)$, the differential is $du/v$ and $v^2=u^3-3u^2-1264u+18496$. Isolate its three roots $x_0<y_0<z_0$ by sign changes in $(-41,-40),(20,21),(22,23)$ and bisect 50 times. With this differential [Cremona–Thongjunthug (12), p.18, PDF 18](https://arxiv.org/pdf/1011.0914#page=18) [AGM@18] gives
$$\Omega^+=2\pi/\operatorname{AGM}(\sqrt{z_0-x_0},\sqrt{z_0-y_0}).$$
Six steps bracket it in $[1.486335,1.486336]$. The code retains the finer rational endpoints. The factor 2 in front of $\pi$ accounts for $du/v$ relative to $du/(2v)$.

For $m=p,p^2$ and later $7^3$, put $q=\exp(-2\pi/(m\sqrt N))$ and $u=(Na)^{-1}\bmod m$. The height $1/(m\sqrt N)$ in (8)–(9) splits the integral into two Fourier sums. Global sign $+1$ gives Fricke eigenvalue $-1$. Thus
$$\operatorname{Re}\lambda(a/m)=H(a)+H(u),\qquad
H(a)=\sum_{n\ge1}(a_n/n) q^n\cos(2\pi n a/m).$$
The sign is an input. Pairing $a$ with $u$ in the result checks transcription. Reversing the sign gives a difference. For $a=1,m=25$ the wrong expression for $z$ lies strictly between $-2.987303$ and $-2.987302$, with **no integer**. Stop there.

* Use [the same Euler recurrence](arithmetic.md) up to $M=50000$, then $380000$. Count the bad fibres separately, $a_2=-1$ and $a_{117223}=1$ when in range. The [C accelerator](../experiments/traces.c) counts quadratic residues by finite differences of the very same cubic. Its first three forward differences at 0 are $-1266,0,6$. Direct substitution in Python matched the first 50,000 coefficients.
* Enclose square roots and $q$ using integer squares, the original rational $\pi$ bounds and alternating degrees 9 and 8. Round outwards in units of $10^{-16}$ on powers and terms. Group by $n\bmod m$. Reduce cosine arguments to $[0,\pi]$, take Taylor through degree 25, and add the degree-26 remainder bound and the full argument error using $|\sin|\le1$.
* Charge each half $2q^{M+1}/(1-q)$ with the upper endpoints for $q^M$ and $q$, by $|a_n|\le2n$. The largest charged radii per half were 0.013407982 in the first run and 0.030171655 in the second. After combining both halves and scaling, every interval enclosed just one integer. The linked runs give every endpoint rounded outward in millionths up to reflection. The widest printed intervals have widths 0.072168 and 0.162396 respectively. Cutting at 999 terms fails the isolation test at level 25.

## From integers to coefficients

Use [Stein–Wuthrich §3, pp.1762–1763, PDF 6–7](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=6) [IWASAWA@6] [IWASAWA@7]. Their real period includes both components, so their plus symbol is $z_m(a)/4$. Let $\alpha$ be the unit root of $X^2-a_pX+p$. For level $n=2$ or $3$ set $h=p^{n-1}$. For $0\le j<h$ sum over $1\le a<p$ with $x\equiv a^h(1+p)^j\bmod p^n$. The power $a^h$ lifts the Teichmüller representative to this precision. With $1+p$ as generator use
$$w_j=\sum_{a=1}^{p-1}
 \frac{\alpha z_{p^n}(x)-z_{p^{n-1}}(x)}{4\alpha^{n+1}},\qquad
P_n(T)=\sum_{j=0}^{h-1}w_j(1+T)^j.$$

These are arithmetic sums on residue classes. The $p$-adic measure assigns signed algebraic values from the modular symbols. No probabilities are assigned to primes, histories or choices of residue.

Every finer residue class also has integral $p$-adic mass by the same lattice bound and the unit root. For $k<p$, $\binom{x}{k}$ is unchanged modulo $h$ when a $p$-adic exponent changes by a multiple of $h$, since $k!$ is a unit. Hence $[T^k]P_n$ agrees with the full series modulo $h$. This accounts for **all** finer levels. We make no such truncation claim for $k\ge p$.

At level two use $\alpha\equiv a_p\bmod p$. The weights are five ones at 5 and seven fours at 7. In characteristic $p$ the sum of the first $p$ powers of $1+T$ is $T^{p-1}$. At level three for 7, $\alpha\equiv16\bmod49$. Grouping the 49 weights by $j\bmod7$ recovers $(18,18,4,18,18,4,18)$ modulo 49, exactly the level-two masses recomputed to that precision. Keeping all 49 terms gives the second run above. The first four **exact** zeros come from the points and the rank inequality. The residue calculations alone would only prove congruences.

## What returns to Bob?

For each of these two primes, every nontrivial finite character of the cyclotomic $\mathbb Z_p$-extension gives a **nonzero complex central twist value**. Already the first run suffices. Let $\zeta$ have order $p^j$ for $j\ge1$. Put $x=\zeta-1$ and normalize $v_p(p)=1$, so $v_p(x)=1/(p^{j-1}(p-1))$. The unit coefficient at degree $p-1$ gives valuation $1/p^{j-1}$. Each higher term has larger valuation. Each nonzero lower term has positive degree and a coefficient divisible by $p$, since the constant vanishes exactly. Its valuation is strictly greater than 1. No cancellation is possible. [Interpolation, §3.2 p.1765, PDF 9](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=9) [IWASAWA@9] transfers nonvanishing since the other factors are nonzero. The character and its inverse both occur in the family.

The trivial character is different. At $T=0$ interpolation recovers the central zero already in the file. Nothing above compares the complex second derivative with a derivative in the character direction. With $a=4$, the old proposed bound $a-b\le1$ now says precisely $b=4$ because $b\in\{2,4\}$. It gives no intermediate step here.

The **exact** constant zero matters. The polynomial $\Phi_p(1+T)$ has the same reduction $T^{p-1}\bmod p$ but constant $p$, and vanishes at $\zeta_p-1$. Conversely $T^4\Phi_p(1+T)$ has four exact zeros at the origin and still vanishes at that character. The unit at degree $p-1$ is doing work too.

### Why the difference persists in the towers

Fable suggested that the difference $a-b$ survives at every finite layer. Here is a separate argument, specific to these two towers. Let $K_n$ be the degree $p^n$ layer over $\mathbb Q$ and $K_\infty$ their union. By abelian factorization, $L(E/K_n,s)$ is the product of the twists over the characters of $\operatorname{Gal}(K_n/\mathbb Q)$. This follows by decomposing the regular representation into its characters in the Euler factors, then continuing the product. Only the trivial character contributes to the order at 1.

For rank one needs a further step. Use the Selmer group and dual $X$ of [Stein–Wuthrich §6, pp.1775–1776, PDF 19–20](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=19) [IWASAWA@19]. There is no $p$-torsion over $K_\infty$. Indeed the subspace of such points would be Galois stable, hence zero or all of $E[p]$. The latter would make the full mod-$p$ image a quotient of a pro-$p$ group, impossible by surjectivity. There is consequently no $p$-power torsion there either.

Kummer and restriction therefore inject $E(K_n)\otimes\mathbb Q_p/\mathbb Z_p$ into the direct limit Selmer group. The restriction kernels vanish by inflation–restriction. Dualizing gives a quotient of $X$ with the dual Mordell–Weil action. Rank growth would give a nontrivial character of order $p^i$ in that quotient after tensoring with $\mathbb Q_p$, as the invariant part comes from $\mathbb Q$. Its irreducible polynomial $\Phi_{p^i}(1+T)$ would divide $f_E$ by localization at this height-one prime. It would then divide $L_p$ by Kato, contradicting the nonvanishing above. Thus rank remains four too. This statement concerns each tower separately. It says nothing about arbitrary extensions or the compositum.

## Replay

Run `python3 -B -m unittest discover -s experiments -p test_charles.py -v`. This regenerates both runs, verifies their recorded text and tests Fable's altered tables, the signs, local data and all the lift sums. It uses a temporary C99 executable when `cc` is available and direct Python counts otherwise. For the first run alone use `python3 -B experiments/charles.py`. These are finite checks with external arithmetic inputs. The Lean results concern reports only.
