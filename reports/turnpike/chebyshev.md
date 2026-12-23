# What can a single jump tell us?

22 December 2026. A control for the instrument. [Before the run](chebyshev-before.md) · [First output](chebyshev.txt) · [Before changing one value](point-before.md) · [Second output](point.txt).

Give a reader **every** Chebyshev coefficient of the increasing step at zero. At $x=63/64$ ask for the value of its polynomial interpolant on the 65 equally spaced points of $[-1,1]$. One entry on the sample sheet can move the answer by more than $2\cdot10^{15}$. Which entry?

## Two readers and the same probe

Take $H_0(t)=1$ for $t>0$, zero otherwise. Put $H_1(0)=1$ and keep every other value. Both are increasing in the weak sense. All their Chebyshev coefficients agree. With $t=\cos\theta$, these are cosine integrals and a single value has zero weight. Each reader knows in advance that the source is one of the two functions.

One reader sums the first $n$ coefficients, degrees zero through $n-1$. For these steps the next coefficient vanishes, so this also gives the projection through degree $n$. The other interpolates on $n+1$ equally spaced sites, degree at most $n$. Compare at the same $x_n=1-1/n$. Below, the projection column gives a **value**. Both error columns give **interpolated minus true**. At the probe the truth is one.

| $n$ | Projection of either | Error for $H_0$ | Error for $H_1$ |
|---:|---:|---:|---:|
| 8 | 1.02534 | 1.13400 | −0.82980 |
| 16 | 0.98226 | 64.2633 | −55.8137 |
| 32 | 1.00179 | 995150 | −931153 |
| 64 | 0.99834 | $1.04024\cdot10^{15}$ | $-1.00724\cdot10^{15}$ |

These are rounded. [Replay the intervals](../../experiments/point_value.py) with `python3 -B experiments/point_value.py`. Neither degree nor a change of basis accounts for the different possible answers. Even if the projection reader receives **every later coefficient**, the choice at zero remains free. A single question about the value at zero settles the interpolation bill.

Here is the exact price. Let $n=2m\ge2$. In grid units the probe is $n-1/2$ and the sites are $0,\ldots,n$. The cardinal weight of site $i$ equals

$$
w_i=\frac{\prod_{j=0}^{n}(n-1/2-j)}
{(n-1/2-i)(-1)^{n-i}i!(n-i)!}.
$$

Only the central sample changes. The separation between the two readings is therefore

$$
|w_m|=\frac{\binom{2n}{n}\binom{n}{m}}{4^n(n-1)}.
$$

A free numerical estimate costs half this separation in worst absolute error. If the estimate must be the answer from one possible source, it costs the whole separation. If the value at zero can be any number in $[0,1]$, the midpoint is attainable. This is the same change in the price of a witness that occurs for a mark on a ruler.

Both errors grow. The signed errors are $-\sum_{i=0}^{m}w_i$ and $-\sum_{i=0}^{m-1}w_i$. Through $m$ the weights alternate with strictly increasing magnitude. Each partial sum has the sign of its last term. The first error has magnitude at least $|w_m|-|w_{m-1}|\ge |w_m|/(m+1)$, by the ratio of successive terms. The second has magnitude at least $|w_{m-1}|/m$ by the same argument, including $m=1$ directly. The ratio $|w_{m-1}|/|w_m|=m(m-1/2)/((m+1)(m+1/2))$ tends to one. The largest binomial coefficient in a row is at least the row sum divided by the row length. Thus these lower bounds grow exponentially.

## What is shared

Fix one point and one linear rule reproducing constants. List the sites in increasing order. Insert the probe with weight $-1$, combining coincident entries. Call the resulting signed weights $r_i$. They sum to zero. For a cut at site $j$ let $S_j=\sum_{i\ge j}r_i$. This is precisely the signed **error** of the rule on the unit step beginning there. For arbitrary data,

$$
\sum_i r_i f_i = \sum_{j>0} S_j(f_j-f_{j-1}).
$$

Expand the right side and telescope. The greatest absolute step error times the sampled total variation bounds the absolute error. On increasing data in $[0,1]$ the bound $\max_j |S_j|$ is sharp, because a maximizing step belongs to the class. [StepResponse.v](../../Dovetail/StepResponse.v) proves the finite identity, the variation bound and the equivalence between bounding all such data and bounding the single steps. `sr_sharp` works even without the zero-sum condition, charging the initial value against a baseline of zero.

