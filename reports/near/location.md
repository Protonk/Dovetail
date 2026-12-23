# Which distance is small?

Start with [the reader's packet](card.md) or [the preceding calculation](../../paper/how-deep.md#41-how-far-apart-can-the-two-cuts-be). The new Lean statements use exact rational arithmetic and inequalities with natural indices. They apply to all winning indices, with no uniqueness premise. The final section gives a separate analysis of the possible signals.

## Which row does Lean receive?

Use the even degree $2m$, grid $i/m$ for $-m\le i\le m$, probe $1-1/(2m)$, prediction less truth. Divide by the **signed** interpolation weight at zero. The comparison of magnitudes is invariant under this common change of units. With $a=m-1/2$, set
$$
p_i=\binom{2m}{m+i}/\binom{2m}{m},\qquad
d_i=\frac{a^2}{a^2-i^2},\qquad
t_i=(1-i/m)p_i.
$$
The two normalized weights at $i$ and $-i$ add to $2(-1)^i p_i d_i$ by cancellation in the Lagrange product. The weight at zero is one. The step selecting radii through $j/m$ therefore has response $(-1)^j v_j$ with
$$
v_0=t_0=1,\quad (m+i)t_i=(m-i)t_{i-1},\quad
v_i=(t_{i-1}+t_i)d_i-v_{i-1}\quad(1\le i<m).
$$
Here $t_{i-1}+t_i=2p_i$. The extra probe step P excludes exactly the outer pair from a row of sum zero. Its absolute response is $t_{m-1}(2m-1)^2/(4m-1)$. In Lean P has index $m$ and $t_m=0$.

For the Runge signal let $g(x)=m^2/(m^2+25x^2)$. Work in grid units. For the gap from $x$ to $y$ multiply the absolute response by
$$
\frac{m^2}{25}(g(x)-g(y))=(y^2-x^2)g(x)g(y).
$$
The ordinary gaps go from $j$ to $j+1$, the penultimate from $m-1$ to $a$ and the last from $a$ to $m$. Call this score $Q_j$. For $1-t^2$ the corresponding multiplier after rescaling by $m^2$ is simply $y^2-x^2$. The polynomial's signed error is identically zero.

The reduction from interpolation is on paper. [CutResponse](../../Dovetail/CutResponse.lean) checks the change of recurrence and the last pair. [Runge](../../clients/Client/Runge.lean) defines both score rows including the end gaps and checks the rational difference identity.

## A proof without a limiting density

Set $B_j=(2j+1)t_j$. Its successive differences obey
$$
(m+j)(B_j-B_{j-1})=2(m-2j^2)t_{j-1}.
$$
Thus its maxima are precisely the indices satisfying $2j^2\le m\le 2(j+1)^2$. At $m=2r^2$ keep both $r-1$ and $r$. [CutPeak](../../Dovetail/CutPeak.lean) proves this including existence.

The transferable hypothesis `Close` is one finite test on the **whole** row, in the stated units,
$$
m|Q_j-B_j|\le1500(2j+1)\qquad(0\le j\le m).
$$

Here is how Lean obtains it for both signals, starting at $m=8$.

1. The ratio for $t$ gives $0\le t_j\le1$, $j^2t_j\le m(1-t_j)\le j(j+1)$ and $j^4t_j\le4m^2$. For the last inequality use the second moment until $j^2>4m$. Thereafter the loss $j^4(t_{j-1}-t_j)$ pays for the increase of the fourth power, since $m(t_{j-1}-t_j)\ge j t_{j-1}$.
2. When $2i\le m$, subtract denominators to get $m^2(d_i-d_{i-1})\le8i$. Otherwise $3(i-1)\ge m$ and the fourth moment gives $m^2t_{i-1}\le324$. These two ways of paying give, by induction up to $j=m-1$,
   $$
   m^2|v_j-t_jd_j|\le8m(1-t_j)+324(d_j-1).
   $$
   The absolute discrepancy at each step increases by at most $t_{i-1}(d_i-d_{i-1})$.
3. Use $1\le d_j\le2m$ to get $m|v_j-t_jd_j|\le656$. Before halfway, the second moment bounds $mt_j(d_j-1)$ by 2. Later the fourth moment bounds it by 648. Thus $m\big||v_j|-t_j\big|\le1304$.
4. For ordinary Runge gaps, the two factors $g$ lie in $[0,1]$. The loss $mt_j(1-g(j))$ is at most 25. Replacing $j$ by $j+1$ in the factor costs at most 100 since $(j+1)^2t_j\le4m$. This fits inside the allowance. For either end gap the multiplier is between zero and $2j+1$, and $mt_j\le4$. The probe response itself times $m$ is at most 324.

## From one comparison to every later degree

[CutLimit](../../Dovetail/CutLimit.lean) applies to **any** row satisfying `Close`. Here $k=\lfloor\sqrt{\lfloor m/4\rfloor}\rfloor$. For $m\ge400000000$ we have $10000\le k$ and $4k^2\le m\le5k^2$.

* Trying $k$ gives $Q_k\ge k$. Any winner $j$ therefore has $2B_j\ge k$. Bounding $t_j$ above by one and then bounding $j^2t_j$ by $m$ gives $k\le6j$, $j\le30k$, $122t_j\ge1$ and room for both neighbours.
* A rival $i$ can have $m(B_i-B_j)$ at most $3000(i+j+1)$. Apply this on each side and use the exact difference formula. This yields $|2j^2-m|\le23000000k$. Squaring gives
  $$
  (2j^2-m)^2\le11500000^2 m.
  $$
  Dividing by $2(j+\sqrt{m/2})$ after taking square roots gives a bounded number of places from $\sqrt{m/2}$.
* For **every** positive integer $r$, if $m\ge(11500000r)^2$, the theorem gives
  $$
  r<j,\qquad rj<m,\qquad r\,|2j^2-m|\le m.
  $$
  In particular index $m$ is excluded. These are effective statements of divergence in indices, convergence to zero in radius and the limit $m(1-s_j)\to1$ with $s_j=1-2(j/m)^2$. Equivalently $j/\sqrt m\to1/\sqrt2$.

The constants were chosen to keep the arithmetic short. They are very loose. The threshold is a sufficient date. It does not date the last failure of the three tests. For separation in indices alone the [earlier result](../../clients/CutDistance.v) needs only $m\ge64r^2$. The large threshold buys a different guarantee. No table of maxima supplies the premise of the new proof.

## Which signals have the same limit?

Here is the extension **on paper**. Keep the same interpolation timetable and the same probe. Let the fixed even signal have bounded radial profile $f$ on $[0,1]$, continuous at zero and differentiable for $0<u<\eta$. Suppose for some $p>1,c>0$ that
$$
-f'(u)\sim cp\, u^{p-1}\quad(u\downarrow0).
$$
Outside that neighbourhood boundedness suffices. For every winning index,
$$
\frac{j}{\sqrt m}\longrightarrow\sqrt{\frac{p-1}{2}},
\qquad m(1-s_j)\longrightarrow p-1.
$$

**On bounded ranges.** Put $x=j/\sqrt m$. For $x\le L$ the binomial product has logarithm
$$
\sum_{i=1}^j\log(1-(2i-1)/(m+i))=-j^2/m+O_L(j^3/m^2).
$$
Indeed for $0\le u\le1/2$, integrating the geometric remainder gives $|\log(1-u)+u|\le2u^2$. Replacing each $m+i$ by $m$ has the same total order of cost. The factor $1-j/m$ tends uniformly to one there. The response estimate above gives $|v_j|=\exp(-x^2)+o(1)$ uniformly. By the mean value theorem, multiplying the drop by $m^{(p+1)/2}$ gives $cp\,x^{p-1}+o(1)$ uniformly, including the first gap. The intermediate point in units of $1/\sqrt m$ differs from $x$ by at most $1/\sqrt m$. The resulting limiting score is $cp\,x^{p-1}\exp(-x^2)$.

**A separate tail argument is essential.** An absolute $O(1/m)$ error in the step alone need not pay for high powers after scaling. Read the same signed sum backwards. Let $w_0$ be the unnormalized weight at zero. From reproduction of constants,
$$
(-1)^jv_j=w_0^{-1}-2(-1)^m p_m d_m-
2\sum_{i=j+1}^{m-1}(-1)^i p_i d_i.
$$
The last sum without its 2 is bounded by its first magnitude, or zero if empty. The factors $p_i d_i$ decrease through $m-1$ for $m\ge3$ by the [neighbouring ratio](../../paper/how-deep.md#which-unit-costs-the-most). The previous [central-weight formula](../cut-prices/README.md#a-last-agreement-on-a-prescribed-sequence) gives $|w_0|^{-1}\le(4m+1)(2m-1)2^{-m}$ using the largest binomial term and $\binom{2m}{m}\ge2^m$. The outer pair costs at most $2m\,2^{-m}$, also bounding P.

The product bound $p_i\le\exp(-i^2/(2m))$ follows by summing losses with $m+i\le2m$. For $j+1\le m/2$, the alternating remainder with its 2 is at most $4\exp(-x^2/2)$. Farther out it is at most $4m\exp(-m/8)$. In a fixed small neighbourhood of zero, the scaled drop is bounded by a constant times $(x+1)^{p-1}$. Outside it, boundedness of $f$ and the exponential bounds absorb every fixed power of $m$. This includes the shortened last gap. Thus the scaled tail is uniformly small for large $L$ and then large $m$.

**Choose a winner only now.** Differentiation gives a unique positive maximum at $\sqrt{(p-1)/2}$. A nearest grid point approaches it. Outside any neighbourhood there is a fixed loss on a sufficiently large compact interval. The tail estimate pays for the rest. The finite comparison in [CutScale](../../Dovetail/CutScale.v) permits at most twice the uniform error as a loss. This proves the assertion for every tie.

For $1-|t|^p$ this gives the conjectured law. The packet polynomials have $p=2$ or $4$. The cusp $1-|t|$ has equal ordinary drops and smaller end drops, so zero wins alone for $m\ge3$. For $1-\max(t^2-1/4,0)$ all charges below index $\lfloor m/2\rfloor$ vanish. The probe is nonzero for large $m$, so every winner stays at least $1/2-1/m$ away on the radius ruler. The two controls break different conclusions. [Exact runs](first.txt).
