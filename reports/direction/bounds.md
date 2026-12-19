# Which of these twists have order two?

19 December 2026 · [Selection](plan.md) · [First enclosure](wide.txt) · [Final enclosure](moments.txt) · [Program](../../experiments/twist_moments.py)

Use the [fixed model](../../paper/which-ten.md#2-a-restriction-on-every-rational-point) of conductor $N=234446$ and root number $+1$. For the five rows below $d$ is positive squarefree, $d=1\bmod 8$, $\gcd(d,N)=1$ and $\chi_d(-N)=1$. The [coprime twist formula, p.2](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) [TWISTS@2] gives conductor $Nd^2$, sign $+1$ and coefficients $a_n\chi_d(n)$. We use the elliptic curve centre 1. With $c=2\pi/(d\sqrt N)$ put
$$
g(z)=c^{-z}\Gamma(1+z)L(E^d,1+z),\qquad b_j=g^{(j)}(0)/j!.
$$

| $d$ | $j$ | Lower bound on $b_j$ | Upper bound | Consequence |
|---:|---:|---:|---:|---|
| 89 | 0 | 10.083282 | 10.083283 | order 0 |
| 489 | 0 | 4.108761 | 4.494702 | order 0 |
| 249 | 2 | 52.755996 | 52.755997 | order 2 |
| 409 | 2 | 53.468435 | 53.468626 | order 2 |
| 921 | 2 | 45.997443 | 47.236513 | order 2 |

For the last three rows, the [two rational classes](README.md#checking-the-points) give rank at least two, since the twists have no rational 2-torsion. By the [low-order theorem in Wiles, p.4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) [WILES@4], neither order zero nor order one is possible. Thus $b_2=L''(E^d,1)/2$ for these three curves. This is the sole use of the points in the order calculation. No Taylor estimate containing zero is used to prove exact vanishing. The first two rows have $b_0=L(E^d,1)$ and rank zero by the same theorem.

## Bounds for the grid

Use the [Mellin integral](../../notes/arithmetic.md) and [strip argument](../../notes/strip.md#an-error-bound-for-the-infinite-grid). Write $t=ce^v$, $H(v)=t\sum_{n\ge1}a_n\chi_d(n)e^{-nt}$. Then $b_j$ is the integral over the real line of $v^j H(v)/j!$. Fricke gives $H(-v)=H(v)$. For $j=0,2$ sum on the grid $v=k/8$, $0\le k\le128$. The weights for $j=0$ are $1/8$ at zero and $2/8$ elsewhere. For $j=2$ they are $k^2/8^3$.

* **Discretization.** On the lines $|\operatorname{Im}v|=1$, using evenness and the bound $|a_n|\le2n$ as in the strip calculation gives $|H(v)|\le 8\cdot78000e^{-|\operatorname{Re}v|}$ since $c>1/78000$ and $\cos 1>1/2$. The integral of the modulus with the polynomial factor is at most $48\cdot78000$ on either boundary, using $|u+i|\le |u|+1$. Shifting each nonconstant Fourier mode of the periodization to the appropriate boundary bounds the grid error by $96\cdot78000/(e^{16\pi}-1)$.
* **End of grid.** At $v=16$, $t>100$. For $v\ge16$, $v^2<3t$ by the initial values and logarithmic derivatives. Use $|H|\le8te^{-t}$. The decreasing majorant for both sides together is $48t^2e^{-t}$. Its integral from 16 is at most $48\cdot101e^{-100}$. The two grid charges together are less than $10^{-10}$, using $\pi>3$ and $e>5/2$.

## The Fourier tail at a node

Take $m=\min(380000,\lceil52/t_{\rm low}\rceil)$ and $R=\lceil\sqrt{4m}\rceil\le1233$. The Euler recurrence and Hasse bound give $|a_n|\le \sqrt n\,\tau(n)$, where $\tau$ counts positive divisors. Through $4m$ use $\tau(n)\le2\sum_{k\le R,\,k\mid n}1$. Summing over multiples of $k$ above $m$ gives
$$
t\sum_{m<n\le4m}|a_n|e^{-nt}
\le 2Rt e^{-mt}\sum_{k\le R}\frac{1}{1-e^{-kt}}
\le 2R(Rt+9)e^{-mt}.
$$
Here $1/(1-e^{-x})\le1+1/x$ and the harmonic sum through 1233 is at most $1+\log 1233<9$. For $n>4m$ sum $2n e^{-nt}$ exactly and use $t/(e^t-1)\le1$. After multiplying by $t$ this costs at most $2(4m+1+78000)e^{-4mt}$. The displayed Fourier cost in the run is the sum of these two bounds with the grid weights, rounded up.

## Arithmetic of the intervals

The [prime counts](../../experiments/traces.c) use first and second differences on $h$. The [Euler recurrence](../../experiments/companions.py) uses $a_2=-1$, $a_{117223}=1$ and treats both primes as multiplicative. Then multiply by the quadratic character. At indices sharing a factor with $d$ the result is zero.

Enclose $c$ using integer square roots and the [Machin bounds](../../experiments/companions.py) for $\pi$. Enclose $e^{1/8}$ once, propagate $t$ with 1024 fractional bits, and take outward reciprocals of the [exponential intervals](../../experiments/strip.py) for $e^t$. Round $q=e^{-t}$ outwards to 128 fractional bits. Use the upper endpoint in both Fourier tail bounds, with powers rounded up by repeated squaring.

Horner evaluation at the lower endpoint rounds down by less than $m$ units of $2^{-128}$. The absolute derivative of the finite polynomial in $q$ is bounded by $2\sum_{n\ge1} n^2 q^{n-1}\le4/(1-q)^3$. Multiply the interval width by this bound at the upper endpoint and allow it in both directions. Multiply by the interval for $t$ allowing either sign. The first run used $4\cdot78001^3$ throughout. It left all three quadratic intervals unresolved. Using the local value of the same bound fixes the loss at large $t$. No change to the twists, signs, grid or term limits was needed.

The printed endpoints are rounded outwards to millionths. The full interval uses the unrounded finite sum, Fourier tail and grid charges. Replay with `python3 -B experiments/twist_moments.py`.
