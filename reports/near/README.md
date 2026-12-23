# Have we reached the same place?

23 December 2026. Start with [the reader's packet](card.md). The [opening account](before.md) includes the conjectures, what we knew from earlier runs and a mistaken column reading. No new reader has played this deal.

Keep the half-degree $m$ separate from the degree $2m$. A winning index always means **every** maximizer of the absolute charge. Keep the signed charges for the bill.

## What the reader could have known

The packet fits $G(t)=1-t^4$. Its first six ordinary Chebyshev coefficients are $(5/8,0,-1/2,0,-1/8,0)$. In particular, somebody offering the entire polynomial up to degree five is offering us the right six coefficients and an extra assertion about the tail.

Write $z=t^2$. The four readings require any polynomial difference to have the factor
$$
H(z)=z(1-4z)(1-16z/9)(1-z).
$$
With degree at most fourteen in $t$ the remaining multiplier has degree at most three in $z$. Let its coefficients in ascending order be $a,b,c,d$. The three even coefficients of the difference through degree five are, after multiplication by 4608,
$$
\begin{pmatrix}
192&144&124&108\\
192&208&184&162\\
64&32&32&35
\end{pmatrix}
\begin{pmatrix}a\\b\\c\\d\end{pmatrix}.
$$

To reproduce each column, expand $\cos^{2j}\theta$ in cosines. The coefficient at $2k$ is $\binom{2j}{j-k}/4^j$ for $k=0$, twice this for $1\le k\le j$ and zero thereafter. [First calculation](degree-first.txt) · [Rocq elimination](../../Dovetail/Near.v).

* Through degree twelve, $d=0$ and the kernel is zero. The sheet is determined.
* At fourteen the entire kernel consists of multiples of
  $D=H(z)(61-1332z+2400z^2-1088z^3)/61$.
  Every surviving history is $G-\epsilon D$. Its initial drop is $\epsilon t^2+O(t^4)$. Strict decrease forces $\epsilon\ge0$.
* The [derivative check](../../experiments/near_packet.py) verifies $\epsilon=1/8$ works. On each of five dyadic intervals, every Bernstein coefficient of the negative derivative in $z$ is positive. The least coefficient over all five comes to $951467/67461120$. The basis functions are nonnegative and sum to one. The endpoints are unchanged. Convex combinations give every intermediate allowance. This proves existence at fourteen. We need no estimate for the largest possible allowance.

[The location argument](location.md#which-signals-have-the-same-limit) now gives two possibilities for the limit of $2j^2/m$. It is **three** for $G$ and **one** for every admissible $\epsilon>0$. Both indices tend to infinity and both radii tend to zero. On the original squared ruler the limits of $j^2/m$ are $3/2$ and $1/2$. The first value comes from the quartic term.

**Last call.** Ask whether $a_6=0$. The sixth-degree coefficient of $D$ is $47/1464$. The bit also identifies which limit to report. Positive absolute error of any size can leave both answers possible, since $\epsilon$ can be arbitrarily small. A reading at $t=1/3$ has the same issue. There $D=-111568600/2625849981$. Without the extra bit, quote two with allowance one. Insist on a realized answer and the least allowance is two. [Rocq check](../../Dovetail/Near.v) of both allowances for the supplied two values.

## Remove the degree limit

I can let the reader name any finite collection of sites and coefficients, including the sites and probes used to compute any finite collection of bills. Keep $G$ fixed. Let $A$ contain the distinct positive absolute abscissas and 1. Let $N$ be an upper bound for all requested coefficient numbers. Set
$$
P(t)=t^2\prod_{a\in A}(1-t^2/a^2),\qquad
D(t)=P(t)T_L(1-2t^2),\qquad 2L>N+\deg P.
$$
The same Chebyshev fold appears again. With $t=\cos\theta$, the last factor is $(-1)^L\cos(2L\theta)$. The product formula for cosines puts the lowest possible frequency strictly above $N$. Equality in the condition can expose the top frequency of $P$ reflected down to $N$. Every named site is preserved. The coefficient of $z$ in $D$ is one.

Write $D=z+\sum_{i\ge2}d_i z^i$ and choose $\epsilon=1/(1+\sum_{i\ge2}i|d_i|)$. For $0\le z\le1$ the negative derivative of $G-\epsilon D$ in $z$ is at least $2z+\epsilon-\epsilon z\sum i|d_i|\ge z+\epsilon$. This is an effective construction on rational sites. The same existence argument holds for real sites, without claiming a rational algorithm on opaque reals.

Run any deterministic reader on $G$. If it stops after finitely many point and coefficient requests, the construction gives another **fixed** polynomial inducing the very same transcript and a different limit. This also covers adaptive requests, since every answer along that branch agrees. Thus such a reader cannot always certify the limit and halt on $G$. The reader cannot request a derivative, the exact degree, a statement about all remaining coefficients or a future stopping date. For example the second derivative at zero separates our two cases immediately. There is no distribution on histories.

## A retreat with the net bill settled

The [first explicit construction](packet-first.txt) used the general high-frequency method before we found the minimum degree. Keep this one for the return journey. It uses $D=H(z)T_7(1-2z)$ and $F=G-D/32$, of degree **22**. The larger subtractions $D/8,D/16$ both make the derivative positive at $z=1/64$. Seven intervals certify $F$ decreases. The simple coefficient bound above is sufficient and very conservative.

| Half-degree | 2 | 3 | 9 | 10 | 11 | 12 | 32 | 63 | 64 | 128 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Winner on $F$ | 1 | 2 | 3 | 3 | 3 | 4 | 8 | 13 | 3 | 5 |
| Winner on $G$ | 1 | 2 | 3 | 4 | 4 | 4 | 6 | 9 | 9 | 13 |
| Same signed total | yes | no | no | no | yes | yes | yes | yes | yes | yes |

The first new sample at $1/3$ distinguishes this pair at $m=3$. A reader receiving only winning sets must wait until 10. At 12 those sets agree again. Both polynomials are reproduced exactly from 11 onwards. The preceding unequal bills date the last discrepancy of the totals at 10. Only the degree evidence entitles us to call it last. [All 128 rows](return.txt).

At 63 the winner on $F$ leads cut 12 by between 10608 and 10609 millionths of the winning magnitude. At 64 the new winner leads cut 2 by between 2521 and 2522 millionths. [Direct check](audit.txt). The reversal happens with zero signed error on both sheets. The different magnified limits eventually exclude a reunion. The finite run alone cannot date their last agreement.

[Lean](../../clients/Client/Packet.lean) recomputes these four contests in integers. At node $i$ on the original grid, the weight times $2^{2m}(2m)!$ is $(-1)^i\binom{2m}{i}$ times the product of $4m-1-2l$ over $0\le l\le2m$, $l\ne i$. The omitted factor divides the product exactly. Pair opposite nodes. Charge the probe using the negative of the outside pair. With $d=(2m)^2$ the polynomial readings are multiplied by $288d^{11}$. The kernel checks the strict contests, the total weight and the two zero bills at each degree. The identification of the integer formula with the interpolation experiment is algebra on this page. The [direct rational calculation](../../experiments/near_audit.py) uses the products before clearing denominators.

## The author who changed just one point

Here the reader receives **all** integral Chebyshev coefficients and the winning charge indices alone. Compare $1/(1+25t^2)$ with the same function raised by $\delta>0$ just at zero. There is no continuity promise. The integrals agree. If the actual sample at zero is disclosed, the two histories separate at once.

In units of the signed central interpolation weight the central charge is positive and gains $\delta$. No other charge changes. At a given $m$ subtract the central magnitude from the greatest rival magnitude. Call this lead $b_m$.

* If $b_m>0$, a smaller positive revision preserves the winners, equality adds zero to the winning set and a larger revision leaves only zero.
* If zero is already the unique winner, it stays so. In the original file zero wins alone through eight and loses thereafter. Consequently an arbitrarily long finite opening can be preserved with a single positive revision smaller than all the positive leads in the opening.
* For $m\ge3$, every other normalized unit price has magnitude below one. A Runge drop across a gap of width at most $1/m$ is at most $5/m$. Thus $m\delta\ge5$ forces zero to win strictly, including at equality. [Rocq proof](../../clients/LastReading.v).

For $\delta=1/100$ the [exact sweep](first.txt) checks every half-degree 1 through 500. The smallest lead between 9 and 139 occurs at 139 and lies between $0.01000512$ and $0.01000513$. At 140 it lies between $0.00991601$ and $0.00991602$. [Lean](../../clients/Client/Packet.lean) independently checks the two contests on each side. The first difference is at **degree 280**. The sweep plus the tail proof give **degree 278** as the last agreement between the two histories. Degree 16 is the earlier, different last agreement of the unit and charge winners on the original signal.

## Two more rulers

**Gibbs.** On the angular ruler $u$ the first crest is at $\pi/n$ for the first $n$ Chebyshev modes of the jump, $n$ even. Read at intervals $\pi/N$. With $N=n$ the crest is one step away. With $N=n^2$ it is $n$ steps away. The physical location and coefficient file are identical. [Calculation and averaging control](../../paper/start-at-the-other-end.md#leave-the-jump-where-it-is). The control averages the first $n$ partial sums with equal weights and loses the overshoot. Adding observations leaves the original crest in place.

**Lantern.** Use the [six-by-eight construction](../../paper/lift-the-string.md#8-how-small-were-the-triangles), even $n\ge4$ around and $n^3$ strips up. Let $a=6(1-\cos(\pi/n))$ and $b=n^2a$. The [finite bounds](../../paper/lift-the-string.md#10-keep-every-old-pin) give $27\le b\le30$. On either stop the two pins are vertically aligned. The paper distance is the straight distance on the development. The ambient chord is available on the fold if the string may be lifted.

| Stop after | Chord | Paper distance squared | Nine units reach on the paper? |
|---|---|---|---|
| $n$ strips | $8/n^2$ | $((8/n)^2+b^2)/n^2$ | yes |
| $n^2$ strips | $8/n$ | $(8/n)^2+b^2$ | no |

Each count diverges, each chord tends to zero. The second paper distance tends to $3\pi^2$ and the first to zero. [Rocq](../../Dovetail/Near.v) checks the finite verdicts from the stated bounds. Doubling $n$ retains all earlier pins. The stops move. No claim is made about a fixed pair of pins.

## Which pin carries the bit?

The maker names $c=1$ or $3$ in private. The reader knows the rules and sees two yes/no replies. The attendant tries the nine units on the development, then lifts the string on the fold. The counts, the pin and the maker's arithmetic stay covered. There is no averaging over pins or appointments.

**Agree on the conversion first.** Keep the half-degree $m$ and the number $n$ round a ring independent. The maker supplies an index $0\le j<m$ and the receipt $12|2j^2-mc|\le m$ at this $m$. Thus $u=2j^2/m$ is within $1/12$ of $c$. On the lantern above, take $n$ even and at least eight. Stop at the nearest even strip $q$ to $n^2u/4$, taking the earlier one in a tie. Since $0<u<4$, the stop is available. Put $v=4q/n^2$. The change costs at most $4/n^2\le 1/12$. It costs zero when $m=n^2/4$, since then $q=2j^2$.

The square $Y$ of the paper distance satisfies $16Y=v^2L$ with $L=(8/n)^2+b^2$ in $[729,904]$. At one we have $6v\le7$, so $16\cdot36Y\le49\cdot904<16\cdot36\cdot81$. At three, $6v\ge17$ and $16\cdot36Y\ge289\cdot729>16\cdot36\cdot81$. Only one reaches. Both reach on lifting since the chord is $2v/n$.

[The four clients together](../../clients/Client/NearJoin.lean) prove the two strict verdicts given the ruler, receipt, rounding and geometric equations. They take $c=p-1$ for $p=2,4$. The [timetable](location.md#from-one-comparison-to-every-later-degree) with $r=12$ pays for the receipt on every sufficiently late Runge or quadratic row. For the quartic the argument here is asymptotic. Either receipt can be checked at a single round. A promise of convergence alone allows any finite opening followed by indices obtained by rounding $\sqrt{cm/2}$ for either $c$.

**Try the [exact stops](stops.txt).** At $n=16,m=128$ the supplied indices 8 and 14 give $u=1,49/16$ and strips 64 and 196. Both receipts pass. These trial indices need no claim of winning a contest.

Now use actual winners from [the retreat](#a-retreat-with-the-net-bill-settled). Keep $n=16$ and use $m=63,64$. The stops for $F$ are 344 and 18. Those for $G$ are 164 and 162. Only 18 is within reach on the paper. Every lifted trial succeeds. The replies identify the list among these two. All four receipts fail for both targets. In particular the second reading on $F$ gives $u=9/32$, well short of one.

Two controls test the allowances. With $(n,m,j)=(6,18,3)$ the tie at nine rounds to eight. An exact one arrives as $8/9$. With $(16,160,10)$ the paper square remains in $[72925/1024,90025/1024]$, straddling 81. We record **undecided** at this precision. The maker has no receipt for either target there.

## Replay

Run from the root. These commands leave the saved files alone.

~~~sh
./scripts/check.sh
python3 -B experiments/near_bridge.py
python3 -B experiments/near.py
python3 -B experiments/near_packet.py
python3 -B experiments/near_audit.py
python3 -B experiments/near_stops.py
python3 -B experiments/printed.py
python3 -B -m unittest discover -s experiments -p test_near.py
~~~

The bridge runs after `lake build Client`. It compares the two Lean score definitions and two signed integer rows with the earlier Python recurrence on 500 cuts over 16 grids. The tests also replay the degree search, return rows, stop intervals and four pictures. Run `python3 -B experiments/near_figures.py` to regenerate the SVGs. The drawing coordinates use floating point. [Finite bounds and the general argument](location.md) · [The four questions in print](routes.md) · [Ledger](../../CLAIMS.md).