The continuous version uses the signed measure of the reading minus a unit atom at the probe. For an absolutely continuous $f$ on $[-1,1]$, substitute $f(t)=f(-1)+\int_{-1}^t f'(s)\,ds$ and exchange integrals. For a finite signed measure $\nu$ of total mass zero the error is $\int_{-1}^1 \nu([s,1]) f'(s)\,ds$. An individual discontinuity needs its convention at the cut. A sample there distinguishes $[s,1]$ from $(s,1]$. This step is an argument on paper.

**Why count the signs?** On arbitrary data in $[0,1]$, a row of reading weights $w_i$ summing to one can exceed one by exactly $(\sum_i |w_i|-1)/2$. Put ones on positive weights and zeros on negative weights. Yet $3/4,-1/2,3/4$ on three ordered sites has all its tail sums between zero and one. All increasing unit data stay in range. The alternating input $(1,0,1)$ gives $3/2$. For a fixed function the increments and the signs both matter.

## Where the two phenomena part company

**A jump and a cutoff.** We use the first-kind basis $T_j(\cos\theta)=\cos(j\theta)$. For even $n$, at $x=\sin u$ the partial sum for the jump is

$$
P_{n-1}H(x)=\frac12+\frac2\pi\sum_{\substack{1\le j<n\\j\ {\rm odd}}}\frac{\sin(ju)}j.
$$

