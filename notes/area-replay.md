# Three area calculations

18 December 2026 · [What they decide](area.md) · [First plan](area-input.md) · [First choice](area-choice.md) · [Stronger test](area-order-input.md) · [Second choice](area-order-choice.md)

Run from the root with ordinary Python, assertions enabled.

```sh
python3 -B experiments/area.py
python3 -B experiments/area_order.py
python3 -B -m unittest discover -s experiments -p test_area.py
```

The [first record](area-run.txt) and [second record](area-order-run.txt) include the smallest margin in each consecutive block, rounded down in trillionths. The [tests](../experiments/test_area.py) reproduce both records, check adjacency from one through the last endpoint and require a strict margin in every cell. The floating screens [one](../experiments/area_screen.py) and [two](../experiments/area_order_screen.py) served only to choose candidates. No table or screen output enters the certificates.

## From each equation

In [area.py](../experiments/area.py) and [area_order.py](../experiments/area_order.py) the tuple $(a,b,d,e,g)$ means $y^2+axy+dy=x^3+bx^2+ex+g$. Set $h=a^2+4b$, $j=ad+2e$, $\ell=d^2+4g$. The change $U=4x$, $V=4(2y+ax+d)$ gives
$$
V^2=U^3+hU^2+8jU+16\ell.
$$
Use this change only away from two. Each discriminant is squarefree and prime to $c_4=h^2-24j$. Thus the equation is minimal, all bad reduction is multiplicative and $N=\lvert\Delta\rvert$. Count on the original equation at two. At odd primes count on the displayed cubic with infinity, retaining the node at a bad prime. Take $a_p=p+1-\#E(\mathbb F_p)$ with this convention. The sign is $-\prod_{p\mid N}(-a_p)$ [PARITY@5].

Tuple | $\Delta$ | Bad primes and traces | $a_2$ | Sign
---|---|---|---|---
$(0,0,1,-7,6)$ | $5077$ | $5077\mapsto-1$ | $-2$ | $-1$
$(1,0,0,-10,1)$ | $62947$ | $19\mapsto-1,\ 3313\mapsto1$ | $-1$ | $+1$
$(1,-1,0,-19,-66)$ | $-1712213$ | $1712213\mapsto1$ | $1$ | $+1$

