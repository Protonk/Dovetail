# A pair for Dovetail · 18 December 2026

A selected example, following the first reading at 99a92ae. The finite calculations run in Python. The deductions use external theorems in ordinary mathematics.

From the Dovetail root run

~~~sh
python3 -B experiments/companions.py
~~~

The script imports integer interval routines from `experiments/small.py` and uses Python's standard library. See [the replay](../experiments/companions.py) and [its output](companions-run.txt). Dates below refer to the order of the investigation on 18 December. The equations came from Mazur and Rubin. I searched common twists for small points, used floating point screening, selected +133, then fixed the inputs and recomputed with outward bounds. I used Cremona's results on the optimal base curves. I did not use any rank or Sha fields for the twists. This is a selected example, with no claim about frequency or prediction.

## What the reader sees

Let $D=133=7\cdot19$. For $y^2=x^3+ax^2+bx+c$, use the twist with coefficients $(Da,D^2b,D^3c)$. Call the twists $A,B$ in the following order.

| Base | Base coefficients | Twist coefficients |
|---|---|---|
| 676B1 | $(1,-4,-12)$ | $(133,-70756,-28231644)$ |
| 676E1 | $(0,-28561,1856465)$ | $(0,-505215529,4367588248205)$ |

The unknown input is promised to be one of these two twists. A query gives a number field $F$ and quadratic character $\chi$ of $F$, including the trivial one. The reply is $\dim_{\mathbb F_5}\operatorname{Sel}_5(E^\chi/F)$. Give the reader the whole function if desired. It gets no equation, coefficients, timing, labels, covering equations or marked image of rational points.

