# How Deep? · Which brackets may the editor erase?

22 December 2026 · [First account](first.md) · [Reader](reader.py) · [Host audit](erase.py) · [First run](run.txt)

On the fixed packet of 29 positive zero brackets, **the editor may delete twelve brackets if they choose the right ones. One deletion can already defeat the reader.** Both limits are sharp for the two specified inequalities and the chosen packet. The reader is recovering one local factor at 2.

## The contract

The producer's input is the integral curve
$$
E:y^2+xy=x^3-x^2-79x+289,
$$
with conductor $N=234446=2\cdot117223$ and functional equation sign $+1$. The brackets were already chosen and tested in the incoming 22 December working packet. The reader uses the conductor, the lower count of four zeros in $|s-1|<1/100$ (multiplicity included), and precisely those brackets $I_k=(k/100,(k+1)/100)$ which survive the editor. The host keeps the full certified list in the audit. For a sitting, deal only reader.py and the retained bracket indices, keeping the host audit and this account out of the reader's context. There is no assertion that the surviving brackets exhaust zeros at any height. Each surviving bracket contains at least one positive ordinate, and reflection supplies the matching negative ordinate.

The reader has no equation, point counts, missing-zero count, zero table or other Euler factors. The conductor says that 2 is a multiplicative prime, so $a_2\in\{-1,1\}$. Assume modularity, the explicit formula and GRH for each curve under consideration. For any elliptic curve over $\mathbb Q$ satisfying these observations and assumptions, the reader's sound conclusion is about its factor at 2. A value surviving the reader is a formal coefficient allowed by its inequalities. No second rational elliptic curve realizing the alternative has been constructed.

## Two inequalities

Use the completion $g(z)=Q^z\Gamma(1+z)L(E,1+z)$, $Q=\sqrt N/(2\pi)$. Put $f(t)=(\sin(t/6)/(t/6))^4$, $f(0)=1$, $w=2/5$, $G(t)=f(t)\cos(wt)$, $F_\pm=f\pm G$. All the real-ordinate weights $F_\pm$ are nonnegative. With
$$
F(t)=\int_{\mathbb R}h_F(x)e^{itx}\,dx,\qquad
C(F)=\frac1\pi\int_{\mathbb R}F(t)
\bigl(\log Q+\Re\psi(1+it)\bigr)\,dt,
$$
the explicit formula in arithmetic normalization is
$$
\sum_{\gamma}F(\gamma)
=C(F)-2\sum_{p,k\ge1}(\alpha_p^k+\beta_p^k)p^{-k}\log p\,h_F(k\log p).
$$
The left counts all nontrivial zeros of the completion with multiplicity, on GRH. The roots use $\alpha_p+\beta_p=a_p$. See Bober, *Conditionally bounding analytic ranks of elliptic curves*, Open Book Series 1 (2013), Lemma 2.1, printed pp. 137–138, PDF pp. 4–5. Bober centers at $1/2$ and uses $\widehat F(y)=2\pi h_F(2\pi y)$. The first page and lemma of the repository's local edition were inspected. [BOBER@4–5](https://msp.org/obs/2013/1-1/obs-v1-n1-p07-s.pdf#page=4)

The density of $f$ is the fourfold convolution of the uniform density on $[-1/6,1/6]$. On $x\ge0$ it is
$$
h(x)=\begin{cases}
2-27x^2+81x^3/2 & 0\le x\le 1/3,\\
(2-3x)^3/2 & 1/3\le x\le 2/3,\\
0 & x\ge 2/3 .
\end{cases}
$$
Extend evenly. The density of $G$ is $(h(x-w)+h(x+w))/2$. Since $2/3<\log2$ and $\log2<2/3+w=16/15<\log3$, the only prime power in the two sums is 2. Define
$$
\kappa=\tfrac12\log2\,h(\log2-w)>0.
$$
The two total masses are exactly $C(f)+C(G)-\kappa a_2$ and $C(f)-C(G)+\kappa a_2$.

