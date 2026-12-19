# Choosing a common sign by hand

18 December 2026 · Inputs fixed before the finite calculation · [Gu and Iskander, v4, Lemma 5.5, print and PDF 15–16](https://hexagonmath.org/pdf/2612.02573v4#page=15) [GU4@15] [GU4@16]

Test one completely multiplicative sign $e$, with $e(1)=1$. Use the following four sums $Q_j=\sum_{n\in I_j}w_j(n)e(n)$, in order.

Interval | Weight
---|---
$32\le n<64$ | $1$
$32\le n<64$ | $(-1)^n$
$32\le n<64$ | $i^n$
$41\le n<53$ | $1$

Score the four together by $\sum_j |Q_j|^4/(\# I_j)^2$. Expand each fourth power. A tuple with product $m$ has label $s$ when $m/s$ is a square and $s$ is squarefree. Allow each tuple $1/\lfloor\sqrt{s}\rfloor$ times its normalization. All weights have modulus one.

Keep $s=1$ separately. Group the rest by the largest prime dividing $s$. Visit primes below 64 in increasing order. Take $+1$ if the actual contribution of that entire group with this choice is at most its allowance, otherwise take $-1$. Use $+1$ for unused primes. Record the decisions, actual sums, score, allowance and the all-positive comparison. Exact integer and rational arithmetic, no omitted terms. This exercises the finite selection rule, with no analytic kernel or elliptic curve.
