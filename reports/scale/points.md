# The four old points miss a third

22 December 2026 · [Sol's first account](first/lattice.md) · [Sol's calculation](lattice.md) · [Host's plan](before.md) · [All 156 abscissas](first-box.txt) · [Refinement](points.txt) · [Replay](../../experiments/scale_points.py)

Use Stein's $y^2+xy=x^3-x^2-79x+289$. Write $H$ for canonical height in the origin-divisor convention, half the limiting logarithmic $x$-height. Thus $H$ is **squared length**. For two points $P,Q$ put
$$
 D(P,Q)=H(P)H(Q)-\langle P,Q\rangle^2,\qquad
 \langle P,Q\rangle=\tfrac12\{H(P+Q)-H(P)-H(Q)\}.
$$
Their area is $\sqrt D$. We use the external height theory [STEIN@10] in the [same normalization as the earlier calculation](../third-direction/calculation.md). We will measure the smallest positive area $W$ over **all rational pairs** without taking the rank as an input.

## Start with a finite box

For $x=u/v$ in lowest terms, $v>0$, write $M=\max(|u|,v)$. The numerator of the [duplication map before cancellation](../third-direction/calculation.md#a-bound-valid-at-every-step) is
$$
 F=u^4+158u^2v^2-2312uv^3+7108v^4.
$$
We have the stronger one-sided bound $32F\ge M^4$. Indeed
$$
 F=\frac{u^4}{32}+\frac{31}{32}(u^2-32v^2)^2+
 \frac{(220uv-1156v^2)^2+9184v^4}{220}.
$$
[Rocq checks both inequalities](../../clients/SteinScale.v#L11). The old Bézout identities bound the cancellation by $R=468892$. Thus $h_x(2P)\ge 4h_x(P)-17$ since $\log(32R)<17$. Summing the geometric series gives
$$
 H(P)\ge \tfrac12\log M-\tfrac{17}{6}.
$$
Consequently $H(P)\le3/2$ implies $M<6000$. This cut is deliberately generous.

The denominator $v$ is a square. At any prime where $x$ has negative valuation, the right-hand side has valuation $3v_p(x)$. The equation forces $v_p(y)<v_p(x)$ and then $2v_p(y)=3v_p(x)$. Write $v=d^2$. For each $d\le\lfloor\sqrt{6000}\rfloor$ and coprime $u$ with $|u|\le6000$ test whether
$$
 4u^3-3u^2d^2-316ud^4+1156d^6
$$
is a nonnegative integer square. This is $(d^3(2y+x))^2$. Keep the nonnegative square root, choosing one point up to negation. The abscissa search includes all affine torsion candidates. None survive with height zero.

For the actual intervals retain the original **two-sided** error bound $4/4^j$ after $j$ doublings. Use the [same logarithms](../../experiments/gram_height.py), 64 leading bits and 18 terms in the atanh series with geometric tail, rounded outwards at $10^{-12}$ before polarization. The first run uses four doublings and reports in millionths. Only the following seven candidates have lower endpoint at most $0.90$.

| Point | Four-doubling enclosure for $H$ | Coordinates in the first four rows |
|---|---|---|
| $Q_1=(6,-1)$ | $[0.477257,0.508508]$ | $(1,0,0,0)$ |
| $Q_2=(4,3)$ | $[0.572708,0.603959]$ | $(0,1,0,0)$ |
| $Q_3=(5,-2)$ | $[0.586724,0.617975]$ | $(0,0,1,0)$ |
| $Q_4=(8,7)$ | $[0.741749,0.773000]$ | $(0,0,0,1)$ |
| $(7,3)$ | $[0.806351,0.837602]$ | $(-1,0,0,-1)$ |
| $(3,7)$ | $[0.848537,0.879788]$ | $(1,-1,0,0)$ |
| $(0,17)$ | $[0.866160,0.897411]$ | $(0,0,1,1)$ |

Six doublings put $H(Q_1)$ in $[0.490878,0.492832]$. So $Q_1$ is shortest up to sign and $H>12/25$ everywhere off the identity. Each of the four old points has height greater than one. Substituting the smallest of their heights for a lower bound on all points would be wrong by a factor greater than two.

## There are only six pairs to compare

Start with any independent pair with $D\le7/25$. In its own rank-two lattice take a shortest vector, complete it to a basis, and subtract a nearest multiple of the first from the second as in [How Deep? §9](../../paper/how-deep.md#9-how-close-could-the-next-point-be). This preserves $D$. With squared lengths $a\le b$ and pairing $c$ we have $2|c|\le a$. Thus $D\ge3ab/4$, giving
$$
 b\le\frac{4(7/25)}{3(12/25)}=\frac79<0.78 .
$$
[Rocq checks the reduction bound](../../clients/SteinScale.v#L22). Up to the two signs, each vector is among the first four above. Repeating a direction gives zero area and is ineligible. For the six pairs the [six-doubling calculation](points.txt) gives $0.276239\le D(Q_1,Q_2)\le0.278984$. Every other pair has $D\ge0.293852$. The first pair therefore generates the unique minimizing subgroup. All its bases have the same area. Two further doublings give
$$
 0.277508\le W^2\le0.277680,\qquad 0.526<W<0.527 .
$$
This argument never needs a list of generators of the full rational group.

## How much of the group did we have?

Let $P_1,\ldots,P_4$ be the [original four points](../../notes/four-run.txt) in order of increasing abscissa. Exact addition expresses them as rows on $Q_1,\ldots,Q_4$.
$$
 \begin{pmatrix}
 -1&1&0&-1\\
 0&1&0&1\\
 1&0&1&0\\
 -1&-1&0&0
 \end{pmatrix}.
$$
Its determinant is $-3$. Independence of the old four implies independence of the new four. In particular
$$
 3Q_1=-P_1-P_2-2P_4,\qquad
 3Q_1=(10982/961,\ 662133/29791).
$$
A combination with coordinates $(i,j,k,l)$ lies in the old group precisely when $i-j-k+l=0\bmod3$. Each row obeys this test, and the kernel has index three. So $Q_1$ was missing. The old spans modulo doubles are unchanged because the determinant is odd.

The new group is saturated in its rational span. Translate any point there by an integer combination of the $Q_i$ so that each real coefficient belongs to $[-1/2,1/2]$. By convexity, the maximum squared length on the box is attained at a vertex. The sixteen vertex estimates from the six-doubling Gram matrix give the common upper bound
$$
 1732715791571/2000000000000<0.90 .
$$
Every possible nonidentity remainder is therefore in the table up to sign. The last column verifies membership, proving saturation. With the independent [rank cap four](../../notes/charles.md) the new four generate the full rational group, and the old group has index **three** in it. The cap is needed only to identify this span with the whole group.

This is one way to remove the lattice desk's index allowance. It still gives no comparison between $W$ and a nonzero complex second derivative. The [combined experiment](README.md) tests exactly where such a comparison would enter.

~~~sh
python3 -B experiments/scale_points.py --first
python3 -B experiments/scale_points.py
~~~
