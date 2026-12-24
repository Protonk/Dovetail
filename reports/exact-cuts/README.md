# When did the last cut fail by more than a twelfth?

23 December 2026 · [How Deep? §§41–42](../../paper/how-deep.md#41-how-far-apart-can-the-two-cuts-be) · [Earlier comparison](../near/location.md) · [Lean](../../clients/Client/ExactCuts.lean) · [Replay](../../experiments/twelfth.py) · [Record](checked.txt)

At every positive integer half-degree $m$, keep **every** cut tied for greatest absolute charge. Write $j$ for its index and $u=2j^2/m$ for the magnified distance on the folded ruler. We want $|u-c|\le 1/12$. Equality passes.

| Signal | $c$ | Last failing $m$ | Winning $j$ | First permanently safe $m$ | Winning $j$ there |
|---|---:|---:|---:|---:|---:|
| $1-t^2$ | 1 | 966 | 21 | 967 | 22 |
| $1/(1+25t^2)$ | 1 | 1969 | 30 | 1970 | 31 |
| $1-t^4$ | 3 | 3266 | 69 | 3267 | 70 |

On the quartic every half-degree from 3174 through 3264 passes. Then 3265 and 3266 fail. The last column records a meeting with the tolerance. The right to keep that meeting comes from the comparisons below and a finite search. There is no sampling law on cuts.

## What is on a sheet?

Interpolate in degree at most $2m$ at $i/m$ for $-m\le i\le m$. Read at $1-1/(2m)$. Use prediction minus truth. Fold by $s=1-2t^2$, insert the probe with weight $-1$, and accumulate weights from the right. Multiply each sum by the increase in the signal across its gap. This gives signed charges whose sum is the error. The two powers have net error zero once their degree is reproduced. That cancellation need not identify a largest charge.

Divide every response by the **signed** interpolation weight at zero. In grid units let $a=m-1/2$. The gaps are $[j,j+1]$ for $0\le j\le m-2$, then $[m-1,a]$ and $[a,m]$. Give this last cut P index $m$ for the test. The [paired Lagrange products](../near/location.md#which-row-does-lean-receive) give the response $(-1)^j v_j$ for $j<m$, where

$$
t_0=v_0=1,\quad d_j=\frac{a^2}{a^2-j^2},\quad
t_j=\frac{m-j}{m+j}t_{j-1},\quad
v_j=(t_{j-1}+t_j)d_j-v_{j-1}.
$$

At P the response is $(-1)^m t_{m-1}a^2/(m^2-a^2)$. This uses the omitted outer pair. The following three ordinary drops $D_j$ absorb one positive factor per sheet. At either shortened gap use its two actual endpoints in place of $j,j+1$.

| Signal | $D_j$ | $c$ | $B$ | $C$ |
|---|---|---:|---:|---:|
| Quadratic | $(j+1)^2-j^2$ | 1 | 2 | 0 |
| Runge | $(2j+1)/[(m^2+25j^2)(m^2+25(j+1)^2)]$ | 1 | 2 | 25 |
| Quartic | $(j+1)^4-j^4$ | 3 | 4 | 1 |

Here and below the Runge numerator on a shortened gap is the difference of the squared endpoints. We compare magnitudes after charging.

## Start the recurrence from both ends

Take $m\ge100$. Put $E_i=v_i-t_i d_i$ and $\delta_i=t_{i-1}(d_i-d_{i-1})$. We have $E_0=0$ and $E_i=\delta_i-E_{i-1}$. All $t_i$ and $d_i$ through $m-1$ are positive. Subtracting consecutive $d$'s and clearing positive denominators shows that $\delta_{i+1}-\delta_i$ has the sign of

$$
(m-2x)(A-x)+(4m-2)x,\qquad A=a^2-1,\quad x=i^2.
$$

The quadratic is positive at 1 and negative at $(m-2)^2$, where $A-x=3m-19/4$. Expanding at $m=100+h$ gives coefficients of one sign at each endpoint. By convexity once it is nonpositive it stays nonpositive through the right end. Thus $0<\delta_1<\delta_2$, followed by a single peak, possibly shared.

We also need $0<E_{m-1}<\delta_{m-1}$. To see what the far end costs, let $w$ be the central interpolation weight. The [central product](../../paper/which-ten.md#could-he-send-me-every-coefficient) gives
$$
w=(-1)^{m+1}\frac{\binom{4m}{2m}\binom{2m}m}{4^{2m}(2m-1)}.
$$
The weights before inserting the probe sum to one. Subtract the two outer weights and use $t_{m-1}=2/\binom{2m}m$. This gives
$$
\frac{v_{m-1}}{t_{m-1}}=
\frac{(2m-1)4^{2m}}{2\binom{4m}{2m}}-\frac{a^2}{m^2-a^2}.
$$

For $n\ge1$, $\sqrt{n+1}\le 4^n/\binom{2n}n\le 2\sqrt n$. Both bounds hold at $n=1$ and follow by squaring the ratio $(2n+2)/(2n+1)$ between consecutive values and comparing with $(n+2)/(n+1)$ and $(n+1)/n$. At $n=2m$ this puts the displayed response ratio strictly between $2m$ and $3m^{3/2}$, since $0<a^2/(m^2-a^2)<m$. Direct division gives $m-1<d_{m-1}<m$ and $d_{m-2}<m/2$. Thus
$$
\delta_{m-1}/t_{m-1}=(2m-1)(d_{m-1}-d_{m-2})
>(2m-1)(m/2-1)>3m^{3/2}.
$$
These inequalities prove the endpoint claim.

On the increasing part $E_1=\delta_1$ and $0<E_2<\delta_2$. The recurrence keeps $0<E_i<\delta_i$ up to the peak. On the decreasing part step backwards. From $0<E_i<\delta_i$ we obtain $0<E_{i-1}<\delta_i\le\delta_{i-1}$. Consequently, for every $0\le j\le m-2$,
$$
t_jd_j\le v_j < t_jd_{j+1}.
$$
The upper inequality uses $E_{j+1}>0$ even at $j=0$. Its strictness matters when a comparison of drops gives equality.

## What can one neighbour rule out?

The two shortened gaps lose to $m-3$. Each response magnitude is below $3m^{3/2}t_{m-1}$. Each drop is below $2D_{m-3}$ by comparing the derivatives of the powers, since $(m/(m-3))^3<2$. The Runge denominator only grows. At $m-3$ the response is at least $t_{m-3}=(m-1)(2m-1)t_{m-1}$, which is more than $6m^{3/2}t_{m-1}$.

For $1\le k\le m-2$ let $x=k^2$. At $2x\le cm-2C$ we have
$$
(m-k)D_k\ge(m+k)D_{k-1}.
$$
Indeed the signs of the differences after clearing positive factors in table order are the signs of
$$
m-2x,\qquad (m-2x)(m^2+25(x+1))-50x(2m-1),\qquad
(6x+1)m-4x(x+1).
$$
For Runge use $m-2x\ge50$ and $2x\le m$. For the quartic the last expression is $2x(3m-2x-2)+m$. The strict upper bound at $k-1$ and the lower bound at $k$ now prove a strict rise of the charge, even at $2k^2=m$ on the quadratic.

At $2x\ge cm+2B$ we claim
$$
(m-k)D_k d_{k+1}<(m+k)D_{k-1}d_{k-1}.
$$
For the quadratic this is precisely negativity of the increment polynomial above. For Runge the ratio of drops only decreases. For the quartic the corresponding sign is that of
$$
[(6x+1)m-4x(x+1)]\cdot(A-x)+8mx(x+1)-12x^2-2x.
$$
Divide by $x>0$ in the quadratic case and by $x^2$ in the quartic. Sufficient conditions respectively are
$$
(2-m/x)(A-x)>4m,\qquad (4-6m/x)(A-x)>8m.
$$
In the quartic the extra terms $(m-4x)(A-x)/x^2$ and $8m/x-12-2/x$ are negative in this range. Both left sides are concave in $x$, since the nonlinear term is a negative multiple of $1/x$. At the lower endpoints $x=(m+4)/2$ and $(3m+8)/2$ use $A-x>97m^2/100$ and the respective first factors $4/x,16/x$. At $x=(m-2)^2$ use $A-x>295m/100$ and $m/x<11/1000$. This proves the claim. Applying the strict upper bound at $k$ and the lower bound at $k-1$ proves a strict fall.

Thus **every** winning index satisfies
$$
2j^2 < cm+2B,\qquad 2(j+1)^2 > cm-2C.
$$
At $j=m-2$ the second inequality holds directly. The replay may stop at $\lfloor\sqrt{(3m+8)/2}\rfloor$ for all three sheets. For $m<100$ it reads every cut.

## Two prices for precision

**One bit.** For $m\ge100$ the first two sheets have $0\le u<1+4/m<8/7$. The quartic has $u<3+8/m<18/5$. If $j^2\le m$ then $2(j+1)^2\le 2m+4\sqrt m+2<3m-2$, impossible on the quartic. Thus $u>2$ there. For $5\le m<100$ the exact extremes are

| Signal | Minimum $u$ at $(m,j)$ | Maximum $u$ at $(m,j)$ |
|---|---|---|
| Quadratic | $1/3$ at $(6,1)$ | $8/7$ at $(7,2)$ |
| Runge | $0$ at $(5,0)$ | $50/79$ at $(79,5)$ |
| Quartic | $2$ at $(9,3)$ | $18/5$ at $(5,3)$ |

From five onwards the two ranges $[0,8/7]$ and $[2,18/5]$ therefore separate the sheets with targets one and three. At four both powers have $j=2$ and $u=2$. Only the current index and half-degree are available for this comparison. At three the values already distinguish the destinations. A retained diary on a fixed sheet can carry that answer past the collision at four. There is no claim about an observer reading the signal.

**A numerical allowance.** Let $m\ge4096$. The bounds give $j\ge1$ and $32j\le m$, since $32j>m$ would give $j>128$ and $2j^2>3m+8$. Put $b=4j+2+2C$. We have $|2j^2-cm|\le b$. For the first two sheets
$$
b^2\le 16j^2+416j+2704 < 8m+32+13m+2704 \le 26m.
$$
For the quartic $b^2=16j^2+32j+16<24m+64+m+16\le26m$. For every positive integer $r$, taking $m\ge\max(4096,26r^2)$ gives $rb\le m$ and hence $rj<m$ and $r|2j^2-cm|\le m$. We also have $r<j$, since $j\le r$ would give $m<2(r+1)^2+50$.

For $r=12$ the cutoff is 4096. Check all earlier half-degrees with integers. A failing winner at $m_0$, success for **all** winners from $m_0+1$ through 4095, and this proof from 4096 give the first safe date $m_0+1$. A different accuracy or schedule needs a fresh calculation.

## Scope and replay

The proof above uses the stated polynomial signals and the Runge function. It supplies no common date for arbitrary signals agreeing with a finite set of samples. On the [degree-fourteen family](../../paper/which-ten.md#it-must-go-down-all-the-way), even a nonzero sixth coefficient need not supply a uniform date. Fix any $m\ge4096$ on $G=1-t^4$. Its winners are all within a twelfth of three. The gap $g$ to the best score outside that interval is positive. Write $M$ for the largest absolute charge on the perturbation $D$ from that family. For $0<\epsilon<g/(2(1+M))$ small enough to retain strict decrease, every winner on $G-\epsilon D$ stays within a twelfth of three on this row. Yet its sixth coefficient is nonzero and it starts with a quadratic drop. The adversary may choose a different member of the family for each proposed date.

[Lean](../../clients/Client/ExactCuts.lean) starts at the normalized rational recurrence. It proves the single turn in the increments, the two-sided estimate given the endpoint, all three ordinary drop comparisons, strict neighbour comparisons, both bounds for every winner, the $26r^2$ timetable with floor 4096, the six stated tolerance checks and the implication certifying a last failure. The interpolation reduction, endpoint estimate and exclusion of the two shortened gaps are supplied by the argument above. The winners on the finite prefix come from Python. The Lean tolerance checks accept the displayed indices as inputs.

Run from the repository root.

~~~sh
lake build Client.ExactCuts
lake env leanchecker Client.ExactCuts
python3 -B experiments/twelfth.py
python3 -B -m unittest discover -s experiments -p test_twelfth.py -v
~~~

[The replay](../../experiments/twelfth.py) carries $t_j,v_j$ over an unreduced common denominator. Multiply that denominator by $(m+j)((2m-1)^2-4j^2)$ at each step. Twice the grid coordinates keep the half-step integral. Relative to the normalized signed charges, the three multipliers are $4m^2,1/(100m^2),16m^4$ in table order. All are positive. There is no floating point rounding or unevaluated series. [The tests](../../experiments/test_twelfth.py) compare signed charges to the earlier implementation through 125, read the full rows at all six boundary dates and retain both the actual tie at one and an artificial tie in which only one cut passes.

## Did the shorter search lose a winner?

For any cap $h\le m$ with $3m+8\le 2(h+1)^2$, the bounds above put every full-row winner at or before $h$. Conversely, a winner on the prefix beats or ties a full-row winner there and so wins globally. [The Lean proof `pruned`](../../clients/Client/ExactCuts.lean) checks both directions for $m\ge100$ given the endpoint estimate, ordinary row and two end exclusions. It allows an exact tie. At half-degree one the quadratic really does tie between zero and P.

[An independent replay](../../experiments/twelfth_audit.py) now takes every cut at half-degrees 1 through 4095. It uses no winner bounds. Run `python3 -B experiments/twelfth_audit.py` to compare the two lists including every tie. The [test](../../experiments/test_twelfth.py) also checks all the tolerance decisions directly with fractions. There are 8,390,655 positions per sheet including P. The three last failing half-degrees are unchanged.

* At one, use the two exact response magnitudes $1,1/3$ with the actual drops on $[0,1/2]$ and $[1/2,1]$.
* For each remaining row, start at $p_0=1$ and multiply by $(m-i+1)/(m+i)$ to enclose each $p_i=\binom{2m}{m+i}/\binom{2m}{m}$. Use integer endpoints in units of $2^{-128}$, rounding down at the left and up at the right. For $i<m$ accumulate $2(-1)^ip_i d_i$ starting from one. Take absolute values only after enclosing each signed sum. At P use $2p_m|d_m|$ directly.
* Multiply the resulting intervals by the positive drops. Use the same rescaling for the powers as in the first replay, and $m^2/25$ times the normalized charge for Runge. A cut can be discarded only if its upper endpoint is strictly below a lower endpoint already reached. If more than one cut survives, the check reports unresolved. The 128-bit fractional scale separates every winner on these remaining rows. At unit scale the test deliberately fails at 100.

Use unbounded signed integers for both replays, including the cross products. The [portability controls](../../experiments/test_exact_arithmetic.py) compare cut zero against P for Runge at five. All four inputs fit in signed 63-bit words. The exact products are $2828429604000000$ and $4861756219320000000$. Wrapping the latter to $-4361615817534775808$ would reverse the comparison. An implementation using fixed-width products would need a separate range proof or an exact fallback. The same controls require floor division for negative lower endpoints and Euclidean remainders for dial positions.

For [the two-sheet packet](../../clients/Client/Packet.lean), `check_iff` equates the Boolean test on any three supplied indices with the weight sum, both row lengths and totals, and strict maximality at each requested index. The [executable comparison](../../experiments/near_bridge.py) now exercises wrong indices, out-of-range calls and a second-sheet winner other than nine. Run `python3 -B experiments/near_bridge.py` after `lake build Client`. This also compares the [string and pin decisions](../../clients/Client/ExactString.lean) with their [rational replay](../../experiments/exact_string.py). Keeping all winners at a tie and selecting the earlier of two equally close even strips are separate rules.
