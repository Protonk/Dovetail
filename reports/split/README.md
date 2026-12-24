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

Use six doublings, natural logs with 64 leading bits and 18 terms of the atanh series with geometric remainder. Add $\pm K/(6\cdot4^6)$ for the remaining doublings, round out to $10^{-12}$ before polarization and to millionths for display. The height theorem [STEIN@10] and the analytic estimates are external. For the latter retain the [degree 31 disc error and tails](../../notes/disc.md#error-of-the-polynomial) and [960-node strip tails](../machine/arithmetic.md). Both boxes are exhaustive up to negation. We reuse the earlier integrals. The choice depends on coordinates and a finite list. It uses no averaging assumption, BSD or GRH and makes no claim for all curves.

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

## What does matching cost?

Take coordinates in a free lattice and a positive definite height pairing. Write $A(P,Q)$ for the nonnegative area on the origin-divisor ruler. Let $W$ be its least positive value, attained. With the full limiting height the area of any pair doubles. For $S=P+Q$, $T=P-Q$ the basis change has determinant $-2$, so the full area of the replies is $B=4A(P,Q)$.

| Which independent columns may I send? | Smallest full area | Attaining columns on Stein |
|---|---|---|
| Any two | $2W$ | $Q_1,Q_2$ |
| They must agree modulo doubles | $4W$ | $Q_1+Q_2,Q_1-Q_2$ |

Here $Q_1=(6,-1)$ and $Q_2=(4,3)$. To check the second line, every matching pair of columns admits the two integer halves, coordinate by coordinate. Its positive area gives positive area for the original pair, so $B\ge4W$. Conversely the two diagonals of any minimizer work. [Rocq](../../Dovetail/TwoReadings.v#L140) and [Lean](../../clients/Client/Join.lean#L69) prove both budget equivalences for any allowance, given attainment and the area law. The numerical [minimum on Stein](../scale/points.md) is external. Every allowance in $[2W,4W)$ distinguishes the two requests. The [earlier illustration](https://github.com/Protonk/Dovetail/blob/cc2c59a/reports/split/README.md#what-does-matching-cost) chose one after seeing the minimum. The [paid receipt](../counter/README.md) now removes that choice and the need for the minimum.

In the [earlier lattice](../scale/points.md#how-much-of-the-group-did-we-have) the two diagonal columns give different answers to the membership test modulo three. One belongs and one does not. Their agreement modulo doubles is precisely what makes the joint bill possible.

## Reading the print

The [three local clients](../../paper/README.md#two-readings) can be checked independently. Each imports just the common [lattice and ruler definitions](../../Dovetail/TwoReadings.lean) with the existing bilinear-form library. The [reader](../../experiments/printed.py) finds each [registered formula](../../experiments/printed.txt) exactly once by its mathematical tokens within its manuscript. The registry gives each formula its own proof name. A change in page layout moves the source location in the generated file. A mathematical change needs a new review. It translates single-letter binders, implicit multiplication, integer gcd, squares, absolute values, comparisons and logical connectives to Lean. Scope ends at the enclosing parenthesis. Automatic implicit parameters are disabled. Numerals need a specified scalar type, and consecutive numerals require a multiplication sign. Subscripts on the dated quantities are significant. For the real formulas we require the identity or implication over **every** linearly ordered commutative ring, using a decidable comparison for the absolute value. We do not run a comparison algorithm on a real zero.

The reader supplies a type for each proof term. A second, independently authored declaration must have that type. The [controls](../../experiments/test_printed.py) change the sign, remove the minor or a nonnegativity condition, alter the group test, halve the curvature, change an inclusive boundary, misprice the bill, lose a ruler, erase a stride condition, interchange the corrections, alter a divisor, close the price gap or reverse the shear. For each registered display the tests separately feed a changed goal to Lean and require the error to belong to the intended line and proof. Invalid notation and unregistered changes to a required expression fail in the reader. The Friday table has a separate check against its actual entries. The [Rocq audit](../../scripts/connections) compares each named footnote with its paragraph, proposition, guide and destinations. The agreement of this restricted notation with its mathematical reading, the prose and the arithmetic inputs still require review.

~~~sh
python3 -B experiments/printed.py --show how-deep
python3 -B experiments/printed.py
python3 -B -m unittest discover -s experiments -p 'test_printed.py'
./scripts/check.sh
~~~

The [joint Lean proof](../../clients/Client/Join.lean#L11) takes two columns agreeing modulo doubles with a nonzero minor. It recovers independent $P,Q$. The caller supplies the symmetric matrix entries on those very vectors, the nonnegative areas with the specified squares and the three gap readings. Put $l=K+x$, $m=K$, $r=K+x$ and $b=l-2m+r$. Then for any $C$,
$$
  A(P,Q)\le C|x|\quad\Longleftrightarrow\quad B\le 2C|b|.
$$
[Rocq](../../clients/Split.v) takes the whole quadratic instead. Neither proof asserts either inequality. In particular, checking this equivalence for an independent pair found by deleting a repeated point cannot give that selection any evidence of a split.

## Two strips

For a bill $A$ measured on the original points, both points must move. At integer marks $t$ measure the nonnegative area of $tP,tQ$. Each Gram entry scales by $t^2$, the determinant by $t^4$ and the area by $t^2$. Moving just $Q$ would give $|t|A$. The analytic strip is the fifth gap after the two prior agreements. Its coefficient is $x$ under the central vanishing and normalization above.

With arbitrary affine terms and centres, let $b=2h^2x$ and $d=2k^2A$ be the second differences at nonzero strides $h,k$. Equal stride magnitudes give $A\le C|x|$ iff $d\le C|b|$. A known ratio suffices for the corrected comparison $h^2d\le Ck^2|b|$. With neither, the two triple readings $(4,0,4)$ can stand for equality or a failed purchase at rate one. See the [two tests in Lean](../../clients/Client/Fifth.lean), [Rocq](../../Dovetail/TwoReadings.v#L242) and [controls](../../experiments/test_counter_bill.py).

For full-height diagonals replace the leading bill coefficient by $B=4A$. With equal stride magnitudes compare the new bill difference with $4C|b|$. [Lean](../../clients/Client/Join.lean#L49) recovers the two independent vectors before applying the comparison. [Rocq](../../clients/Split.v) starts with their Gram entries. Both use exact readings. For enclosures a comparison that straddles equality remains unresolved. This measurement presupposes a pair. It gives no source for the pair and no new analytic estimate.

## What the minor protects

To see what the minor protects, keep the parity agreement and give the first column twice. Try this after building the clients.

~~~sh
lake env lean --stdin <<'LEAN'
import Client.Join
open Dovetail.TwoReadings
example {ι : Type} (s p q : Vector ι) (h : Recovers s s p q) : ¬ Independent p q := by
  intro independent
  have rel : ∀ i, 0 * p i + 1 * q i = 0 := by
    intro i
    have := h i
    omega
  have := independent 0 1 rel
  omega
LEAN
~~~

The [integer replay](../../experiments/test_active_rows.py) repeats both signs in both sets of units. Replace magnitude by twice magnitude and the minimum area by four times the minimum. This latter entry now ranges over compatible replies. For any row, double its magnitude coefficient, keep its area coefficient and quadruple the other coefficients. The whole reading is multiplied by four. Rows 2–5, 10–11 and 14–15 still attain equality at the transformed direction. The original hypothetical comparison becomes a row with coefficients $-2,1$ on the new magnitude and area. Trying $-1,1$ rejects the equality example $(2,4)$.

The open step is an arithmetic reason that an actual split would furnish an independent pair within the allowance. On this particular equation, given the already established bounds, merely postulating such a pair on the nonzero branch would already be equivalent to vanishing. A construction has to explain the price.
