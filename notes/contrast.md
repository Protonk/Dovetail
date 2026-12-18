# Two checks on the joined paths

18 December 2026 · [What is lost at a cut?](join.md) · [First input](join-input.md) · [Ledger](../CLAIMS.md)

Both curves have sign $+1$. Write $x=\widetilde\Lambda''(1)/4$ with the [same completion](arithmetic.md) and $Z,D^*$ for the [unweighted and centered second moments](paths.md). The computation uses the original model on each curve. The arithmetic identifications, modularity and the bounds on denominators are external.

## A second curve with ten points modulo 5

The [selection](join-input.md) was saved at `3bc779e` before the [first run](join-run.txt). I used no database fields. On $y^2+y=x^3-4x^2$ the discriminant is the prime 997 and $c_4=256$. This gives a minimal semistable equation of conductor 997. The original equation gives $a_2=0$. At odd primes put $u=4x,\ v=4(2y+1)$. Then $v^2=u^3-16u^2+16$ and $du/v=dx/(2y+1)$. Counting the singular fibre gives $a_{997}=1$. At 5 the count including infinity is 10, so $a_5=-4$.

For the [base path calculation](../experiments/join.py) use 160 terms, $c_0=2\pi/\sqrt{997}$ and $q=e^{-c_0}$. Use the rational bounds on $\pi$ from [the companion run](companions.md), integer square roots and alternating exponential bounds of degrees 17 and 16. Products are rounded outwards at scale $10^{16}$. With $q$ rounded up, charge $T=2q^{161}/(1-q)$ for the central sum and $T(161+q/(1-q))$ for $f(i/\sqrt{997})$. The latter lies between $-2.878$ and $-2.877$, forcing sign $+1$ at the Fricke fixed point.

