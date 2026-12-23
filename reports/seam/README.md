# Who gets through the seam?

[Take the card](card.md) · [Four entrances](../../paper/README.md#who-gets-through-the-seam) · [Before the run](before.md) · [All the readings](first.txt)

I hired the attendant who requires slack. The other one would have signed at 24. The whole diary of exact fractions could have been issued by either attendant. One first receipt settles the hire.

## What does one edge cost?

Count visit one at $x$ and visit $j+1$ at $\{x+jz\}$, in turns. The vane ends just before zero. It has length $e$. Give one attendant $[1-e,1)$ and the other $(1-e,1)$. Carry on taking readings after the first yes. Two different questions are available each evening. Did the reading pass today? Has any reading passed yet?

Take integers $a,b>0$ and $p,r$ with $ar-bp=1$. Require $0<d=r-bz<e=az-p<1$. Set $N=a+b$. These are sufficient local conditions on neighbouring fractions. Neither infinite continued fractions nor a hypothesis that $z$ is irrational is needed here.

Quantity | Edge accepted | Interior required
---|---|---
First visit by which every real start has passed | $N$ | $N+b$
First visit for the name $x=-iz$ modulo one, $a\le i<N$ | $i-a+1$ | $i+b+1$
Number still waiting after $N\le n\le N+b$ visits | 0 | $N+b-n$
Missed length after $N-1$ visits | $d$ | $d$
Missed length after $N$ visits | 0 | 0

These $b$ names are all the starts with different first dates. Their first receipts on the left are distinct, so the names cannot coincide. The extra cost to the builder is $b$ floors. Each of those travellers pays $N$ visits. The fraction of the circle accepted by either rule is identical at **every** finite horizon. The possible disagreements up to then are contained in finitely many translates of the edge.

Walk through the marks $0,z,\ldots,(N-1)z$ by adding $a$ to the index modulo $N$. Coprimality visits every mark. The positive increments consist of $b$ copies of $e$ and $a$ of $d$. They sum to a turn. Omitting the final mark joins an $e$ to a $d$. At $N$ each long gap fits the open vane exactly. Mark $N+k$ splits the gap from mark $k$ to mark $k+a$ into $e-d$ and $d$ for $0\le k<b$. The extra marks enter the gaps in a definite order. This is an elementary proof of the length and counting assertions.

The strict comparison $d<e$ matters. Set $z=9/31$ with the same neighbours $2/7,7/24$. Now $d=e=1/31$. The marks form the regular 31-gon and $31z=9$. After one period both measurements give full length. The open vane misses every start on the grid forever. It can never certify completion. An arbitrarily small increase in $z$ within our hypotheses restores the exact 55-visit deadline.

The [Rocq argument](../../Dovetail/Seam.v) takes another route. It selects a least phase for the upper bound and excludes earlier receipts by the determinant. [At every horizon](../../Dovetail/Connections.md#seam_difference) the two cumulative verdicts differ exactly at the indicated names with $i-a<n\le i+b$. Already served customers can still get different daily readings. For example, compare the point at $-31z$ and the following open cell in the diary.

## Why the exact setting matters

For [the halving reports](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/there-and-back-again/THERE-AND-BACK-AGAIN.md#L671-L690) use $z=2-1/\log_2(3/2)$, $(a,p)=(7,2)$ and $(b,r)=(24,7)$. See [SEAMBOOK@33], printed pp.32–33, PDF 32–33. In the book a fixed opening remains in the same shaded gap from report 7 through report 30. Here that gap stays fixed while a moving opening visits it. One observation here includes the initial placement. It does not count a multiplication, a call, or one of Dido's additional reports.

Keep the setting $e=7z-2$ fixed. For any $0<t<d$, **every** exceptional name has the following neighbours. The last column gives the example on the card.

Start | First receipts in the two offices | For $i=30$
---|---|---
$-iz-t$ | $i+1,\ i+1$ | 31, 31
$-iz$ | $i-a+1,\ i+b+1$ | 24, 55
$-iz+t$ | $i-a+1,\ i-a+1$ | 24, 24

I first expected the backward error to leave a wait until 55. A [control](../../experiments/test_seam.py) at a rational step inside the bracket caught the mistake. The zero at index $i$ wraps through the seam. The neighbouring gaps on either side are at least $d$, so no other mark gets in first. The general proof is `seam_nearby`. One-sided limits of the strict first date can both be earlier than the value at the point. An exact rule for the edge and a certified interval for the dial can still leave the date unresolved.

There is a forward witness to the cost of replacing the step. At the book's step $3^{94}<2^{149}$ gives $0<t=16-55z$ and $31z>9$ gives $t<d$. Thus $25z=-30z-t$ modulo one and the first receipt is 31 with either rule. No positive forward multiple can ever hit a disputed edge, since $(k+j+7)z$ cannot be an integer. In particular the worst forward wait for either rule is exactly 31. Change the step to $16/55$ **and recalibrate** $e$. The identical forward instruction $k=25$ now gives the exact middle row. The two deadlines over the whole circle survive this replacement.

## What did the instrument supply?

On the sixteen-place lantern use the developed altitude line from the bottom. The instrument puts a pin at the exact continuous distance $10-e-\{x+jz\}$. It supplies the rotation, the scale and the width in advance. It can address a negative multiple of the step. The string supplies just the comparison. At most nine means contact, strictly less than nine means slack. Ninety-six strips give more than ten units on the paper. The bound on the radial displacement from §17 and the rise through 96 strips put every lifted chord below one on the fold. A lift destroys this test of the attendant. The mathematical instrument makes no promise about the precision of a piece of hardware.

The author may withhold the contract and give out only cumulative fractions. At 31 the **value** one is exact. The first universal guarantee from the two possible contracts is at 55. Reveal the contract on evening 60 and the reader can date completion to 31 or 55. A single named receipt can identify the attendant sooner. An observed receipt presupposes an honest record. The proof checks which receipts the rules permit.

## Three ways to use an average

* Supply a known finite partition into half-open cells of width at least $h>0$ on which the cumulative verdict is constant, including the assigned ends. A certified missed width below $h$ rules out a missed cell. Equality permits one. A missed singleton defeats even a perfect area reading. The [finite sum proof](../../Dovetail/Connections.md#seam_finite) takes the partition data as input.
* For an irrational circle rotation apply Denjoy–Koksma to the indicator with its actual point values, invariant probability given by normalized length, variation $V$ and width $w$. At a convergent denominator $q$ the count differs from $qw$ by at most $V$ at **every** start. See Herman, theorem 3.1 [SEAMDK@70], printed p.73. For one arc take $V=2$. The first convergent denominator with $qe>2$ is 179. Indeed $3^{359}>2^{569}$ and $3^{306}<2^{485}$ put $z$ strictly between $61/210$ and $52/179$. This is the interval of the continued fraction prefix $[0;3,2,3,1,5]$, with denominators $1,3,7,24,31,179$. Thus one variation budget serves both carpenters, well after the two actual deadlines.
* For each mesh of the flat square torus colour closed squares independently with probability $p$. At each fixed time $T>0$, the infimum of the coloured time fraction over all unit speed straight rays converges in probability to $p$ as the mesh shrinks. See Humbert, Privat and Trélat, theorem 2 [SEAMHPT@7], printed pp.435–436, PDF 6–7. The probability is over boards. Erase all grid lines on any one board. The area stays fixed and a ray on a joint sees no colour. Two opposite squares in a two-by-two board already show how one particular ray can lose a full time fraction.

The last two theorems are external. No distribution of travellers, mixing assumption or assertion about heat transfer enters the finite dates.

## Replay

~~~sh
python3 -B experiments/seam.py
python3 -B -m unittest discover -s experiments -p 'test_seam.py'
./scripts/connections
lake build Client.SeamJoin
python3 -B experiments/printed.py
./scripts/check.sh
~~~

The [arrangement](../../experiments/seam.py) uses the bit length of $3^{100000}$ to bound $z$ strictly between $531/1828$ and $16994/58497$. Each pair $(n,k)$ denotes $nz+k$ in turns. A sign or floor unresolved by the two ends stops the calculation. Equality is structural. No series tail is dropped. Floats place ink only.

At horizon 55, zero crossings have cut indices 0 through 54, edge crossings 7 through 61. Sort the 62 distinct phases $-iz$ and keep every point and every following open interval. At zero the value and its clockwise neighbour both fall short. At $1-e$ the point is taut and its clockwise neighbour slack. No coordinate changes state inside a cell. In [the first run](first.txt) a dot means short, `=` taut and `+` slack. Counts of unvisited cuts always use this fixed refinement, even at early horizons where whole arcs remain. No sign was unresolved.

[Rocq](../../Dovetail/Seam.v) uses the ordinary real library audit for the rotation and takes the order and power laws of a logarithm as explicit hypotheses. The separate [natural logarithm client](../../clients/SeamLog.v) discharges them with Stdlib. Only this instantiation uses the additional classical assumptions `Classical_Prop.classic` and `ClassicalDedekindReals.sig_not_dec`. The [audit](../../scripts/connections) reports it separately. [Lean](../../clients/Client/SeamJoin.lean) checks the four sets of printed formulas and joins them for a normalized table of 55 readings obeying two local displacement rules. It proves both upper bounds. Sharpness, the full classification and the tolerance theorem are in Rocq. Neither kernel certifies equivalence of English prose or the imported analytic results.
