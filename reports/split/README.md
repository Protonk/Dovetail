# Can a split pair choose two directions?

22 December 2026 · [Rule fixed before selection](before.md) · [First run, including the lists](first.txt) · [Program](../../experiments/split.py) · [Controls](../../experiments/test_split.py)

Keep the full factors and positive sign. Use $g(z)=(2\pi/\sqrt N)^{-z}\Gamma(1+z)L(E,1+z)$ at the known central zero, $x=g''(0)/4=L''(E,1)/4$. Remove two central copies from the four zeros in $|z|<7/5$. The sum of those remaining is zero and the product is $u=-\zeta^2$ for the residual pair $\pm\zeta$. Conjugation fixes the product. Assigning a rational point to each root compatibly with conjugation would give **the same point** for a nonreal conjugate pair. Respecting negation instead gives dependent points on either branch.

Use the sum and product as two requests to the same list. For $y^2+xy=x^3+a x^2+b x+c$ list the abscissas $r/d^2$ with $|r|,d^2\le100$, $d>0$, $\gcd(r,d)=1$. Keep $2y+x\ge0$. For each request pick the nearest abscissa, breaking ties to the left. The region giving any one answer runs from the preceding midpoint (excluded) to the next (included). Check both endpoints of the closed enclosure. Keep a collision on file before repeating with the first abscissa deleted from the second list. Erasure sets just the product to zero, retaining the list and the original price.

## First, a split we can see

At 53771 take $(a,b,c)=(0,-30,41)$. The [disc](../../notes/disc.md) gives $1.23^2<u<1.24^2$. The [strip](../../notes/strip.md) gives $2.9996<x<2.9997$. There are seven candidates. The sum selects $P=(1,3)$. The product selects
$$
Q=(31/25,231/125),\qquad 28/25<u\le1279/450
$$
where the interval is the whole region for $Q$. In the origin-divisor convention the squared height area satisfies
$$
 1.152090\le D(P,Q)\le1.161690<x^2.
$$
Independence and the trial price both pass. Erase the product and both readings select $P$. **Delete $P$ first** and the region for $Q$ extends to $-148/225$ on the left. Now both the real split and the erased record pass with the very same pair. The second procedure can appear to succeed without ever seeing evidence of separation.

## Then Stein

Take $(-1,-79,289)$ at 234446. Of 42 candidates the first choice $(0,17)$ wins throughout $(-65/162,3/25]$. This contains the entire [disc enclosure](../../notes/disc.md), including zero. Removing this choice gives $(6/25,2039/125)$ throughout $(-1139/4050,31/50]$. The displacement of the abscissas happens to be $6/25$ on **both** equations. Here $1.560034\le D\le1.571216$. The independent pair exceeds the entire [price interval](../scale/rings.md), $-3655355748\le10^{280}x\le3655355747$. So would any independent pair by the [minimum](../scale/points.md). This fails the numerical comparison even without deciding whether the branch on which we wanted it occurs.

**Can a larger box repair the collision?** Suppose $x\ne0$. On this equation the [quartic estimate](../scale/orbits.md) gives $4|u|<|x|<4\cdot10^{-271}$. Any different winner in any larger box must beat or tie zero, so
$$
 0<1/d^2\le |r/d^2|\le 2|u|<2\cdot10^{-271}.
$$
Hence $d^2>5\cdot10^{270}$. By the [height bound](../scale/points.md#start-with-a-finite-box) its squared length exceeds $\tfrac12\log(5\cdot10^{270})-17/6>300$. The collision persists for an enormous range of boxes. This gives no new lower bound on **area**. Replacing $Q$ by $Q+nP$ can make length arbitrarily large at the very same area. What would distinguish the classes modulo the first direction?

## What is certified

The square test is $(d^3(2y+x))^2=4r^3+(1+4a)r^2d^2+4brd^4+4cd^6$. Use the [duplication proof](../third-direction/calculation.md#a-bound-valid-at-every-step) on each model. For $t=1+4a$ the two coefficient rows in descending powers are $(1,0,-2b,-8c,b^2-tc)$ and $(0,4,t,4b,4c)$. The [Bézout calculation](../../experiments/gram_height.py) verifies integral combinations for $R r^7,R v^7$ with $v=d^2$. Cancellation divides $R$. The largest absolute row sum of these combinations and the original quartics is at most $e^K$. Thus the logarithmic duplication error is at most $K$ in either direction. The first run records $(R,K)=(914107,20),(468892,24)$ respectively.

Use six doublings, natural logs with 64 leading bits and 18 terms of the atanh series with geometric remainder. Add $\pm K/(6\cdot4^6)$ for the remaining doublings, round out to $10^{-12}$ before polarization and to millionths for display. The height theorem [STEIN@10] and the analytic estimates are external. For the latter retain the [degree 31 disc error and tails](../../notes/disc.md#error-of-the-polynomial) and [960-node strip tails](../machine/arithmetic.md). No new integration, omitted candidates within either box, averaging assumption, BSD or GRH. The experimental rule depends on coordinates and a finite list. It makes no claim for all curves.

Run from the root.

~~~sh
python3 -B experiments/split.py
python3 -B -m unittest discover -s experiments -p 'test_split.py'
~~~

## One table in two kernels

For a finite list of integer rows, pad missing coordinates with zero. An exclusion is one nonnegative integer weight per row whose sum of weighted rows lies strictly on the positive first axis. A survivor has positive first coordinate and nonpositive dot product with each row. At one common feasible vector $z$ with first coordinate zero, mark equality rows.

* [Rocq](../../Dovetail/ActiveRows.v) proves the criterion using the alternative between exclusion and survival.
* [Lean](../../Dovetail/ActiveRows.lean) evaluates an exclusion at $z$. A sum of nonpositive terms is zero, so strict rows have weight zero. Drop their weights or insert zeros at those positions. Equality of the two weighted sums tested on every integer vector handles different trailing lengths.
* Both lift a survivor $v$ on the marked rows to $v+kz$, taking $k$ to be the largest positive violation or zero. An unmarked row gains at least one unit per copy. On the [small table](../../clients/Client/ActiveRows.lean), $[1,1]$ fails with $z=[0,2,1]$ because the first row is tight. With $[0,3,2]$ both rows are strict and the missing coordinate appears during the lift.

The [common replay](../../experiments/test_active_rows.py) prints the very same integer lists into two scratch clients. Each kernel checks the direction, the exact marked subtable, the lifted vector and an exclusion **on a separate table** adding $W\le |x|$ to the [existing comparisons](../scale/README.md#put-everything-on-the-same-table) on each nonzero branch. Here $W$ is the minimum over all independent pairs. The price would imply this extra row. It is unavailable. The kernels neither import one another's proofs nor establish the interpretation of the rows.

~~~sh
python3 -B -m unittest discover -s experiments -p 'test_active_rows.py'
~~~
