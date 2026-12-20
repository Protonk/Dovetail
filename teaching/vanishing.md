# Why would the second derivative vanish on 234446.a1?

**Conditional answer.** The proposed [Theorem 1.2](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2) needs only three independent points to force $L''(E,1)=0$. We have four. The one use of that external implication is displayed below. The rest of the first calculation can be checked without the new paper.

## Start with the points

Keep the equation $E:y^2+xy=x^3-x^2-79x+289$ and the points $P_i=(-10,7),(-9,19),(-8,23),(-7,25)$ in that order. The group at 3 has order seven. Good reduction is injective on rational 2-torsion there, so there is none. By finite generation the torsion group has odd order and maps to zero modulo doubles.

At 17, 5 and 11 read a point modulo the doubles of the corresponding finite group. The four rows acting on its coefficients modulo two are

$$
1001,\qquad 0111,\qquad 0110,\qquad 0011.
$$

At 17 use the roots 0 and 12 of the cubic in the [sign calculation](../paper/which-ten.md#1-one-sign-at-each-prime). At 5 and 11 use 1 and 10. This is a direct calculation of four homomorphisms. For a check using the actual groups, [enumerate the doubles](../experiments/which_ten.py) or use [the triangular table](../paper/which-ten.md#how-many-directions-are-there).

A relation modulo torsion has all four readings zero. Adding rows two and three gives the fourth coordinate. Now rows one, four and three give the first, third and second. So all coefficients are even. Divide the relation by two in the torsion-free quotient and repeat. No nonzero integer vector is divisible by every power of two.

**Stop earlier.** Already on $P_1,P_2,P_3$, using the first three rows would give $100,011,011$ and fail. Use $P_1,P_2,P_4$ instead. The three rows become $101,011,010$. They suffice. Equivalently the first three rows of the paper's triangular table use $P_1,P_2,U$. This proof needs only 17 and 5, plus the torsion check at 3. No claim that these points generate the whole group is involved.

> **External implication, removable.** [OAIRANK@2] Theorem 1.2. If $m$ rational points are independent modulo torsion, then in $L(E,1+z)=\sum c_jz^j$ every $c_j$ with $0\le j<m$ vanishes. We have read this implication and are treating it as a hypothesis.

Apply it with $m=3$. Now $L''(E,1)=2c_2=0$. With all four points we also get $c_3=0$. Independently our quartic estimate gives an upper bound of four for the order, so the latter application gives order **exactly four** without Theorem 1.3, a rank upper bound or a finiteness assertion about $\mathcal X$.

The full Euler product here includes 2 and 117223. The factor taking it to Wiles's version is $(1+2^{-s})(1-117223^{-s})$, nonzero at 1. Our function $g(z)=(2\pi/\sqrt{234446})^{-z}\Gamma(1+z)L(E,1+z)$ has multiplier 1 at zero. Multiplication by a unit preserves order. Equality of quadratic coefficients for $g$ and $L$ additionally uses the lower vanishings. The functional equation has sign $+1$ for $g$. Oddness of an index by itself gives no cancellation for the uncompleted series.

### Remove the displayed implication

The low-order theorem on [Wiles p.4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) and two directions give $c_0=c_1=0$. The even sign and [quartic estimate](../notes/four.md) $g^{(4)}(0)/4!>8$ leave $\rho=2$ or $4$. The [saved enclosure](../notes/strip.md) for $g''(0)/4$ is $[-1503655355748,1503655355747]10^{-280}$. It uses $2^{-1024}$ units, step $1/80$, 960 positive nodes, Fourier cutoff $\lceil650/t\rceil$ with zero terms for $t\ge650$, outward rounding, Fourier tails and at most $1500000000001$ final units of $10^{-280}$ for discretization and omitted grid. We have not tightened it. Both $9z^4$ and $10^{-270}z^2+9z^4$ pass those displayed local tests. They are controls on the inference, with no claim that they are elliptic $L$-series.

## Start at the zero and go backward

Write $a=\rho$. It suffices to rule out $a\le2$. Suppose the paper's real score $\mathcal Q$ for scale $L$ and auxiliary choices $x$ satisfies the following two conditions for **the same** exceptional set and velocity laws.

1. Eventually every permitted choice has $\mathcal Q(L,x)>5/2$.
2. If $a\le2$, arbitrarily late there is a permitted choice with $\mathcal Q(L,x)\le5/2$.

Take one of the late choices after the first guarantee starts. That contradiction is the entire last step. [CommonEstimate.vanishes](../Dovetail/CommonEstimate.lean) implements it on integer stages with the comparison supplied as a predicate. [The client](../clients/Client/CommonEstimate.lean) also shows the error in moving the cutoff inside the choice. If “good” means $x<n$, every fixed $x$ is eventually good, but $x=n$ escapes every time.

**Where the two readings meet.** [OAIRANK@17] Theorem 2.8 asserts the much stronger $\liminf_{L\to\infty}\inf_x\mathcal Q(L,x)\ge r$. Our three directions give the first condition. On [p.21](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=21) the mean over layouts tends to $a$. If $a\le2$, eventually the mean is less than $5/2$, giving the second condition. This uses that an average cannot undershoot every value. It needs no random sampling.

There is a weaker independent target worth keeping. Retain the paper's analytic mean identity conditionally. To exclude two it would be enough to obtain a lower bound $2+\epsilon$ on that **same mean** along an unbounded sequence, for one fixed $\epsilon>0$. Merely exceeding two by a quantity tending to zero is insufficient. We have no arithmetic estimate of this strength.

## How much survives specialization?

| Work required | What can be done here | Where the release goes further |
|---|---|---|
| Rank lower bound | The rows above prove it. The rational vectors in the [first experiment](first.md) preserve their identities. | The declared [pointRank](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/EllipticRank/Statement.lean#L20) uses module rank. A Lean instantiation still needs an elliptic model and actual independence in its point group. |
| Translate one rational direction | On the plane cubic a line $uX+vY+wZ$ through $Q$ imposes one linear equation. At $O$ it is $v=0$, at $P_1$ it is $-10u+7v+w=0$. Choose primitive integral coordinates. Their normal lengths are $1$ and $\sqrt{150}$, already different. | [OAIRANK@4] and Chs.4–5 pass to flags (nested spaces of sections), canonical heights, growing division fields and translations on a common space. These two planes give no asymptotic height bound. |
| Two estimates on one array | In the leading terms of the introduction the extra copy costs $2r$ and the local calculation permits $r+\mathcal Q$. Subtracting would give the lower bound. | Proposition 3.1 starts on p.21. Chs.4–7 must supply both estimates on the **same** changes of height, including local overlap and uniform errors. This is the main missing arithmetic step here. |
| Prime powers at this curve | [Two graphs](joint.md) computes the first two powers at 13 and 19 by enumeration. | Ch.2 uses all required powers and unbounded primes. At good primes put $A(p^j)=1+p^j-\#E(\mathbb F_{p^j})$. The normalized sum is $-2L^{-2}\sum_{p\nmid N,\ j\ge1,\ p^j<e^L}(L-j\log p)A(p^j)\log p/p^j$. Its limit is itself an external analytic input [OAIRH@3]. |
| Identify the mean | For a single trace-zero recurrence one step shifts $U_nU_{n+1}$ to its negative because $U_{n+2}=-U_n$. This remains true after applying the same odd clipping function at both ends. | The laws in §2.1 have normal marginals of variance 2 and a recurrence, without stipulated independence across primes. At trace zero, matching the clipping rules and averaging over cuts and origin are substantive steps. Proposition 2.16 and [OAIRH@981] control the truncations and omitted prime. No uniform measure on rational points is being taken. |
| Last comparison | Our Lean module checks the implication once the two tests are supplied. | [EllipticRank.upper](reading.md#what-did-the-sources-actually-say) exports the forward bound. We have not identified Lean equivalents for every intermediate printed estimate. |

The exceptional set and laws in Theorem 2.8 precede the prime $P$, origin, mesh, cuts, cell choices and allowed $\eta$. Fixing our curve lets constants depend on it. These choices still vary. [What did the bit at 59 decide?](origins.md) tests the independent uniform shifts on p.18 and the weaker comparison that would suffice.

**Do we have to know the whole group?** The printed proof starts with lifts of a basis of the free quotient. [Two triples](third.md) show exactly where the third direction is needed. The rounding bound works for a fixed independent family, even when its subgroup misses halves of its own elements. The [formal construction](../reports/third-direction/source.md) accepts any such family. [Following three directions through Chapters 3–7](three-labels.md) separates the checks we can do from the external comparison we would still need. The reverse construction in Chapters 8–15, the general finiteness manuscript and the general leading term can all be left out of the inference.

For the [twist by 118081](../paper/which-ten.md#13-back-to-13), two known directions and an independent nonzero quadratic enclosure already meet at two. The interesting later comparison runs backward from vanishing to a pair and asks which joint observations that pair would supply. Existence of two independent points alone does not specify a basis modulo doubles.
