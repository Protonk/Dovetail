# Two tallies and a fixed table

[Rocq proofs](../../Dovetail/Tallies.v) · [Finite calculations](../../experiments/tallies.py) · [Controls](../../experiments/test_tallies.py) · [Recorded output](first.txt)

## What a complete pass can establish

Give a clerk the surviving record of each of a finite list of histories.
The clerk must return an earlier answer. If the record takes $r$ values
and the answers are all distinct, a fixed reply per record can be right
at most $r$ times in one complete pass. Choosing one representative of
each record attains the bound. For repeated answers, take the largest
number of occurrences of a single answer within each record and add
those numbers. This is an exact count. Interpreting it as a probability
after division by the number of histories requires equal sampling weights.
The examples in [Which Ten?](../../paper/which-ten.md#he-has-given-it-back-six-times)
and [When May I Stop?](../../paper/when-may-i-stop.md#correct-reproduction-without-recovery)
separate the ability to recover an answer from a successful return.

To audit the clerk's actual replies, give every history the same $D>0$
numbered tickets. For each history $i$ and ticket $j$ the table returns
$Y_{ij}$ using only the surviving record and $j$. A supervisor knows the
truth $T_i$ and assigns distinct positive integer weights $w_t$ to all
possible labels, including wrong replies. The supervisor runs each ticket
once, then repeats **the entire set** for history $i$ exactly $w_{T_i}$
times. The clerk must use one fixed table. This excludes access to the
pass, the repetition count and any memory that could alter a reply.

In each column $t$, record returns less truths, giving $e_t$ and $f_t$ in
the two books respectively. Write $a_{it}$ for the number of tickets
returning $t$ on history $i$. Thus

$$
e_t=\sum_i(a_{it}-D\,1_{T_i=t}),\qquad
f_t=\sum_i w_{T_i}(a_{it}-D\,1_{T_i=t}).
$$

The [replay](../../experiments/tallies.py) updates both columns on each trial, then keeps them together with the weights in one immutable record. A Boolean mark and an integer label have different types even when a programming language equates them. The supervisor can discard the pairings. Each ticket with truth $x$
and return $y$ contributes $w_y^2-w_x^2$ to the first weighted sum
and $-2w_x(w_y-w_x)$ to the second. Hence

$$
\sum_t (w_t^2 e_t-2w_t f_t)
=\sum_{i,t} a_{it}(w_{T_i}-w_t)^2.
$$

Every summand on the right is nonnegative. A zero score is equivalent
to every ticket being correct, hence also to both books balancing in
every column. With weights 1 and 2 the score counts errors exactly. For
larger alphabets and minimum weight separation $d>0$, the number of
errors is at most the score divided by $d^2$. Equal weights on two
labels would make exchanging them invisible.

For a finite file with decidable equality of records, a table passing
both books exists precisely when each record has one target. A passing
table gives that target on any fixed ticket. Conversely the first row
with that record supplies the answer, as in [Replay.v](../../Dovetail/Replay.v).
The audit says nothing about an omitted history, an unused backup or a
later change of policy. Both books are needed for the score. If the
first pass was already correct, its date can precede the date the
supervisor receives the second tally.

**Changing the table defeats the test.** Give truths 1 and 2 the same
record. Use six tickets per history. In the first pass send three of
each answer. In the second send two ones and four twos, irrespective of
truth. The first book balances at $(6,6)$ and the second at $(6,12)$.
Both rules make six errors per unweighted pass. Each would fail the
other test.

**A binary target can sometimes count every wrong original.** On the
circle, each surviving pair $(0,1)$ and $(53,54)$ contains one even
and one odd position. Return both compatible positions once per history.
The four parity errors in eight trials are exactly the four wrong
positions. In the two columns of *Which Ten?*, use the mark
$1\le k\le5$ on steps numbered 0 through 9. On day two send both
compatible steps, repeating the singletons twice. Every pair has
opposite marks. The two audits count eight and ten errors respectively
in twenty trials each. On day three all ten steps share one record.
Exhausting all ten replies for each step gives fifty wrong marks but
ninety wrong steps. The mark ceases to distinguish every possible error
as soon as two compatible steps can agree on it.

**Four files.** In [Other End §36](../../paper/start-at-the-other-end.md#36-could-you-do-it-again)
use all four pairs $u,v\in\{1,2\}$. The target is $12v$ and the
proposed return is $12u$. Give the two possible labels weights 1 and 2
in increasing order. The ordinary totals are $(2,2)$ on both sides.
Weighted truths are $(2,4)$ and weighted returns $(3,3)$. Thus
$e=(0,0)$ and $f=(1,-1)$, giving exactly two errors.

**Which entry sets the number of copies?** For binary labels let $a$ denote changes up and $b$ changes down. The original excess of returned ones is $s=b-a$. Copy the whole trial by its true label and the new excess $t=2b-a$ gives $2t-3s=a+b$. Copy it by its reply instead and $t=b-2a$ gives $3s-2t=a+b$. Copying the two columns separately just weights each original histogram. Swapping two opposite replies can then preserve both counts and introduce two mistakes.

**Twenty station trials.** In [String §18](../../paper/lift-the-string.md#six-strips-from-the-station)
run both tickets $82\pm|q-82|$ at each pin $q=88-12j$, $-4\le j\le5$.
Each pin appears twice as a return. Weights $1+(q-28)/12$ give squared
loss 330. To count errors, mark just the side $q>82$ with weight 2
and its complement with weight 1. Below and above 82 the second counts are $(10,20)$ for the originals and $(15,15)$ for the returns. The score is ten. This also counts
wrong pins because the two compatible pins for each count lie on
opposite sides. Arbitrary replies would require checking that premise.

In [Tallies.v](../../Dovetail/Tallies.v) the labels themselves are the
integer weights. The list of keys must contain every truth and return
exactly once as a key. Trials may repeat. The declarations
`tally_identity`, `tally_zero_iff`, `tally_pass_iff` and `tally_binary`
prove the finite identities and equivalences.
`tally_binary_exact` proves that the binary score counts all original
errors precisely when equal marks imply equal originals on each tested
pair. To claim this for every compatible reply one must cover all
compatible pairs or prove the implication separately.
`tally_table_iff` specializes to the product of the supplied histories
and tickets. The proofs use no assumptions about random draws.

## The cost of one pooled account

In [How Deep? §43](../../paper/how-deep.md#one-account-for-the-two-evenings)
start with equally many histories of each old colour, white, grey and
black. White always gives AB, black always gives A. Let $p$ of the grey
histories give AB, with $0\le p\le1$. The schedules for white and black
can be arbitrary. A clerk sees the verdict and a ticket. The receipt
that could distinguish the two endings is hidden.

Write $(a,b,c)$ for the fractions of white, grey and black tickets on
AB, and $(x,y,z)$ on A. Each row has nonnegative entries summing to
one. Write $\alpha=1+p$, $\beta=2-p$. Each output column $(u,v)$
reproduces its old fraction precisely when $\alpha u+\beta v=1$.
The fraction of all tickets matching their original is

$$
J=\frac{a+pb+(1-p)y+z}{3}.
$$

Use the row sums to write $3J=1+(1-p)(a-x)+p(z-c)$. The white and black
checks give $\alpha(a-x)=1-3x$ and $\beta(z-c)=1-3c$. Substitution gives

$$
J=\frac59+\frac{2(2p-1)^2}{9\alpha\beta}
  -\frac{(1-p)x}{\alpha}-\frac{pc}{\beta}.
$$

The last two terms can only decrease the match fraction. The rows
$(1,p,0)/\alpha$ and $(0,1-p,1)/\beta$ pass every check and attain the
upper bound. Thus the **best** match fraction is smallest at $p=1/2$.
For rational $p$ take a common denominator for the two rows as the
number of tickets per history. Finite histories must also realize the
chosen grey fraction. At $p=1/4$ one can take four histories per
colour and 35 tickets per history. The rows are $(28,7,0)$ and
$(0,15,20)$, giving 244 matches out of 420.

Two pooled checks with different grey fractions $p,q$ force the same
fixed rows to be uniform. Subtraction gives $(p-q)(u-v)=0$, hence
$u=v=1/3$ for each colour. This costs a second verified composition
and the unchanged table. At equal mixtures the original six-ticket
rows $(4,2,0)$ and $(0,2,4)$ still pass twice at $p=q=1/2$ with
20 matches in 36 trials.

If each output fraction is within $\varepsilon$ of $1/3$, subtraction
instead gives $|p-q|\,|u-v|\le6\varepsilon$. The constant is attained
by the white column of those six-ticket rows tested at $1/4$ and $3/4$.
The two output fractions differ from $1/3$ by $1/18$ in opposite
directions. The bound deteriorates as the two compositions approach
one another.

`tally_mixture_price`, `tally_mixture_upper`, `tally_mixture_attains`,
`tally_mixture_floor`, `tally_two_mixtures` and `tally_mixture_error`
in [Tallies.v](../../Dovetail/Tallies.v) prove these statements for
real fractions. The finite controls compare all 784 six-ticket tables
to the [two actual endings](../again/README.md#who-knows-which-partition-to-use)
and realize the optimum for every grey fraction of denominator at most 24.

## Equal areas and distinct worst journeys

On the unit square torus divide each side into four equal parts. Wet
twelve **closed** cells and take a straight trip of length $T=1/2$ at
unit speed. The observable is the fraction of travel time in the wet
set. The infimum ranges over all starting points and directions.

If the four remaining cells form one row, a horizontal trip through its
middle can stay dry. Instead leave out the four cells with both indices
even, counting from zero. Every grid line is wet. The dry set in the
lifted plane consists of disjoint open squares of side $1/4$, separated
by at least $1/4$ even across the boundary of the fundamental square.
Trips meeting two distinct dry squares must spend at least $1/4$ wet
between consecutive dry visits. Such a trip is dry for at most $1/4$.
In a single square the dry length is at most its diameter $\sqrt2/4$.
A diagonal starting at the origin attains this length, with the rest
of the trip in the next wet cell. Endpoints do not change elapsed time.
The minimum wet fraction is therefore exactly $1-\sqrt2/2$.

Erase the grid lines. Both areas are unchanged, but now the second
board also allows a completely dry trip along a seam. The finite tests
check the cell separation and the two diagonal pieces by rational
comparisons. The proof above supplies the bound over all directions.

## A deterministic family controlling every straight ray

The random-board theorem cited in [Other End §37](../../paper/start-at-the-other-end.md#what-comes-with-the-measurement)
concerns the frequency of a guarantee across boards. For a prescribed
board the following construction gives a certificate directly. Fix
$0\le p\le1$, an integer $m>0$ and a travel time $T>0$. Put

$$
F(x,y)=\operatorname{dist}(x,\mathbb Z)^2+
       \operatorname{dist}(y,\mathbb Z)^2.
$$

Wet every closed cell of side $m^{-3}$ meeting the set where $m^2F$
modulo one belongs to $[0,p]$. For every unit-speed straight ray of
length $T$, its wet fraction $W$ satisfies

$$
|W-p|\le\frac{4+3\sqrt2+9/T}{m}.
$$

**Passing to cells.** Distance to the integers is 1-Lipschitz and
bounded by $1/2$, so its square is also 1-Lipschitz. Thus $F$ is
$\sqrt2$-Lipschitz. The phase $m^2F$ varies by at most $2/m$ on a cell.
The board contains the prescribed phase set and lies within the set for
the arc widened by $2/m$ at both ends, taking the entire circle if
necessary. The increase of arc length is at most $4/m$.

**Uniform estimate for an arc.** Lift the ray to the plane with
velocity $(v_1,v_2)$. Cut at half-integer crossings of either coordinate.
A coordinate constant on a seam uses either nearest integer throughout.
There are at most $3+(|v_1|+|v_2|)T\le3+\sqrt2 T$ pieces. On each,
nearest integers can be held fixed, so $F=(t-a)^2+b$ for constants
$a,b$. The leading coefficient is one because speed is one.

Let $g(u)$ be the periodic indicator of a circular arc less its length.
Its integral over every full period vanishes. An integral of $g$ between
any two arguments consequently has magnitude at most one. The portion
$|t-a|\le1/m$ costs at most $2/m$ in the integral of $g(m^2F)$.
On either remaining tail use $u=m^2F$, reversing the limits if needed.
The absolute inverse derivative $w=1/(2m^2|t-a|)$ decreases as $u$
increases and is at most $1/(2m)$. Taking the primitive $G$ of $g$
from the lower endpoint $l$ of this tail in phase, integration by parts gives

$$
\left|\int_l^r g(u)w(u)\,du\right|
\le w(r)+\int_l^r |w'(u)|\,du=w(l)\le\frac1{2m}.
$$

This gives $3/m$ per piece for either arc. Divide the sum by $T$,
then add the allowance for passing to cells. The estimate covers rays
selected after the board is known. Integrating horizontal trips of
length one over their starting heights gives convergence of the areas
as well. No convergence rate uniform down to $T=0$ follows. For
example, a sufficiently short trip inside a wet cell is entirely wet.

**Exact finite construction.** For rational $p$ each closed cell has
a computable minimum $L$ and maximum $U$ of $m^2F$. Its image is the
entire interval by continuity, so wet it iff
$\lceil L-p\rceil\le\lfloor U\rfloor$. With $n=m^3$, on coordinate
interval $[i/n,(i+1)/n]$ the minimum distance to the integers in units
of $1/(2n)$ is $s=2\min(i,n-1-i)$ and its maximum is
$\min(s+2,n)$. The cap includes a possible half-integer in the interior.
Add the two squares of the coordinate extrema and divide by $4m^4$
to get each phase endpoint.

For $m=5$ and $p=1/2$ this wets 11,225 of 15,625 cells. The diagonal
from $(0,0)$ to $(1,1)$ spends $99/125$ of its time wet. These counts
come from exact cell tests and splitting the lifted segment at grid
crossings. The general bound can be vacuous on a coarse grid. For
$m=64$, $p=1/2$, $T=1$ it puts every trip within $35/128$ of one half,
using $\sqrt2<3/2$. Erasing the lines still gives a dry ray.

The geometric bounds here are mathematical proofs on paper. The
Python replay checks finite instances, including odd meshes, closed
endpoints and rays running along grid lines. The Rocq results above
concern the two books and the pooled checks.

## Replay

Run from the repository root with Python 3.9 or later.

~~~sh
python3 -B experiments/tallies.py
python3 -B -m unittest discover -s experiments -p test_tallies.py -v
~~~