[Mazur–Rubin, *Selmer companion curves*, arXiv v2](https://arxiv.org/pdf/1203.0620#page=4), Theorem 3.1 and Remark 3.2 pp. 4–5, Example 4.6 pp. 6–7, Appendix A.1 p. 17 (PDF same), give a symplectic identification on 5-torsion for the base curves and identification of the Selmer groups inside cohomology. Composing each query character with the fixed twist by multiplication gives the same assertions for $A,B$. Hence every such reply agrees. Even the subspaces agree after that identification. At 3 the ordinary Frobenius traces are $-2,3$. Giving their signs separates these two inputs immediately, although the traces agree modulo 5.

## Ledger

| Claim and scope | Status and inputs | Replay or argument |
|---|---|---|
| Every query above agrees | External theorem for this fixed pair | Mazur–Rubin above |
| $a(A)\ge2$ and neither curve has rational 5-torsion | Finite checks plus reduction at good primes | `witnesses` below |
| $b(B)=a(B)=0$ | Finite checks, modularity and low analytic rank theorem | `center` and Wiles |
| $b(A)=2$ without the two points | Finite checks, modularity, optimal base data and integrality | `center`, `second` and the periods below |
| $a(A)=2$, $\mathrm{Sha}(B)[5^\infty]\cong(\mathbb Z/5)^2$, $\mathrm{Sha}(A)[5]=0$ | Also uses the analytic upper bound on the 5-part for $B$ and the companion theorem | `period_b`, Frobenius and Kummer below |
| Image of $\operatorname{Sel}_{25}\to\operatorname{Sel}_5$ is all for $A$, zero for $B$ over $\mathbb Q$ | Deduction from preceding row | No direct 25-descent or pairing computation |
| Central zero of 389a1 without points | Separate denominator theorem | `check_389` and [the comparison with order four](four.md) |

## Two point classes

For $A$ take $P=(1064,35378)$ and $Q=(476,8722)$. At 3 the group orders are 6 for $A$ and 1 for $B$, excluding 5-torsion by good reduction. At 23 and 37, multiply reductions on $A$ by the group order divided by 5. This kills every multiple of 5.

| Prime | Multiplier | Image of $P$ | Image of $Q$ |
|---|---|---|---|
| 23 | 6 | $(14,1)$ | $(14,22)$ |
| 37 | 9 | $(22,1)$ | $(1,12)$ |

The second image is the negative of the first in row one and twice the first in row two. Thus $mP+nQ\in5A(\mathbb Q)$ forces $m-n=m+2n=0\bmod 5$. Either row alone admits nontrivial relations. The two independent classes give rank at least two because there is no rational 5-torsion.

## What the numerical measurements certify

Use the normalization of Dovetail's `notes/arithmetic.md`. The common conductor is $N=3458^2$ by the coprime fundamental twist formula ([Radziwiłł–Soundararajan, p. 2, PDF 2](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2), shifting their center from $1/2$ to 1). The bad factors are trivial since all bad exponents are 2. Count at good primes and use the Euler recurrence. Write $c=2\pi/3458$, $q=e^{-c}$, $f(y)=\sum a_n q^{ny}$, $\widetilde\Lambda(s)=c^{1-s}\Gamma(s)L(E,s)$.

At $M=10000$ the replay encloses $q$ between consecutive integers $9981846499451422,9981846499451423$ in units of $10^{-16}$. It uses Machin's formula, alternating Taylor bounds and directed rounding throughout. The following are **inclusive intervals in millionths**.

| Curve | $f(1)$ | $L(E,1)/2$ | $\widetilde\Lambda''(1)/4$ |
|---|---|---|---|
| $A$ | [183989733,184287907] | [−15,15] | [3395756,4420847] |
| $B$ | [944262479,944560653] | [7965803,7965832] | unused |

Since $f(1)=w f(1)$ by the Fricke relation, the first column proves $w=+1$ on each. Hence $L(E,1)/2=\sum a_n q^n/n$. With $|a_n|\le2n$ the omitted radius for this sum is bounded by $T=2q^{M+1}/(1-q)$, and for $f(1)$ by $T(M+1+q/(1-q))$. The included radii are at most 15 and 149087 millionths respectively. The second column alone leaves $A$ unresolved. For $B$ it proves nonvanishing, so [Wiles, Clay description, p. 4, PDF 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) gives rank zero.

For the third column on $A$ integrate $\sum (a_n/n)e^{-cny}\log(y)\,dy/y$ from 1 to infinity. Use $y_i=(33/32)^i$, $0\le i\le316$, enclose each signed exponential term between its endpoint values, and use cell weight $(2i+1)\log^2(33/32)/2$. The total before the common log squared is positive at both bounds. Enclose the log between $1/33$ and $1/32$. The $n$ tail costs at most $T$ by $c(M+1)>1$ and $\log y/y\le1$. Beyond $Y=y_{316}$ the remaining integral costs at most $1200e^{-cY}/(1-e^{-cY})$ since $c>1/600$. These two tails together cost at most 15 millionths.

## A discrete set of admissible answers

[Cremona's optimality data](https://johncremona.github.io/ecdata/) identify both **base** curves as optimal, and [Cremona, Theorem 1(a), §3.8, author's PDF p. 18](https://johncremona.github.io/papers/ecdb_ants.pdf#page=18) supplies Manin constant 1 at this level. These are external computations. The bases have discriminants $-2^8 13^2$ and $2^4 13^{10}$ respectively, so the given models are minimal. The twists multiply these by $D^6$ and remain minimal, since every valuation is less than 12.

[Wiersema–Wuthrich, *Integrality of twisted L-values*, v3, (1) and Theorem 2(b), pp. 2–3, PDF 2–3](https://arxiv.org/pdf/2004.05492#page=3) apply to the nontrivial even primitive quadratic character of conductor 133 prime to 676. The Gauss sum is $\sqrt{133}$. For either twist $E$ of $E_0$,
$$
\sqrt{133}\,L(E,1)/\Omega(E_0) = L(E,1)/\Omega(E)\in\mathbb Z .
$$
Here $\Omega$ sums over **all** real components. The equality follows from the change of variables $(x,y)\mapsto(Dx,D^{3/2}y)$.

On the first base the upper arc $3\le x\le4$ has $0<2y<16$, so $\Omega>1/16$. The enclosed ratio therefore has modulus strictly less than 1. Its only admissible value is 0. The even sign and third column now give $b(A)=2$ without using the rational points.

For the second base bracket the three roots $e_3<e_2<e_1$ of the cubic in intervals of width $10^{-6}$ by sign changes. Four arithmetic-geometric mean iterations enclose
$$
\Omega=2\pi/\operatorname{AGM}(\sqrt{e_1-e_2},\sqrt{e_1-e_3})
$$
between 0.816589 and 0.816590. See [Cremona–Thongjunthug, (12), p. 18, PDF 18](https://arxiv.org/pdf/1011.0914#page=18) and double their least real period. The twist ratio lies in $[224.999588,225.000403]$, forcing **225** by integrality. This is a normalized central value. Equating it directly to the order of Sha would omit local factors and assume a BSD formula.

## Borrowing a bound

Take any two curves over $\mathbb Q$ with equal 5-Selmer dimensions and no rational 5-torsion. Suppose the second has nonzero central value, good ordinary reduction at 5 and surjective mod-5 representation. Then
$$
a(A)\le\dim\operatorname{Sel}_5(A)=\dim\mathrm{Sha}(B)[5]
\le v_5( L(B,1)/\Omega(B) )-\sum_v v_5(c_v(B)).
$$
The middle equality uses analytic rank zero on the second curve and both Kummer sequences. The inequality on the right is [IWASAWA@24] (8.1). The two real-period conventions differ at most by a power of two. A bound on B travels, even though a point of A need not travel with it. The argument needs only the untwisted equality of dimensions. All the extra twist queries enter the indistinguishability question.

## Check the hypotheses

For $B$, $a_5=2$ gives good ordinary reduction. At 3 the discriminant of the Frobenius polynomial is $-3$, a nonsquare mod 5. Thus the mod-5 representation is irreducible. At 41 the group order is 45, hence the polynomial reduces to $(X-1)^2$ mod 5. Frobenius cannot act as the identity since $25\nmid45$. This gives a nontrivial transvection. Irreducibility gives a conjugate with a different fixed line. In the basis of the two lines their powers give all upper and lower elementary unipotents, generating $\mathrm{SL}_2(\mathbb F_5)$. The determinant is cyclotomic and surjective.

Thus [Stein–Wuthrich, §8.1, (8.1), pp. 1779–1780, PDF 23–24](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=24) give
$$
v_5(\#\mathrm{Sha}(B)[5^\infty])\le v_5(225)=2
$$
since the torsion contributes nothing at 5 and the Tamagawa valuations are nonnegative. Only the upper bound is used. Kummer for $A$, companionship and Kummer for $B$ give
$$
2\le a(A)\le\dim\operatorname{Sel}_5(A)=\dim\operatorname{Sel}_5(B)=\dim\mathrm{Sha}(B)[5]\le2 .
$$
All groups here are over $\mathbb Q$, dimensions over $\mathbb F_5$. This also forces exponent 5 on the second 5-primary part. All classes on $A$ come from points and lift modulo 25. On $B$ the lift image is $5\mathrm{Sha}(B)[25]=0$. Compare `notes/arithmetic.md`, final section. Knowing only two independent classes in $\mathrm{Sha}(B)[5]$ would leave open the group $(\mathbb Z/25)^2$, where every such class lifts.

For a direct independent test, [Morgan–Smith, v3, Theorem 1.3 and Example 1.4, p. 5, PDF 5](https://arxiv.org/pdf/2103.08530#page=5) identify the kernel with the lift image. Their [Proposition 4.4, p. 21, PDF 21](https://arxiv.org/pdf/2103.08530#page=21) allows subtraction of the two extensions with their local conditions, after identifying the end terms. Can one evaluate the resulting pairing on $P,Q$ directly? With the usual alternating Cassels–Tate form for elliptic curves, the argument here predicts a nonzero off-diagonal entry on this basis. It gives no particular signed value. A direct nonzero value would exclude their span from the radical on $B$. A purely arithmetic proof of rank zero by this route would still need to bound the rest of the Selmer group.
