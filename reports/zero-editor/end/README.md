# How much can the editor erase?

22 December 2026. [First account](first.md) · [Sign replay](signs-replay.txt) · [Trace replay](trace-replay.txt).

Both producer runs reproduce the packet's original signs.log and trace.log byte for byte. The trace inference has the correct arithmetic normalization and sign. Its 24-interval result makes the integer trace at 2 unique under GRH. Twenty-three intervals leave two integers with the integrality-only premises. This is a negative control on the particular inequalities, with no rival curve asserted. Using the conductor's multiplicative reduction separates its two possibilities earlier. One positive sign-change bracket supplies one witness, with no completeness or higher multiplicity assertion.

## Every finite prefix, with the centre erased

Take an elliptic curve over Q with known conductor N. Assume GRH, modularity, the explicit formula (Bober, *Conditionally bounding analytic ranks of elliptic curves*, arXiv preprint §2.1 Lemma 2.1, PDF p.3) and the zero count O(T log T). The reader gets lower multiplicity counts in intervals on the positive half of the critical line, with no double counting. Suppose every positive ordinate is eventually observed with its multiplicity, and its interval shrinks arbitrarily tightly. The reader can obtain rational enclosures of known real constants to arbitrary accuracy.

**For every finite prefix of prime power traces there exists a finite receipt identifying it even if the central multiplicity is never shown.** The receipt is the used zero intervals and multiplicities, the interval bounds on the weighted observations and known analytic constants, and the resulting integer exclusions. Its soundness holds even for an incomplete stream, while eventual arrival uses exhaustion and refinement.

To prove this, use the packet's $f(t)=(\sin(t/6)/(t/6))^4$ with continuous extension at 0, with even density $h$ supported on $[-d,d]$, $d=2/3$, positive in the interior. Let $u=1/100$ and set

$$B(t)=f(t)(1-\cos ut),\qquad p(x)=h(x)-\tfrac12(h(x-u)+h(x+u)).$$

Then $B\ge0$ and $B(0)=0$. The even density $p$ has support $[-D,D]$ with $D=d+u<\log2$, and $p(x)<0$ on $d<x<D$ since only $h(x-u)>0$ survives.

Enumerate the distinct prime powers $q_j=p_j^{k_j}$ in increasing order. Put $\ell_j=\log q_j$ and let $c_j=\alpha_{p_j}^{k_j}+\beta_{p_j}^{k_j}$ in arithmetic normalization. These traces are integers by the local polynomial recurrence. Choose a positive rational frequency in the nonempty open interval

$$\ell_j-D<w_j<\min(\ell_j-d,\ell_{j+1}-D).$$

This choice is effective by rational enumeration with logarithm enclosures. For $G_j=B\cos(w_jt)$ the density $p_j^*(x)=(p(x-w_j)+p(x+w_j))/2$ vanishes at later prime powers. At $\ell_j$ it equals $p(\ell_j-w_j)/2<0$. Define

$$K_{ji}=2\log(p_i)p_j^*(\ell_i)/q_i,\qquad T_j=\sum_{i<j}K_{ji}c_i.$$

In the packet's notation C for the archimedean term, the explicit formula gives the sums of $B(t)(1\pm\cos(w_jt))$ over the symmetric full multiset as

$$S_+=C(B)+C(G_j)-T_j-K_{jj}c_j,\qquad S_-=C(B)-C(G_j)+T_j+K_{jj}c_j.$$

Both summands are nonnegative and vanish at zero. If P and M are certified lower sums from the positive-zero witnesses and their reflections, then

$$M-C(B)+C(G_j)-T_j\le K_{jj}c_j\le C(B)+C(G_j)-T_j-P.$$

Once earlier integers are found, all known constants can be enclosed to arbitrary precision. For C evaluate the piecewise polynomial density integral in the packet. The integrand $(p(0)-p(x))/(e^x-1)$ has a removable singularity at zero with a computable limit on the first piece. Uniform rational interval refinement gives converging integrals, and the logarithms and Euler constant have converging series with explicit remainders. The weighted zero sums converge because the functions decay as O(t^-4). Given any positive target error, choose a finite portion with a smaller omitted mass, then sufficiently refine its intervals and the constants. The actual reader need never know a height at which its list is complete. Its outward interval from these inequalities has width tending to zero on the exhausting stream. Division by the strictly negative $K_{jj}$ reverses inequalities. The rule continues until exactly one integer remains and then certifies that integer forever. Induction gives termination for each finite prefix.

For $j=1$ take $w=1/50$. The rational bounds on log 2 in the packet give $d<\log2-w<D$ and $w+D<\log3$. Thus the diagonal is nonzero even though both complementary weights vanish at the centre. A single inequality would leave a half-line prior to other arithmetic constraints, while their intersection bounds the integer from both sides. As a computational control on extensions, the original decreasing sinc bound cannot apply past the first lobe. The interval [18,19] contains the zero at $6\pi$ and its positive endpoint values cannot serve as lower bounds throughout the interval. Uniform Lipschitz or rigorous interval evaluation works at all heights.

The finite stopping rule can fail to terminate for an incomplete positive-zero stream, if sign-change witnesses do not cover higher multiplicities, or if numerical enclosures have fixed errors. The theorem supplies neither a uniform number of observations through all cutoffs, nor a date for both rank/order reports.

