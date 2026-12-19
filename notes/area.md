# Who pays for the equality of the areas?

18 December 2026 · [The first witness](witnesses.md) · [Sign changes](cuts.md) · [Verification and replay](area-replay.md)

On Stein the signed tail $T(v)=\int_v^\infty H(u)\,du$ of the [modular density](cuts.md#what-the-reader-asked-to-measure) changes from negative to positive once for $v>0$, at $r$. We want to certify
$$
x=\int_0^\infty vT(v)\,dv=L''(E,1)/4\le0.
$$
The negative weighted area before $r$ must at least match the positive one after it. The present interval is $|x|<3.4\cdot10^{-9}$. One example below lets rational points settle a comparison of exactly this shape. Two others show how much of the picture can persist when the proposed inequality is false.

## General attack · subtract a moment that arithmetic has settled

For a function $J$ with that single change of sign and convergent moments, write $M_j=\int_0^\infty v^jJ(v)\,dv$. Then
$$
M_3-r^2 M_1=\int_0^\infty v(v^2-r^2)J(v)\,dv>0.
$$
The two factors changing sign at $r$ do so together. More generally, against a positive weight $w$, subtract the crossing value $q(r)$ from any strictly increasing multiplier $q$. The integral of $w(v)(q(v)-q(r))J(v)$ is strictly positive whenever both weighted moments exist and the sign regions have positive measure.

A useful general strategy is to get the lower moment from an independent argument, then use the signs to force the next one. For several crossings one can use the polynomial with those crossing locations as roots, making the same comparison against a list of lower moments. The related theorem of Mazur and Swinnerton-Dyer bounds analytic rank from above by counting odd-order fundamental critical points, with matching parity. See [Delaunay, Theorem 1.1, p.112](https://www.numdam.org/item/JTNB_2005__17_1_109_0.pdf#page=4) [DELAUNAY@4]. Their count concerns the modular differential on the imaginary axis. Our $T$ is an **integral** of its density, so we prove the comparison we need directly.

The direction matters. Knowing $M_1=0$ gives $M_3>0$. Knowing $M_3>0$ leaves $M_1$ free to have either sign or vanish. For example put mass $-m$ at 1 and mass 1 at 3, with $r=2$. Taking $m=2,3,4$ gives $M_1=1,0,-1$ while $M_3=27-m$ stays positive. On Stein the first witness is asking for that lower moment.

## A success · conductor 5077

Consider $y^2+y=x^3-7x+6$. Buhler, Gross and Zagier computed a very small $L'(1)$ and used the relation to a Heegner point's height and a lower bound for nonzero heights to force exact vanishing. They also computed the leading cubic coefficient. See [their model on p.473](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.2307/2007967/fulltext.pdf#page=2) and [the argument on p.479](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.2307/2007967/fulltext.pdf#page=8) [BGZ@2] [BGZ@8]. Their note added in proof records verification of modularity [BGZ@9].

Here is a second way to see the balance on their curve. Take $c=2\pi/\sqrt N$, $t=ce^v$, $H(v)=t\sum_{n\ge1}a_ne^{-nt}$ and $g(z)=\widetilde\Lambda(1+z)=\int_{\mathbb R}H(v)e^{zv}dv$ in [our normalization](arithmetic.md#what-the-searches-check).

1. The [first calculation](area-run.txt) verifies independence of $(0,2),(1,0),(2,0)$. Even two suffice here. The functional equation has sign $-1$, so $H$ is odd and $g(0)=0$.
2. If $g'(0)\ne0$, the analytic order is one. The [low-rank theorem in Wiles, pp.3–4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) [WILES@4] would force rational rank one, contradicting independence. Hence $g'(0)=2\int_0^\infty vH(v)\,dv=0$.
3. On $v>0$ we certified one change of sign of $H$, from negative to positive, with $12<e^r<49/4$. The comparison above with $J=H$ gives $g'''(0)=2M_3>0$. The analytic order is exactly three.

The equality in step 2 is the one we wanted to see somebody obtain. The four-point problem on Stein uses $J=T$ in the same comparison. For its even sign, $g'(0)=0$ is automatic and $g''(0)=4M_1$ is the open case. A nonzero second derivative would give analytic order **two**, outside the theorem used in step 2.

## A failure · even the order of the crossings survives

Write $F(v)=4T(v-\log5)+12T(v)+4T(v+\log5)$ for the scaled unit tail at 25. Try to infer $x\le0$ from a single negative-to-positive crossing of both $T$ and $F$. If that fails, insist also that $T$ crosses **first**. In the table all three curves have sign $+1$, central value zero, $a_5=-4$, and at least two independent rational points. Intervals for the two zeros are open and use $k=e^v$.

Conductor | Base crossing | Unit crossing | Signed area $x$
---|---|---|---
[234446, Stein](cuts.md#the-two-crossings) | $(387/16,775/32)$ | $(525/16,275/8)$ | $\lvert x\rvert<3.4\cdot10^{-9}$
[62947](area-run.txt) | $(195/32,25/4)$ | $(33/8,67/16)$ | $1.958<x<2.216$
[1712213](area-order-run.txt) | $(425/16,875/32)$ | $(875/32,225/8)$ | $3.129<x<3.700$

The first control refutes the sign-count criterion. The second refutes its repair. At the shared endpoint $875/32$ the base tail is already strictly positive and the unit tail still strictly negative. The [checks](area-replay.md) use whole intervals, including both ends, and a separate quadrature for $x$. These are actual modular forms. The new curves have analytic order two. We claim no algebraic rank cap on either. Neither control tests an argument using four independent points or the full symbol tables.

## What the single crossing still tells us on Stein

It gives a global test for a wrong sign. For real $z\ge0$ put $\phi(u)=\sinh(u)/u$ with $\phi(0)=1$. Define
$$
R(z)=\frac{g(z)}{2z^2\phi(zr)}
=\int_0^\infty vT(v)\frac{\phi(zv)}{\phi(zr)}\,dv,\qquad R(0)=x .
$$
Here $r$ is the **base** crossing in log coordinates. The identity follows by integrating $H=-T'$ against $\cosh(zv)$ on the half-line and using $T(0)=0$. Cusp decay justifies the endpoints, differentiation and the limit at zero.

For $z>0$ the log derivative of the ratio in the integrand is $v\coth(zv)-r\coth(zr)$. Its sign is that of $v-r$ because $\sinh u\cosh u>u$ for $u>0$. Multiplication by $T(v)$ makes the derivative of the integrand positive on both sides. Hence $R'(z)>0$.

* If $x<0$, there is exactly one positive real zero of $g$ and it is simple. Indeed $R$ is eventually positive, already by the positive leading Dirichlet coefficient and absolute convergence far to the right. Reflection gives its negative partner.
* If $x\ge0$, $g(z)>0$ for every real $z>0$. When $x=0$, the moment comparison gives $g^{(4)}(0)=8M_3>0$ and exact central order four. When $x>0$, central order is two.

Now bring back the [four zeros inside the small disc](disc.md#inside-the-smaller-circle-on-stein). At $z=1/30000$ the positive quartic dominates all other terms. Thus if $x<0$, the positive real zero just found is **inside** that disc. If $x>0$, reflection and conjugation put the two remaining zeros on the imaginary axis since neither can be real. At $x=0$ all four coincide.

So the first witness asks us to **exclude a separated imaginary pair**. Even a proof of strict positivity everywhere else on the real line would leave that possibility open. Such positivity would exclude the real pair, giving the other inequality $x\ge0$.

**A smaller question about the points.** In the odd example the second independent point made order one impossible. On Stein the analogous target is to exclude a **positive** area in the presence of a third independent point. Can one turn that excess, if positive, into an obstruction to the third point, or give it a nonzero lower bound larger than the remaining interval by an independent height calculation? Either would suffice for the first witness. The three-point obstruction is a question, and a general rank bound at analytic order two would be stronger than required. We have no such height formula. A strictly negative area would still give order two and disagree with Stein's certified rank four.