For a bracket $I_k=(l,r)$ put $m=(l+r)/2$. The function $f$ decreases on $(0,6\pi)$, containing every bracket. Use the lower rational bound $f_*(r)$ for $f(r)$, and lower and upper rational bounds $c_*,c^*$ for $\cos(wm)$. Define the contributions
$$
P_k=2f_*(r)\max\{0,1+c_*-w(r-l)/2\},\qquad
M_k=2f_*(r)\max\{0,1-c^*-w(r-l)/2\}.
$$
The Lipschitz bound for cosine holds throughout that bracket. Each contribution counts the reflected zero once as well. For $\eta=1/100$, write $P_c=4f_*(\eta)(2-w^2\eta^2/2)$ and $M_c=0$ from the four central witnesses. For every retained subset $S$ the independent inequalities are
$$
P_c+\sum_{k\in S}P_k\le C(f)+C(G)-\kappa a_2,\qquad
\sum_{k\in S}M_k\le C(f)-C(G)+\kappa a_2.
$$
Omitted zeros, including the entire unobserved tail, contribute nonnegative amounts. No upper bound on their contributions is imported and no averaging of positions is assumed.

## A sharp threshold

The exact replay verifies that $-1$ satisfies both constraints on the full packet even using the most stringent constants from their certified boxes. Erasure weakens both constraints, so $-1$ is always available in this model. Therefore the minus constraint can never exclude $+1$ and the whole question is whether
$$
\sum_{k\in S}P_k>T=C(f)+C(G)-\kappa-P_c.
$$
The strict inequality matters. The replay gives $T\in[14.211815163,14.215715400]$.

For each retained count $r$, the $r$ smallest $P_k$ minimize the retained sum and the $r$ largest maximize it. Exchanging a larger contribution for a smaller one proves the former and reversing the exchange proves the latter. The contributions are nonnegative, so these extreme sums are nondecreasing with $r$.

For the 16 largest contributions, the surplus above $T$ lies in $[-0.066357581,-0.062457345]$. For the 17 largest it lies in $[0.013720815,0.017621052]$. Thus no choice of sixteen can succeed and the best seventeen do succeed. Keep indices
$$
173,233,304,358,425,471,516,582,644,673,
987,1035,1058,1089,1155,1204,1224.
$$
The threshold still succeeds after twelve deletions. For comparison, keeping the initial twenty brackets in height order fails and twenty-one succeeds. If the reader receives brackets successively, the first appearance of a successful subset and the arrival of the proof that it succeeds are separate dates.

Across all 29 brackets the surplus is in $[0.341717373,0.345617609]$. The $P_{173}$ contribution is larger than 3.340205497. Deleting that single bracket causes the worst possible one-deletion loss and the two candidates are both allowed. Deleting just one of 173, 233, 304, 358, 425, 471 or 516 suffices to lose identifiability. Deleting any one of the other 22 still forces $-1$.

| Reading | Outward interval for $a_2$ | Surviving signs |
|---|---|---|
| All 29 | $[-1.656978028,-0.408532351]$ | $-1$ |
| Best 16 | $[-30.381505484,1.273520772]$ | $-1,+1$ |
| Best 17 | $[-23.884886121,0.943443868]$ | $-1$ |
| 28, deleting 173 | $[-3.443990870,13.359534105]$ | $-1,+1$ |
| First 20 | $[-2.479455043,1.246265326]$ | $-1,+1$ |
| First 21 | $[-2.174972994,0.869864281]$ | $-1$ |
| All 29, central reading withdrawn | $[-1.656978028,32.566650522]$ | $-1,+1$ |

The last control changes a different part of the input. The central witness count is fixed in the stated bracket-deletion contract. In all first six examples the signs are undecided or forced even if the gamma constants and $\kappa$ are evaluated exactly, holding the certified bracket masses fixed. In particular the failed best sixteen cannot be rescued just by improving the constant evaluations. A reader using different weights, more precise individual brackets or other arithmetic may do better.

## Several unknown primes

A reader may know all but a finite list of local factors within a chosen Fourier support. The conductor restricts bad-prime candidates and the Hasse bound restricts good-prime candidates to finite sets of integers. Compute prime-power root sums from each candidate (e.g. $S_0=2$, $S_1=a_p$, $S_k=a_pS_{k-1}-pS_{k-2}$ for good primes). A fixed list of nonnegative tests then gives a finite family of inequalities of the form $P_j(S)\le R_j(q)$ for a candidate vector $q$. The observed mass is again an additive lower bound. Include all prime powers in support, and any known factors in the constants of $R_j$. The actual vector must survive every test on every subset.

