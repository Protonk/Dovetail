# Which two events? · 23 December 2026

The opening observations below were made in conversation with the [previous recurrence](../../experiments/cut_prices.py) at 87d6d67. This records them before a second implementation and an attempt at a finite proof. There is no new blind sitting.

* Keep every cut at every positive even degree, including P. Keep the signed central weight as the common unit, take prediction less truth and report **all** indices of largest absolute charge. Compare the Runge function with the same function raised at zero alone by $1/100$. I found the same sets up to half-degree 139 and then seven against zero. I checked through 500. Above that, try a Lipschitz bound of five on the original rises. The only messages are integral Chebyshev coefficients and winning indices. Do not send point samples, heights of the peaks or the prediction.
* At half-degree 128 my five sets are singletons. For the cusp $1-|t|$, quadratic $1-t^2$, Runge, quartic $1-t^4$ and flat $1-\max(t^2-1/4,0)$ I got 0, 8, 6, 13 and 64. Test $2j^2/m$ against $p-1$ for $1-|t|^p$, $p>1$. The polynomial examples should cancel exactly when the degree suffices. Try a tie and a rule that resolves ties too early.
* In units $25/m^2$ after removing the central weight, put $B_j=(2j+1)t_j$, $t_0=1$, $(m+j)t_j=(m-j)t_{j-1}$. Then $(m+j)(B_j-B_{j-1})=2(m-2j^2)t_{j-1}$. Lean checked this identity in isolation. Try to bound $(2j^2-m)^2$ by a constant times $m$ for every actual winner. The existing proofs do not give that bound.
* Sample the Chebyshev crest with angular spacing $\pi/N$ for $N=n,n^2$. Keep the coefficients fixed. On the lantern use even $n$, $m=n^3$ and stop at strip $n^2$. Check the nine-unit verdict for each ruler. Try stopping earlier as a control.

## A second wager before the polynomial search

Require continuity, strict radial decrease, a shared range $[0,1]$, the full readings up to half-degree $M$ including probes and all Chebyshev coefficients through degree $N$. Fix $G=1-t^4$ once. With $z=t^2$, put $D=z\prod_{a}(1-z/a^2)\ T_L(1-2z)$, one factor per distinct positive sample or probe radius $a$ (include 1). Take $2L>N+2+2\#\{a\}$. Try $F=G-\epsilon D$. The factor following $z$ has value one at zero. Predict that a small positive rational $\epsilon$ preserves strict decrease and gives folded limits 1 for $F$ and 3 for $G$ while every supplied observation agrees. Equality $2L=N+2+2\#\{a\}$ should leak a coefficient.

First try $M=2,N=5,L=7,\epsilon=1/8$ and bisect the allowance if a derivative test fails. Check positivity in Bernstein form on dyadic subintervals. Try the two stopping strips $n,n^2$ in the same lantern.

## After the first replay

At half-degree 32 both polynomial winners were 8. At 64 they were 3 and 9. Check every intervening half-degree. Look for a large single retreat of the first index and for the earliest disagreement and any reunions. Check the two failed derivative attempts at $z=1/64$ (already positive derivatives in a hand check). Keep the price of one more coefficient, one more reading and the net bill separate. The time range of this second replay is 1 through 128.

Correction after [reading the individual columns](return.txt). I read the flat or power column incorrectly at 32. The pair at 32 is 8 and 6. At 63 it is 13 and 9. At 64 it is 3 and 9. Check both latter rows directly by the unpaired Lagrange products and bound the lead over every rival. Use millionths of the greatest magnitude as a relative unit.

## How much degree does the author need?

Use the same four radii and modes 0 through 5. With even polynomials, six coefficients are already forced by four values and three even modes if the tests have sufficient rank. Try exactly seven coefficients (degree twelve) and then eight. Factor out $H(z)=z(1-4z)(1-16z/9)(1-z)$. Predict the first kernel at degree fourteen. If its linear term survives, scale it against $G$. Check the rank and save the null vector before drawing any conclusion about finality.

The count in the question is loose. There are seven scalar conditions on the even polynomial. The [calculation](degree-first.txt) fixes all seven coefficients through degree twelve.