Integrate $\cos(j\theta)$ from zero to $\pi/2$ to get the coefficients. The derivative in $u$ is $\sin(nu)/(\pi\sin u)$. The first peak occurs at $u=\pi/n$. The midpoint sums there tend to $1/2+\operatorname{Si}(\pi)/\pi$, where $\operatorname{Si}(\pi)=\int_0^\pi \sin t\,dt/t$. The excess over one approaches about 0.08949. The point of measurement approaches the jump. At the remote probes $x_n$ in the first table, geometric summation and the decreasing $1/j$ bound the omitted odd tail by $2/(\pi(n+1)x_n)$ for the full value. The series there converges to one. Compare the [Brown notes on Gibbs overshoot](https://www.cfm.brown.edu/people/dobrush/am34/maxima/ch5/gibbs.html).

Keep exactly the same coefficients and average the $n$ partial sums ending in degrees zero through $n-1$. Each mode now has multiplier $1-j/n$. The convolution kernel on the even periodic extension is $|\sum_{j=0}^{n-1}e^{ijt}|^2/n$ against $dt/(2\pi)$. It is nonnegative and integrates to one. No range violation is possible. This is Fejér averaging, a deliberate change of rule.

**A smooth function and a grid.** Keep $f(x)=1/(1+25x^2)$ and degree $n$ fixed. Compare interpolation on equally spaced sites and on $y_j=\cos(j\pi/n)$, both including the endpoints. The function has no jump. The error at $x_n$ in the next table uses the remote probe $1-1/n$, independent of either grid. The two jump columns still use the first peak location $\sin(\pi/n)$.

| $n$ | Jump, partial sum | Jump, averaged | Smooth error, equally spaced | Smooth error, cosine extrema |
|---:|---:|---:|---:|---:|
| 8 | 1.092113 | 0.884167 | −0.880668 | 0.034428 |
| 16 | 1.090142 | 0.886192 | −10.2174 | 0.003262 |
| 32 | 1.089653 | 0.886684 | −2962.82 | −0.000165 |
| 64 | 1.089531 | 0.886807 | $-5.12652\cdot10^8$ | $1.91184\cdot10^{-7}$ |

Run `python3 -B experiments/chebyshev.py`. For each equally spaced row the direct interpolation error, the sum of step responses times the actual smooth increments, and the following independent formula agree **exactly**. On the four grids tested, the largest absolute step error occurs for the strict jump at zero. We have made no assertion that it always maximizes.

Write $\omega$ for a polynomial with simple roots at the nodes and degree $n+1$. For even $n$ and a symmetric grid, $1-(1+25x^2)I_nf(x)$ is even, of degree at most $n+2$, and vanishes at the nodes. It must be a multiple of $x\omega(x)$. At $z=i/5$ its value is one. Hence

$$
I_nf(x)-f(x)=-f(x)\frac{x\omega(x)}{z\omega(z)}.
$$

The code uses rational $t=x^2$ and $z^2=-1/25$. For the equally spaced grid the product is proportional to $t\prod_{j=1}^{n/2}(t-(2j/n)^2)$. For cosine extrema use $(t-1)xU_{n-1}(x)$. The sequence $v_j=xU_{2j-1}(x)$ starts at zero and $2t$, with $v_{j+1}=(4t-2)v_j-v_{j-1}$. No rounding of cosine nodes is involved.

The two smooth columns have different limits. For cosine extrema, $|(x^2-1)U_{n-1}(x)|=|\sin\theta\sin(n\theta)|\le1$ on the interval. At the pole use $U_{n-1}((w+w^{-1})/2)=(w^n-w^{-n})/(w-w^{-1})$ with $w=i(1+\sqrt{26})/5$, of magnitude greater than one. The error decays geometrically. For equally spaced sites the monic product at the probe has magnitude $(2/n)^{n+1}(2n)!/(2\cdot4^n n!)$. Stirling gives limiting log magnitude per degree $\log 2-1$. At the pole the corresponding limit is the Riemann integral $\tfrac14\int_{-1}^1\log(y^2+1/25)\,dy$. Subtracting gives

$$
\lim_{\substack{n\to\infty\\ n\ {\rm even}}}\frac1n\log|I_nf(1-1/n)-f(1-1/n)|
=\log 2-\tfrac12\log(26/25)-\tfrac15\arctan 5>0.
$$

Thus the smooth error grows exponentially at these probes. Compare [Trefethen's guide, §§4.1 and 4.7](https://www.chebfun.org/docs/guide/guide04.html). Expressing an equally spaced interpolant in Chebyshev coordinates preserves every value of that polynomial.

## A Chebyshev fold puts the smooth example in the step theorem

[Prediction](fold-before.md) · [Exact replay](../../experiments/fold_steps.py) · [Outward bounds](fold.txt). Run `python3 -B experiments/fold_steps.py`.

The smooth target rises and falls. Fold once by the second Chebyshev polynomial,

$$
s=-T_2(t)=1-2t^2,\qquad f(t)=g(s)=\frac{2}{27-25s}.
$$

Now $g$ is increasing, with values in $[1/26,1]$. Every unit step $1_{s\ge c}$ pulls back to a central interval $|t|\le\sqrt{(1-c)/2}$. The single step at $s=1$ asks for the value at zero alone.

Suppose $n=2m$ and the grid is symmetric with $2m+1$ distinct sites. There are $m+1$ distinct folded sites. Interpolate the paired data as a polynomial in $s$ of degree at most $m$ and substitute $s=1-2t^2$. The result has degree at most $2m$ and agrees at every original site, so it is the original interpolant. Conversely every even polynomial of degree at most $2m$ has this form. Trying one indicator at a time proves that the new weights are exactly the sums of the paired old weights. An odd addition such as $t$ defeats the premise. The two sites of a pair would request different values.

Equal spacing folds to $1-2(j/m)^2$ for $0\le j\le m$. The cosine extrema fold to cosine extrema again since $-T_2(\cos\theta)=-\cos(2\theta)$. In either case the finite step theorem now prices the error of an increasing target on the folded sites with the folded probe inserted. This is an exact reduction, without fitting a discontinuous approximation to the smooth function.

**Two receipts.** At $n=64$ the worst step on the folded equally spaced grid is at $s=1$. Its signed error is about $-2.04748\cdot10^{15}$. The largest individual term after multiplication by the corresponding increment of $g$ is at $s=127/128$, the interval $|t|\le1/16$. The positive terms sum to about $3.73472362\cdot10^{14}$, the negatives to $-3.73472874\cdot10^{14}$. With exact fractions their sum is about $-5.12652\cdot10^8$. The control recomputes the reduced weights independently at every site. A bound on possible steps and the bill paid by a fixed smooth function answer different questions.

Changing coordinates alone preserves the answer. Changing which sites are equally spaced changes the instrument.

## Precision and status

The finite interpolation computations use exact fractions. For the jump sums the code encloses $\pi$ by Machin's formula using consecutive alternating partial sums for the arctangents. For the sine at the lower argument $s$ it uses Taylor through degree 30, remainder at most $s^{31}/31!$, plus the full uncertainty of the argument. Tables above are for orientation. The saved files round outward with the indicated denominators. There are no omitted data sites. The discarded modes are part of the experiment. Only the finite step theorem has been kernel checked here. The limits, integral argument and interval construction are supplied mathematics and executable controls.

The two failures now have one finite question in common. **Which cuts can this reader afford, and what does the target actually spend at each one?**