* $L(1)/2\in[-1,1]10^{-6}$. For the period use the [same AGM calculation](charles.md#computing-the-integers) [AGM@18] starting with roots bracketed in $(-1,0),(1,2),(15,16)$. It gives $\Omega^+\in[1.576631,1.576632]$. The [semistable denominator bound](https://arxiv.org/pdf/1608.06423#page=4) [NUMSYM@4] gives $L(1)=0$ since $24|L(1)|<\Omega^+$. Even sign then gives $L'(1)=0$.
* $x\in[872743,928512]10^{-6}$. Use the [termwise bounds](four.md#try-to-spend-it-again) on 269 cells with ratio $65/64$. At the final endpoint $Y\ge64$ charge $T+12e^{-c_0Y}/(1-e^{-c_0Y})$ with the exponential rounded up, since $1/c_0<6$. The included radius is at most $31\cdot10^{-6}$. This gives order two independently of the new quadrature below.
* At denominator 25 take 3200 terms, grouped by residue as in [Charles's calculation](charles.md#computing-the-integers) [NUMSYM@9]. The omitted radius per half before scaling is at most $3\cdot10^{-9}$. For each $z=2\operatorname{Re}\lambda/\Omega^+$ enumerate **all** $2n/d$ in its interval with $1\le d\le24$ [NUMSYM@4]. Every interval isolates one value. Grouping gives $Z=(-4,-4,8,-8,8)$. The signs and the group indices are the ones fixed on [Stein's equation](paths.md#five-columns).

## Measuring the difference and the sum

The new [quadrature](../experiments/contrast.py) uses the sign and Fourier coefficients, with no assumption about the desired zero. Let $v=(-1,-1,1,0,1)$ or $(1,1,1,1,1)$. Each row is fixed by the common reflection $j\mapsto1-j$. Define
$$
c=\frac{2\pi}{25\sqrt N},\quad X=c e^u,\quad
W_n=\sum_j v_j \sum_{a\in C_j}\cos(2\pi na/25),\qquad
F_r(u)=u^r X\sum_{n\ge1} a_n W_n e^{-nX}.
$$
For $r=0,2$ the integral on the real axis is respectively $\Omega^+v\cdot Z/2$ and $\Omega^+v\cdot D^*/2$, by the change of variables $u=\log(25\sqrt N y)$. Reflection gives $F_r(-u)=F_r(u)$ for real $u$. For the first row at $r=2$ the integral is therefore $\Omega^+(D_2^*-D_0^*)$. For the second it is $80x$ by [the shift calculation](join.md#what-remains).

### Why a finite mesh works

Use the trapezoidal sum $h\sum_{k\in\mathbb Z} F_r(kh)$ with $h=1/8$ or $1/10$. There are three separate omitted contributions.

1. **Mesh error.** The Fourier expansion converges normally on compact subsets of $|\operatorname{Im}u|<\pi/2$. Evenness extends there. For $u=t+is$, $t\ge0$, $|s|\le1$, put $b=c e^t$. Since $\cos s>1/2$, $|a_n W_n|\le40n$ and $\sum n e^{-nb/2}=1/(4\sinh^2(b/4))\le4/b^2$,
   $$
   |F_r(t+is)|\le160(t^2+1)e^{-t}/c .
   $$
   The integral of this bound over both halves is at most $1\,920\,000$ since $1/c<2000$. To see the error, periodize $F_r$ with period $h$ and multiply by $h$. Its mean is the desired integral. Each Fourier coefficient of nonzero index $j$ is bounded by $1\,920\,000 e^{-2\pi|j|/h}$ by moving the integration line to imaginary part $-\operatorname{sgn}(j)$. The bound above kills the vertical ends and gives uniform convergence of the periodization. Summing the absolutely convergent Fourier series at zero gives error at most $3\,840\,000/(e^{2\pi/h}-1)<10^{-12}$.
2. **Ends of the mesh.** Keep $|kh|\le12$. For $t\ge12$, $b>80$ since $e^3>20$. On the real axis $|F_r(t)|\le80t^2 b e^{-b}$. This majorant is decreasing. Both omitted sums together cost at most $160\int_{80}^{\infty} b^2e^{-b}\,db<10^{-24}$, using $t<b$ and $dt=db/b$.
3. **Series at each node.** With $X$ enclosed by $[l,h_1]$, keep $m=\min(M,\lceil35/l\rceil)$, where $M=50000$ on Stein and $3200$ on 997. Put $q=e^{-X}$. Charge
   $$
   40h_1\frac{q^{m+1}}{1-q}\left(m+1+\frac q{1-q}\right)
   $$
   before multiplying by the mesh weight $h(kh)^r$ and doubling for $k>0$. This uses the geometric sum for $nq^n$. The implementation rounds $q$ and $q^m$ upwards separately.

For the retained terms, enclose $e^{-h}$ by alternating polynomials of degrees 17 and 16. Power it to $|k|$ and invert the endpoints to form $X$. Take $d=1+\lceil h_1\rceil$, bound $e^{-X/d}$ the same way and raise to $d$. Accumulate powers with directed rounding at $10^{-16}$. Group by residue modulo 25 before multiplying by the [cosine boxes](charles.md#computing-the-integers). The printed intervals include rounding and all three omitted contributions. The printed radius accounts for the three omissions alone.

### What can be signed

The [first weighted run](contrast-run.txt) reports in trillionths. On Stein the total is in $[-270492,270484]10^{-12}$. Divide by 80. The resulting $x$ interval lies inside $[-3.4,3.4]10^{-9}$ and still straddles zero. Retain the [earlier interval](four-run.txt) as well. On 997 the same total is strictly between 72 and 73, consistent with the independent calculation of $80x$. Substituting the factor for 389a1 would give $44x$, excluded on 997.

Run `python3 -B experiments/join.py` for the 997 data. Run `python3 -B -m unittest discover -s experiments -p test_join.py -v` for the shift, weights and controls. Run `python3 -B -m unittest discover -s experiments -p test_charles.py -v` to regenerate both weighted rows on both curves alongside the original coefficients. That check also repeats Stein's difference at mesh $1/10$ and compares with the exact unweighted zero. The unweighted test on 997 encloses $12\Omega^+$. An asymmetric row is rejected. All checks run under `./scripts/check.sh`.
