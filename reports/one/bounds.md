# Checking the three larger coefficients

19 December 2026 · [Question](README.md) · [First choices](plan.md) · [Full output](intervals.txt) · [Trace code](../../experiments/one_traces.c) · [Horner code](../../experiments/long_grid.c) · [Enclosures](../../experiments/one_grid.py)

The three twists are by the primes 23689, 118081 and 132697. They are $1\bmod8$, prime to $N=234446$ and $\chi_d(-N)=+1$. Use the full curve $L$-function. By the [coprime twist formula](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) [TWISTS@2] the conductor is $d^2 N$, the sign is positive and the coefficients are $a_n\chi_d(n)$ for the original $a_n$. Put
$$
c=2\pi/(d\sqrt N),\qquad g(z)=c^{-z}\Gamma(1+z)L(E^d,1+z).
$$
The [rational classes at 17](pair.txt) give rank at least two. The twists have no rational 2-torsion. The [low-order theorem in Wiles, p.4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) [WILES@4] gives $L(1)=L'(1)=0$. Thus $b_2=g''(0)/2=L''(1)/2$. The calculation of the completed coefficient uses no rank upper bound, Selmer lift or finiteness hypothesis.

| $d$ | Outward interval for $b_2$ | Complex order |
|---:|---:|---|
| 23689, first | $[-1.243117,1.229735]$ | Unresolved |
| 23689, refined | $[-0.001884,0.001878]$ | Unresolved |
| 118081 | $[145.759190,196.293512]$ | 2 |
| 132697 | $[173.016558,253.781628]$ | 2 |

## Obtaining the traces

Use $h(4x+20)/16=1-46x+57x^2+4x^3=f(x)$, an invertible change at every odd prime. We use the recurrence and product method of [Harvey and Sutherland II, pp.1, 3–4, 7](https://arxiv.org/pdf/1410.5222#page=4) [HSW2@1,3–4,7] for this one cubic.

For good odd $p$, summing $f(x)^{(p-1)/2}$ over the finite field shows
$$
a_p\equiv[x^{p-1}] f(x)^{(p-1)/2}\pmod p.
$$
The only contributing positive exponent divisible by $p-1$ is $p-1$. Through that degree the coefficients agree modulo $p$ with those of $f^{-1/2}=\sum u_k x^k$ by the binomial expansion. Differentiating gives
$$
2k u_k=\sum_{j=1}^3(j-2k)f_j u_{k-j},\qquad u_0=1,\quad u_j=0\ (j<0).
$$
For the column $2^k k!(u_{k-2},u_{k-1},u_k)^t$, step $k$ multiplies the preceding column by
$$
\begin{pmatrix}
0&s&0\\0&0&s\\4(3-s)&57(2-s)&46(s-1)
\end{pmatrix},\qquad s=2k .
$$
Read the column **before** step $p$. The scaling there is $-1\bmod p$ by Wilson and Fermat. Negate its last entry and take the centered residue. The Hasse bound makes this unique for $p\ge17$. Below 17 the code counts directly. At 117223 the singular cubic count gives the multiplicative trace by the same coefficient identity, checked as $+1$. Use $a_2=-1$ separately.

A product tree on an interval stores the matrix product in application order and the product of odd primes in the interval. Pass the entering vector to the left child reduced modulo its prime product. Pass the vector advanced by the left matrix product to the right child reduced modulo the right prime product. At a leaf of at most 32 steps finish separately modulo each prime. Blocks of 131072 steps share the entering vector modulo the product of the remaining primes. This explains why discarded primes are no longer needed. The first 380000 indices were compared with [direct counts](../../experiments/traces.c). The larger run covers every odd prime through $L=12582912$. The reader independently sieves and checks every expected prime in order and its Hasse bound.

## Grid and analytic tails

Follow the [earlier Mellin and strip estimate](../direction/bounds.md#bounds-for-the-grid) with $t=ce^v$, $H(v)=t\sum a_n\chi_d(n)e^{-nt}$ and $1/c<D=11000000$. Evenness gives $b_2=\int_0^\infty v^2 H(v)\,dv$. Use $v=k/8$ through 21 with weight $k^2/8^3$. The zero node has weight zero. The strip of width one costs at most $96D/(e^{16\pi}-1)$. At $v=21$ the lower bound for $t$ exceeds 100. Thereafter $v^2<5t$, so the positive grid tail is bounded by the integral of $40t^2 e^{-t}$ in $v$, at most $40\cdot101e^{-100}$. Together charge $10^{-9}$.

Write $M=6L$, $q=e^{-t}$. For any cutoff $h\le M$, $R=\lceil\sqrt{4h}\rceil<18000$. The [previous divisor argument](../direction/bounds.md#the-fourier-tail-at-a-node) applies with harmonic sum below 11. In particular the absolute tail after $h$, including $t$, is at most
$$
2R(Rt+11)q^h+2(4h+1+D)q^{4h}.
$$
If $\lceil52/t_{\rm lo}\rceil<L$, use that many signed terms and this tail.

Otherwise use indices through $2L$ with all terms whose prime factors are known. Put zero in the polynomial at unknown primes above $L$. For the error through $M$ charge the following disjoint sets.

* For $n=jp\le M$ with a prime $p>L$, charge $|a_j|\lfloor2\sqrt p\rfloor$. Here $j<6$ and the large prime occurs just once.
* For $2L<n\le M$ with every prime factor at most $L$, charge $|a_n|$ from the Euler recurrence.

Thus every omitted term through $M$ is included once. In blocks of 32768 consecutive indices starting at $L+1$, multiply the mass by $t$ and the upper bound for $q$ raised to the first index. Sum and add the tail after $M$. All powers and products in this charge are rounded up at 128 fractional bits. The printed Fourier charge has the grid weights included.

## Arithmetic precision

Use [the previous outward bounds](../direction/bounds.md#arithmetic-of-the-intervals) for $c$, $t$ and the exponentials with 1024 fractional bits. Round $q$ outward at 64 fractional bits to $q_-,q_+$. The absolute derivative of any retained polynomial is bounded by $4/(1-q_+)^3$ since $|a_n|\le2n$. Charge that times $q_+-q_-$ in both directions.

Evaluate at $q_-$ by integer Horner with 18 fractional bits and signed division truncating towards zero. At $m$ terms the absolute arithmetic error is at most
$$
2^{-18}\min\left(m,\left\lceil\frac{1}{1-q_-}\right\rceil\right).
$$
The code checks $|a_n|\le2^{20}$ on the evaluated range and $1/(1-q_-)\le D+1$. Thus even the pre-multiplication sum in fixed-point units is bounded by $2^{38}(D+1)<2^{63}$. Multiplying by the 64-bit fraction fits signed 128 bits. The coefficient recurrence uses 64-bit products and checks the bound $2n$ before storage. The main enclosures use integer arithmetic. A floating square root for an integer Hasse bound is checked between adjacent integer squares.

For 23689 the first interval loses precision at large $t$. Where at most 100000 terms are needed, repeat the same polynomial with 128 fractional bits and the same $q_-$, allowing $m\,2^{-128}$ for rounding. The Fourier charge stays fixed. This narrows the interval and leaves zero inside. The [first floating sums](plan.md) play no part in any proof.

## Replay

With Python 3.9+, a C compiler supporting signed 128-bit integers and GMP, run

~~~sh
python3 -B experiments/one_grid.py
~~~

The output should match [intervals.txt](intervals.txt). The full run is separate from the standard offline checks. The [controls](../../experiments/test_one_pair.py) include independent small point counts, a rational Horner comparison, an omitted-prime block and rejection of a twist exceeding the grid budget.