## Erase some of the noncentral zeros as well

Take two elliptic curves E and E' over Q, allowing different conductors. Assume GRH for both. A common observed multiset of critical zeros with their actual multiplicities omits e(T) ordinates from the two curves combined through absolute ordinate T, counting both signs and the centre. At any prime power $q=p^k$ with a difference $\Delta c_q$ in arithmetic power traces, we have

$$\limsup_{T\to\infty}\frac{e(T)}{T}\ge \frac{|\Delta c_q|\log p}{4q}.$$

Hence a common multiset obtained by deleting o(T) zeros from each curve identifies the entire Euler product. The conductor need not be disclosed. This does not control the fraction of discarded zeros relative to the full O(T log T) count.

For a proof use $f_\epsilon(t)=(\sin(\epsilon t)/(\epsilon t))^4$ and the test $G_\epsilon(t)=f_\epsilon(t)\cos(t\log q)$. The density before modulation has form $h_\epsilon(x)=\epsilon^{-1}h_1(x/\epsilon)$ on $[-4\epsilon,4\epsilon]$, with $h_1(0)=1/3$ (the packet has $h(0)=2$ at $\epsilon=1/6$). For every sufficiently small positive $\epsilon$, the modulated support avoids zero and all log prime powers except $\pm\log q$, and the density at $\log q$ equals $1/(6\epsilon)$.

Subtract the explicit formula for the two curves with this test. The conductor contribution vanishes since the density is zero at the origin, the gamma terms agree, and common zeros cancel. The prime term difference is exactly $-\Delta c_q\log p/(3q\epsilon)$. Under GRH the contribution of each omitted ordinate is bounded in absolute value by $\min(1,(\epsilon|t|)^{-4})$ with value 1 at zero. Summation by parts against this decreasing continuous majorant yields

$$\frac{|\Delta c_q|\log p}{3q\epsilon}\le
4\epsilon^{-4}\int_{1/\epsilon}^\infty e(v)v^{-5}\,dv.$$

The boundary at infinity vanishes by the zero count. If $L=\limsup e(T)/T$ is finite, for any $\eta>0$ choose $\epsilon$ sufficiently small that $e(v)\le(L+\eta)v$ for $v\ge1/\epsilon$. The integral bound is at most $4(L+\eta)/(3\epsilon)$. Multiply by $3\epsilon$ and let $\eta$ tend to zero. Infinite L already satisfies the inequality.

The finite-erasure version dispenses with GRH if the shared data are exact complex zeros counted with multiplicity and only finitely many from each curve are deleted. In the subtracted explicit formula, each of the finitely many unequal complex terms stays bounded as $\epsilon$ tends to zero, while a differing prime trace would force divergence as $1/\epsilon$. This uses the full complex multiset.

This result concerns two potential explanations of the same infinite record. It does not exhibit a rival at any larger deletion rate, and gives no finite certificate for a claimed asymptotic omission count. Arbitrary shared subsequences need not meet its hypothesis.

## What identifies a curve

Faltings–Tate makes equality of all good prime traces sufficient to identify a rational isogeny class. See [ISOGENY@22](../../../sources/README.md) and the [previous Euler reading](../../../notes/euler.md). Modularity and the ordinary Sturm bound $\lfloor[\mathrm{SL}_2(\mathbb Z):\Gamma_0(N)]/6\rfloor$ on the Fourier coefficients of normalized weight-two newforms of known level N imply that some finite prefix suffices. Power traces through that bound determine the local Dirichlet coefficients there by exponentiating the formal local logarithms (or using the local polynomial recurrence); coefficients of composites follow by multiplicativity. The ledger's earlier squarefree refinement is MODFORM@188. These are external arithmetic theorems, without a new proof assistant implementation.

For the specific Stein curve, the Euler reading already excludes nontrivial rational isogenies out of it by Mazur's semistable theorem and the good Frobenius polynomials at 3 and 5. With that additional argument, identification up to rational isogeny selects its Q-isomorphism class. This sitting does not claim to reach the prime bound.

A negative control on general Q-isomorphism identification: $y^2=x^3-x$ and $y^2=x^3+4x$ are not Q-isomorphic (the short Weierstrass coefficient ratio -4 cannot be a rational fourth power), but the nonconstant map $(x,y)\mapsto(x-1/x,\ y(1+1/x^2))$ sends the first to the second by direct substitution, extends at infinity and is an isogeny over Q. Hence these have identical completed L-functions and zeros. Even the entire Euler product cannot distinguish the two isomorphism classes.

## Replay and scope

The two logs above preserve the runs from the original working packet. They use the fixed equation with conductor 234446 and positive functional-equation sign. The [first account](first.md) covers the directed 1024-bit computation and omitted terms. From the Dovetail root, `python3 -B experiments/zero_producer.py` independently checks the original 29 sign brackets on a finer grid. The [depth replay](../depth/README.md) tests their erasures with the multiplicative premise at 2. Both replays work without the original packet.

The two proofs above are external analytic arguments. Neither imports a spacing or averaging assumption. No BSD inequality or rank equality is inferred.
