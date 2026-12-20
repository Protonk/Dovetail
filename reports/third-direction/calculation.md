# How far is the fourth point from the first plane?

19 December 2026, Pacific time. [Inputs committed before the run](inputs.md) · [first output](first.txt) · [chapter](../../teaching/third.md) · [interval code](../../experiments/gram_height.py)

On the fixed curve use the diagonal height

$$
h_\Theta(P)=\frac12\lim_{m\to\infty}4^{-m}h_x(2^mP),\qquad
h_x(P)=\log\max(|u|,|v|),\quad x(P)=(u:v)
$$

in primitive projective coordinates with $x(O)=(1:0)$. Logs are natural. This halves the convention of [STEIN@10] (printed p.4) and [our original search](../../notes/arithmetic.md). To compare with [OAIRANK@32] Definition 3.9, pass to $X=4x-1,\ Y=8y+4x$ so that

$$
Y^2=X^3-1267X+17230.
$$

The linear fractional change on the $x$-line changes its logarithmic height by a bounded amount, by bounding the map and its inverse. Locally $\log\max(1,|X|,|Y|)$ differs from $\frac32\log\max(1,|X|)$ by a bounded amount at infinity, by the cubic when $|X|$ is large and boundedness otherwise. At each finite place the two are equal by integrality and dominance of the leading term when $|X|>1$. Thus one third of the projective height has the same duplication limit as half the original $x$-height. The comparison uses no rank conjecture.

## A bound valid at every step

On the original model the tangent has slope $(3x^2-2x-79-y)/(2y+x)$. Substitute it in $x(2P)=m^2+m+1-2x$ with $m$ the slope and eliminate $y$. The homogeneous pair is

$$
\begin{aligned}
F&=u^4+158u^2 v^2-2312uv^3+7108v^4,\\
G&=4u^3v-3u^2 v^2-316uv^3+1156v^4.
\end{aligned}
$$

Multiply each quartic by $u^3,u^2v,uv^2,v^3$ in that order. Use the four multiples of $F$ followed by the four of $G$ as rows of coefficients in descending powers of $u$. The two rows computed by `certificate` in the [first output](first.txt) give linear combinations equal to $R u^7,R v^7$ with $R=468892$. The program checks all eight coefficients of both identities.

Put $H=\max(|u|,|v|)$, $J=\max(|F|,|G|)$ and $d=\gcd(F,G)$. Primitivity gives $d\mid R$. Let $C=12364186100$ be the largest of the four sums of absolute coefficients of $F,G$ and the two certificate rows. Then

$$
R H^7\le C H^3 J,\qquad H^4/C\le J/d\le C H^4 .
$$

In particular the pair cannot vanish together. We lose at most $\log C<24$ in the logarithmic duplication rule, even after cancelling the common divisor. Telescoping gives

$$
\left|h_\Theta(P)-\frac{h_x(2^m P)}{2\cdot4^m}\right|
\le \frac{24}{2}\sum_{i=m+1}^{\infty}4^{-i}
=\frac{4}{4^m}.
$$

For the logarithm take the leading 64 bits of the integer and bracket its mantissa between adjacent dyadics in $[1,2]$. For either endpoint $x$, put $z=(x-1)/(x+1)$. The lower sum is $2\sum_{i=0}^{17}z^{2i+1}/(2i+1)$ and the missing positive tail is at most $2z^{37}/(37(1-z^2))$. Use the same bounds for $\log 2$ in the exponent term. Add the height error on both sides, then round out to units of $10^{-12}$. Each subsequent operation uses rational interval endpoints.

## What has been certified?

Use $P_1,P_2,P_4$ and the three pairwise sums. For $i\ne j$ take $(h_\Theta(P_i+P_j)-h_\Theta(P_i)-h_\Theta(P_j))/2$ as the matrix entry. The quadraticity and definiteness of the pairing on the real free quotient are standard height theory [STEIN@10], [OAIRANK@36]. The following endpoints are rounded out to $10^{-6}$. The [log](first.txt) also keeps the plane determinant, all six final matrix entries and the signs of the tests.

| Doublings | Squared volume $\Delta$ | Squared normal length $s^2$ |
|---:|---:|---:|
| 0 | $[-1102.525718,1139.665629]$ | denominator unresolved |
| 1 | $[-32.881463,36.776703]$ | denominator unresolved |
| 2 | $[-1.426441,4.227570]$ | $[-1.692488,5.016057]$ |
| 3 | $[1.041868,2.199072]$ | $[0.586638,1.538946]$ |
| 4 | $[1.506023,1.789002]$ | $[0.916261,1.147991]$ |
| 5 | $[1.614003,1.684715]$ | $[1.001378,1.059260]$ |
| 6 | $[1.640391,1.658063]$ | $[1.022981,1.037449]$ |

A negative lower endpoint records lost precision. Stage 3 proves independence. It still cannot decide the eight rounding cells with $k=n$ in the displayed square. Stage 5 decides those.

**A second calculation after the first run.** Compute the actual coordinates by the chord and tangent laws. Apply the same height routine afresh with each new third point, without using the change of basis. At stage 6 the determinant intervals for $T,T_0,T_1$ are respectively $[-0.024367,0.024556]$, $[1.632732,1.666210]$, $[6.579552,6.614445]$. The latter two intersect the predictions from $\Delta,4\Delta$. For $T$ the relation $Q=P_1+P_2$ proves exact zero while the enclosure remains unresolved. This cross-check shares the height routine.

~~~sh
python3 -B experiments/third_direction.py
python3 -B -m unittest discover -s experiments -p test_third_direction.py
python3 -B experiments/third_sheet.py
lake build Client.ThirdDirection
~~~

For the three direct intervals, from `experiments/` in Python run

~~~python
from test_third_direction import chord
from gram_height import P, enclose
p, r, _, z = P
q = chord(p,r)
for w in (q, chord(q,z), chord(q,chord(z,z))):
    print(enclose(6,(p,r,w)).volume2().units(6))
~~~

The new arithmetic concerns heights alone. No Euler sum, root number, analytic tail or coefficient enclosure has changed.

The [follow-up calculation](../../teaching/rounding.md#can-we-answer-without-another-doubling) reuses the printed Gram line at stage six. Keeping the repeated occurrences of each height together sharpens the upper bound on $s^2$ enough to decide the last coordinate at scale 64. The [original enclosures](first.txt) and [undecided entries](labels.txt) remain available.