If the full packet excludes a rival $q$, define $d_j=P_j(\text{all})-R_j(q)$. Deleting the set $D$ admits that rival exactly when
$$
\sum_{k\in D}P_{j,k}\ge d_j\quad\text{for every test }j.
$$
Therefore the minimum number of deletions needed to admit a rival is the minimum size of such a set over all rival vectors and their joint constraints. One can compute it by a terminating finite enumeration. When only one inequality can fail, the largest-first ordering suffices, as above. With two tests, consider two abstract witnesses with contribution vectors $(2,0)$ and $(0,2)$ and a rival whose allowances are $(1,1)$. Each constraint separately takes one deletion to undo. They require two deletions together. This is a small control for an incorrect application of single-test sorting to several tests. The cooperative question instead seeks the smallest subset excluding every rival.

What the How Deep? reader gains is an explicit test on the chosen envelope of observations. Merely counting the surviving receipts can miss the difference between a certificate and an unresolved question. The fixed instrument supplies both a successful selection and a competing selection where the same data reduction leaves multiple formal values.

## Replay and evidence

Run from the repository root in plain Python 3.9+ without optimization.

~~~sh
python3 -B reports/zero-editor/depth/erase.py
~~~

The audit imports reader.py, which contains the reader-only rational arithmetic from the incoming working packet. A live reader can run it with just the retained left endpoints in hundredths, for example `python3 -B reader.py 173 233`. A fixed 1024-bit scale controls the cosine recurrence with angle step $wm/32$; its two initial Taylor bounds use degrees 180 and 182. The two sinc Taylor bounds have degrees 32 and 34. Machin's alternating series bounds $\pi$. Logarithms are enclosed via dyadic scaling, the atanh series through power 39, and its positive geometric remainder. Euler's constant is enclosed by the harmonic sum at 100,000 terms with the $1/100000$ remainder.

For an even density $p$ supported on $[-d,d]$, the gamma integral is evaluated as
$$
C(F)=2p(0)\left[\log\frac{Q}{1-e^{-d}}-\gamma_E\right]
+2\int_0^d\frac{p(0)-p(x)}{e^x-1}\,dx .
$$
This follows from the integral for the real digamma function and accounts analytically for the tail $x>d$. On each polynomial piece the reciprocal denominator is bounded between $1/x-1/2+x/12-x^3/720$ and $1/x-1/2+x/12$. For $C(G)$ the signed remainder uses $|p(0)-p(x)|\le2$, charging $2d^4/2880$ before doubling. The exponential estimates in the code use a degree-100 Taylor truncation with a geometric remainder. All arithmetic comparisons for the deletion results are rational. Displayed intervals are rounded outward. No zero ordinate is evaluated by the reader.

| Status | Exact scope | Replay |
|---|---|---|
| Conditional arithmetic deduction | Every elliptic curve with the declared conductor and the retained observations, assuming GRH and the explicit formula, has its $a_2$ in the two bounds above. | BOBER@4–5, the incoming working packet's sign and central-cluster certificates, and the reader. |
| Exact finite threshold for the declared reader | All subsets of these 29 brackets with the central observation fixed and the coefficient set $\{-1,1\}$. Both strict and weak comparisons controlled by rational enclosures. | [erase.py](erase.py), [run.txt](run.txt). |
| Unresolved arithmetic | Actual realization of the formal $+1$ candidate on an erasure that defeats the reader. Identification of other local factors, the complete curve, the central order and either rank inequality. | Each of these would need additional evidence. |

The first account was saved at 15:16:37 UTC, SHA-256 `133abe755058520cce7db5ca119e84357cc0481720fa43e68d0d4f9799839b4d`. The first run was saved by 15:18:57 UTC, SHA-256 `52f7a8f66c6569e643d189d09ddd21b87b9bd68705359916c76bbb19a246982f`. No later table was consulted in selecting the test or the bracket set. The original packet used the equation to make the witnesses. This reader's result is a separate reduction of those witnesses.
