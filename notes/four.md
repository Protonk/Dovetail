# What did it cost to call a zero? · 18 December 2026

## A successful purchase

The [first run](first-run.txt) on 389a1 left $L(1)/2\in[-4,5]10^{-6}$. Keep the entire interval. [NUMSYM@1] uses the least positive real period $\Omega^+$. For semistable curves [NUMSYM@4] gives denominator at most 24 for $L(1)/\Omega^+$, even without assuming Manin constant one. On the branch of $y^2+y=x^3+x^2-2x$ with $2y+1>0$ and $1\le x\le2$ the denominator of $dx/(2y+1)$ is at most $\sqrt{33}<6$. This arc continues to infinity, hence $\Omega^+>1/6$.

So a nonzero central value would have magnitude greater than $1/144$. Twice the saved interval fits strictly inside the gap. The central value vanishes **without using Alice's points**. The even sign and the positive second derivative from the [same run](small.md) give $b=2$. This uses a theorem about modular symbols and a certified integral of the modular form identified by modularity and the equation's Euler factors. A separate computation in a modular-symbol basis remains unperformed. The invalid tail at 65 terms still gives a spurious result.

Control the strict comparison. With just $\Omega^+\ge 1/6$ and $|L|\le1/144$, the numerical data allow $\Omega^+=1/6$ and ratio $1/24$. With no denominator restriction, take a nonzero ratio as small as needed. These are examples about bounds.

## Try to spend it again

Stein [STEIN@16], printed p.10, gives (1.4.1) as a rank-four example and discusses the fourth **ordinary** derivative. That choice and his number were known up front. We fixed the equation and computed [this first enclosure](four-run.txt) without looking up a database row. Run `python3 experiments/four.py`.

$$y^2+xy=x^3-x^2-79x+289.$$

1. $\Delta=468892=2^2\cdot117223$ and $c_4=3801$ a unit at both primes give a minimal semistable model, $N=234446$. For odd primes take $(u,v)=(4x,4(2y+x))$. Then $v^2=u^3-3u^2-1264u+18496$. There are seven points including infinity mod 3, excluding rational 2-torsion.
2. Take $(-10,7),(-9,19),(-8,23),(-7,25)$ in this order. Every nonempty subset sum lies outside the doubles at one of 5, 11, 13, 17 by exhaustive addition. The [record](four-run.txt) indexes subsets by binary masks with the first point in the low bit. Thus $a\ge4$ by the [same reduction argument](small.md). Duplicating the first point makes mask 3 fail. An upper bound $a\le4$ would require another input. The exercise uses only the lower bound.
3. The singular count at 2 gives $a_2=-1$, so $a_4=1$. Count good fibres for the other primes through $M=1600$ and use Euler recurrence. As in the [companion calculation](companions.md), $c=2\pi/\sqrt N$, $q=e^{-c}$. Enclose the root by integer squaring and the exponential by alternating bounds of degrees 9 and 8. Round products outward in units of $10^{-16}$. The bracket for $q$ is $[9871073057096488,9871073057096489]10^{-16}$.

Here are the intervals in millionths, with tails included. The completion is $\widetilde\Lambda(s)=c^{1-s}\Gamma(s)L(s)$.

Quantity | Lower | Upper | Omitted radius at most
---|---:|---:|---:
$f(1)$ | 44963440 | 44963935 | 248
$L(1)/2$ | −1 | 1 | 1
$\widetilde\Lambda''(1)/4$ | −221871 | 221871 | 1
$\widetilde\Lambda^{(4)}(1)/48$ | 4076838 | 4888221 | 1

The first row forces sign $+1$ by Fricke. Use the [split integral](arithmetic.md) for the rest. With $q$ rounded up, charge $T=2q^{M+1}/(1-q)$ for the series and $T(M+1+q/(1-q))$ for the first row. For orders $r=2,4$ use 492 cells from $1$ to $Y=(65/64)^{492}$, bounding each signed exponential term by its two endpoint bounds. The integrated weight on cell $i$ is
$$\frac{(i+1)^r-i^r}{r!}\log^r(65/64).$$
Enclose the common log between $1/65$ and $1/64$, taking care with negative sums. For $y>Y$ charge another $160e^{-cY}/(1-e^{-cY})$ by $c>1/80$ and weight at most 1. Interval width here mostly comes from the grid.

On $10\le x\le11$ the increasing positive branch has $2y+x=\sqrt{4x^3-3x^2-316x+1156}<100$ and continues to infinity. Again $\Omega^+>1/100$ suffices for **exact central vanishing**. The even sign kills odd completed derivatives. We have $b\in\{2,4\}$. At contact $(4,4)$ a later successful order-two test would certify a strict crossing. The order-two interval is **unresolved**. No use of a central modular symbol here supplies a denominator for this derivative.

To see how little the displayed Taylor data alone demand, write $z=s-1$. Both $9z^4$ and $9z^4+10^{-9}z^2$ respect the derivative intervals, vanishing constant and even symmetry. They are synthetic germs. Neither is offered as an elliptic L-function.

## The price as a uniform question

Fix an effectively given family of inputs, with a uniform halting procedure enclosing a real $x(E)$ in arbitrarily narrow rational intervals. A total algorithm on that family returning some rational $g(E)>0$ with
$$x(E)=0\quad\text{or}\quad |x(E)|\ge g(E)$$
is equivalent to a total zero test there. Given the algorithm, take width strictly below $g(E)$ and check containment of zero. Given a decider, return 1 on zeros and refine on nonzeros until the nearer endpoint is a positive distance from zero. Return that distance. Without the decider the refinement on a zero runs forever. No oracle is needed beyond the stated routines. These implications in ordinary mathematics concern totality on the promised family. They give no proof of totality for a proposed search on curves.

Try $x=\widetilde\Lambda''(1)/4$ on semistable even-sign inputs with a certified central zero and a certified nonzero fourth derivative. On this family a gap would decide $b=2$ versus $4$. A useful first proposal should explain what gives the gap, what happens on actual zeros, and which additional information it spends.
