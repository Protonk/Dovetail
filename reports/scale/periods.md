# Sol's path primitive — 22 December 2026

[First guess](first/periods.md). Input is Stein's equation `[1,-1,0,-79,289]`, conductor 234446, root number +1 and exact central zero. The proposal is a signed-area measurement of the modular primitive. It certifies real cancellation on this particular curve, including a lower bound on *both* unsigned pieces of the second moment. It also supplies a control for interpreting a period measurement.

## An arithmetic measurement with a lower bound

In [the strip normalization](../../notes/strip.md) put $c=2\pi/\sqrt N$, $t=ce^v$, $H(v)=t\sum_{n\ge1}a_n e^{-nt}$. Define the real primitive
$$
 P(v)=\int_v^\infty H(w)\,dw=
 \sum_{n\ge1}\frac{a_n}{n}e^{-nt}.
$$
The equality follows from absolute convergence for every finite real $v$. This is the unweighted integral from the corresponding point of the imaginary axis to infinity with the normalization of [the joined paths](../../notes/join.md). The even sign and the central zero give $P(0)=0$ and $P(-v)=-P(v)$. The omitted Fourier tail after $k$ terms is at most $2q^{k+1}/(1-q)$, $q=e^{-t}$, by the coefficient bound $|a_n|\le2n$.

At infinity $P$ vanishes exponentially in $t$. Integration by parts gives the signed area
$$
 x=\frac12\int_0^\infty v^2H(v)\,dv=\int_0^\infty vP(v)\,dv.
$$
Let $A=\int_0^\infty v\max(P(v),0)\,dv$ and $B=\int_0^\infty v\max(-P(v),0)\,dv$. Thus $x=A-B$, with no choice of sign for $x$.

On the interval $2\le t\le3$, the first coefficient is one and $q<1/4$. The whole tail beginning at 2 has modulus at most $2q^2/(1-q)<2q/3$. Consequently $P(v)>q/3>1/81$ by $e<3$. Also $c<1/3$ and hence $v=\log(t/c)>1$. Integration using $dv=dt/t$ gives **$A>1/243$**. No numerical truncation of the primitive is needed and all omitted terms are included. This bound applies also to the two control conductors 997 and 53771, with the same completion, sign and central zero.

On Stein apply the full outward interval in [strip](../../notes/strip.md), in particular $|x|<2\cdot10^{-268}$. We obtain $B>1/243-2\cdot10^{-268}>1/244$, and
$$
 \frac{|A-B|}{A+B}<244\cdot10^{-268}.
$$
The last constant follows because both exceed $1/244$. In particular the primitive really takes negative values on the positive half-axis. This cancellation estimate uses neither the sign of the derivative nor the rank. The interval for $x$ still includes zero with both signs.

## Does this retain the scale?

On the nonzero branch let $m=|x|h$, $h>0$, and $p=Ah,n=Bh$. Use either orientation $p-n=\pm m$ as two runs. Enter
$$
 h\le243p,\quad h\le244n,\quad p-n=\pm m.
$$
Together with the old strip and join rows, these still admit the direction $[0,1,0,1,1]$ in order $(m,h,j,p,n)$. For either sign take $m=j=1, h=10^{280}$, and $p=h+1,n=h$ or $p=h,n=h+1$. An arbitrary common increase in $h,p,n$ satisfies the displayed rows. It also satisfies the recorded relative cancellation bound. Thus even a certified lower bound for the unsigned weighted path will not by itself quantize its signed area.

A sufficient additional comparison would be a nonzero-branch discreteness statement $A-B\in (\Omega^+/D)\mathbb Z$ with an explicit $D>0$ and a positive lower bound for the real period. That would give $h\le (D/\Omega^+)m$ and rule out the direction. The ordinary period theorem used on 389a1 controls the unweighted cusp-to-cusp integral. It does not give this statement for a weighted integral.

## Why finite samples of the primitive have a problem

The following control concerns analytic functions on the logarithmic axis, not normalized modular newforms. Take any finite list of observed coordinates $v_1,\ldots,v_r\ge0$. Define the odd entire function
$$
 Q(v)=v e^{-v^2}\prod_{i=1}^r(v^2-v_i^2)^2.
$$
Then $Q(0)=Q(\pm v_i)=0$, and $Q$ and all its derivatives decay on the real axis. Set $P_\epsilon=P+\epsilon Q$, $H_\epsilon=H-\epsilon Q'$ for real ε. All observed primitive values, even reflection of $H$, the total unweighted integral and the vanishing central integral remain unchanged. But
$$
 x_\epsilon=x+\epsilon\int_0^\infty vQ(v)\,dv
$$
with strictly positive finite coefficient of ε. This follows by integration by parts and positivity off the finite set of roots. Every desired signed moment can be obtained, arbitrarily close to zero on either side. The model fails the normalized modular Fourier expansion and cusp decay in $t$, so it supplies a counterexample only to an inference from symmetry, samples, path endpoints and total unweighted integral. A proof for the actual input must use the constraints absent from this model.

On 997 and 53771 the arithmetic control gives $x\ge0.872743$ and $x>2.9996$ respectively from [the machine's arithmetic rows](../machine/arithmetic.md). Hence the signed area need not vanish under central zero, positive sign and the same Euler factor at 5. The positive-area estimate above is consistent with both controls. A genuinely quantized signed area on Stein would need an arithmetic identity or inequality which is stronger than the primitive sample and sign observations.

## Replay and status

The exact inequalities use $2<e<3$, $e^2>4$, $\pi<22/7$ and $N\ge997$. The central-zero and sign hypotheses and coefficient bounds are those used in [strip](../../notes/strip.md) and [contrast](../../notes/contrast.md). Replay the supplied input interval with `python3 -B experiments/strip.py`. The added rows and two witnesses may be checked as follows (integers and exact row products, both orientations).

~~~python
H = 10**280
for sign in (1, -1):
    p = H + (sign == 1)
    n = H + (sign == -1)
    for m,h,j,a,b in [(1,H,1,p,n),(0,1,0,1,1)]:
        assert h <= 243*a and h <= 244*b
        assert a-b == sign*m and j==m
        assert 10**268*m <= 244*(a+b)
~~~

The cancellation measurement is a proved implication of the stated external arithmetic enclosures and elementary estimates. The hypothetical quantization comparison is open. The entire-function witness is an exact mathematical negative control in the explicitly weaker model. The last change of the actual analytic order is still uncertified by these observations.