All three have $a_5=-4$. Generate the coefficients by the Euler recurrence [STEIN@12] with $a_1=1$. We use modularity, reflection [STEIN@13] and the [same coefficient bound and Mellin normalization](arithmetic.md#what-the-searches-check) throughout.

For each row the group order at the indicated good odd prime is odd, excluding rational 2-torsion. For every nonempty subset of the listed points, the sum reduces outside the doubles at the corresponding good prime in the last column. Read the subsets in increasing order of binary mask, first point in the low bit. The code enumerates every double including infinity.

$N$ | Points | Odd order at | Witness primes
---|---|---|---
5077 | $(0,2),(1,0),(2,0)$ | 3 | $5,7,5,5,7,5,7$
62947 | $(-3,4),(0,1)$ | 3 | $5,5,7$
1712213 | $(6,0),(22,88)$ | 7 | $3,3,3$

In a nontrivial integral relation divide out every common factor of two. The odd coefficients would give a nonempty subset summing to a double, impossible by reduction. A torsion relation would give an integral relation after multiplication. Repeating one point deliberately loses a witness. The low-order theorem [WILES@4] now excludes analytic orders zero and one on all three. In particular the even tails are odd functions of log height and vanish at the center. On 5077 the density itself is odd by reflection.

## Proving the switches

Use $k=e^v$, $c=2\pi/\sqrt N$, $t=ck$ and
$$
B(t)=\sum_{n\ge1}(a_n/n)e^{-nt},\qquad P(t)=\sum_{n\ge1}a_ne^{-nt}.
$$

**Even sign.** The base tail is $B(t)$ and $dB(ce^v)/dv=-tP(t)$. Sum both with weights $4,12,4$ at $k/5,k,5k$ for the unit tail, reflecting arguments below one. Use the [closed cells, derivative rules and remainders](cuts.md#checking-every-cut) in [all_cuts.py](../experiments/all_cuts.py). For 62947 keep 3200 coefficients and stop at 125 and 625. For 1712213 keep 8000 coefficients, append marks 1250 and 2500, and stop at 500 and 2500. In the respective base rows $125c>3/2$ and $500c>2$. Beyond those endpoints $q=e^{-t}<1/4$, so $B(t)\ge q-2q^2/(1-q)>0$. Beyond the unit endpoints this applies to all three inputs.

**Odd sign.** On 5077 the density is $tP(t)$. Check the sign of $P$ and, where needed, of its derivative with respect to $t$, using 3200 coefficients. Subdivide each dyadic block from 1 to 32 in $k$ into 32 equal cells. At and beyond 32, $32c>2$ gives $q<1/6$. The terms after the first in $P(t)/q$ cost at most $2((1-q)^{-2}-1)<1$.

The only extra series in the cell proof is $D=-P'=\sum n a_n e^{-nt}$. Write $[a,b]$ for the positive argument interval, $m=(a+b)/2$, $h=(b-a)/2$, $\rho=2h/m<1$, $L=\lceil32/a\rceil$ and $j=L+1$. All cells pass the checks on $L$ and on the exponential arguments. Use the same $10^{-16}$ outward grid and signed degree-eight sums with two extra powers of $n$ relative to $B$.

* After $L$, the bound $\lvert a_n\rvert\le2n$ costs at most $2(1+1/a)2^{-45}(j^2+2j/a+2(1+1/a)^2)$ for $D$. Expand $(j+i)^2$ against $e^{-ai}$ for $i\ge0$, using $e^{-aj}<2^{-45}$ and $1/(e^a-1)\le1/a$.
* The Taylor error in each exponential is at most $\rho^9 e^{-mn/2}$. For $D$ charge $8\rho^9(1+4/m)/m^2$ since $\sum n^2u^n=((1+u)/(1-u))\sum nu^n$ for $u=e^{-m/2}$. Negate the resulting enclosure for $P'$.

In every row the first interval decreases from exact zero. Strictly negative cells precede a strictly increasing block and strictly positive cells follow it. The common endpoints certify the signs at both ends of the increasing block. This proves one crossing, with no unresolved cells. For the odd row monotonicity refers to $P$ alone.

## Integrating the two even tails independently

By the lower vanishings and the change $Y=e^v$,
$$
x=L''(E,1)/4=\sum_{n\ge1}\frac{a_n}{n}\int_1^\infty e^{-cnY}\log Y\,\frac{dY}{Y}.
$$
Use [moments](../experiments/companions.py) at order two with $Y_i=(65/64)^i$ through the first $Y_s\ge Q$. Bound the finite sum over each interval by signed endpoint boxes for its individual terms. Start with the [bounds for $c$ and $e^{-c}$](../experiments/height.py), then use alternating polynomials of degrees 17 and 16 for $e^{-cY_i/64}$ and raise to 64. Round outwards on the $10^{-16}$ grid. The exact log weight is $(2i+1)\log^2(65/64)/2$ with $1/65<\log(65/64)<1/64$.

For $M$ coefficients, $(M+1)c>1$ and $A>1/c$, write $q,q_*$ for upper bounds on $e^{-c},e^{-cY_s}$. The omitted frequencies cost at most $2q^{M+1}/(1-q)$, rounding the power up. The remaining integration tail costs at most $2Aq_* /(1-q_*)$. Both follow from $\log Y\le Y$ and the coefficient bound. Both are included below.

$N$ | $M$ | $A$ | $Q$ | $s$ | Total tail radius at most | Enclosure rounded out
---|---|---|---|---|---|---
62947 | 3200 | 41 | 1024 | 448 | $413\cdot10^{-12}$ | $1.958<x<2.216$
1712213 | 8000 | 210 | 4096 | 537 | $1030573\cdot10^{-12}$ | $3.129<x<3.700$

Both signs settle. This is a rational interval computation with external arithmetic inputs, outside Lean. The two controls give no narrower interval on Stein.
