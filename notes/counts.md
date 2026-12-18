# Where the halves in the twists come from

18 December 2026 · [Audit](without.md) · [Arithmetic setup](delay.md#the-arithmetic-input) · [Reader](appointments.md)

There are two unrelated series of halves in the earlier work. One specified a reader's purchases. The other came from a theorem counting twists. The reader never receives a random twist. We must still inspect the proof that supplies its rivals.

## How little the obstruction needs

For each finite set of coefficient moduli, places and required depths, one rank-zero match on those observations suffices. For the earlier price proof we used a more specific assertion, a match **of each prescribed height**, including height zero. Neither proof requires a frequency for the hidden input. One could keep the observation argument and state the required existence assertion separately. [Reader.obstructionByStage](../Dovetail/Reader.lean) does that.

There is a useful control in a different family. In the [odd-prime example](small.md#odd-prime-reader), pool the finite set of primes, multiply the distinct primes to get $M$, and use $y^2=x^3-x+M^2$ against $y^2=x^3-x$. The explicit point and its double supply the required positive rank against a rank-zero reference. No choice of a typical curve is involved. This construction does not preserve the 389a1 twist or Selmer requirements.

## Count the comparison objects

In the even alternating case of [Smith II, pp. 9–10](https://arxiv.org/pdf/2207.05143v2#page=9) [SMITH2@9] [SMITH2@10], distinguish matrices in a fixed basis over $\mathbb F_2$. There are $L_n=2^{n(n-1)/2}$ alternating forms on an $n$-space. The upper triangle determines the rest. For $n=2$ the only choices are the zero matrix and the matrix with both off-diagonal entries 1. Their kernel dimensions are 2 and 0. Neither matrix makes a decision for an actual curve.

Write $U_n$ for the number of nonsingular forms in even dimension. Then $U_0=1$ and
$$
U_n=(2^{n-1}-1)\,2^{n-2}U_{n-2}.
$$
Fix a nonzero first vector $e$. Its pairing must be a nonzero functional vanishing on $e$. For each such functional choose one vector $f$ on which it takes value 1 and complete $e$ within the kernel to a basis of that kernel. The $n-2$ pairings of $f$ with the added vectors are free. Adding suitable multiples of $e$ to those vectors kills these pairings without changing the form among them. Nonsingularity reduces to nonsingularity there. There is no extra factor for the auxiliary choice of $f$.

For kernel dimension exactly 2 the count is
$$
V_n=\frac{(2^n-1)(2^n-2)}6\,U_{n-2}.
$$
Choose the kernel plane, then a nonsingular form on the quotient. Counting independent ordered pairs as distinct planes would count each kernel six times. Thus along even dimensions
$$
U_n/L_n\longrightarrow u=\prod_{k\ge1}(1-2^{1-2k})\ge1-\sum_{k\ge1}2^{1-2k}=\tfrac13,
\qquad V_n/L_n\longrightarrow\tfrac43 u .
$$
The displayed lower bound holds for every partial product. No numerical truncation is used.

The imaginary matrix in [Smith II, Proposition 10.4, p. 58](https://arxiv.org/pdf/2207.05143v2#page=58) [SMITH2@58] also admits a direct calculation. Count pairs consisting of a form and an ordered $m$-tuple in its kernel, first by forms, then by tuples. If $d(v)$ is the dimension spanned by a tuple, then
$$
\sum_T 2^{m\dim\ker T}=\sum_{v\in(\mathbb F_2^n)^m} L_{n-d(v)} .
$$
The form descends to the quotient by the span. A repeated vector imposes no second independent constraint. This replaces the finite expectation step. It does not identify any collection of twists with these forms.

## The indispensable comparison

Keep the hypotheses for 389a1 in [steps 1–6](delay.md#the-arithmetic-input), including the even parity, $S_3$ action and trivial local conditions at the prescribed places. Fix all places and the modulus **before** increasing the height bound. Let $T(H)$ count the admissible favored characters in this locally prescribed family up to the norm of the product of ramified primes outside the fixed set, bounded by $H$ [SMITH2@6] [SMITH2@7] [SMITH2@8]. Count characters once. Varying an integral presentation can produce many equations for one character.

Write $T_h(H)$ for the count with $h$ initial 2s followed by all zeros. Height $h$ here is the bag length, distinct from the bound $H$ on characters. [Theorem 2.14](https://arxiv.org/pdf/2207.05143v2#page=10) [SMITH2@10] [SMITH2@12] is the external comparison. For fixed $h$, it gives limiting ratios $u$ at zero and $(4u/3)2^{-h}$ at $h\ge1$. The latter uses $h-1$ stays and one drop between the two matrix possibilities. In particular the integer inequality
$$
4\cdot 2^h T_h(H)>T(H)
$$
holds for all sufficiently large $H$ for that fixed specification. The denominator grows without bound by the permitted prime twists in the setup. This gives more than the single witness needed. No usable threshold in $H$, simultaneous bound in $h$, or interpretation as odds on a chosen model follows here. The [enumeration](delay.md#from-fixed-requests-to-a-reader) can check a candidate through $h+1$ with the stated finite descent algorithms. Its termination still spends the existence assertion.

**Failed shortcut.** Merely listing the two matrices at level 2 gives no reason that either transition occurs among the particular curves after imposing local conditions. A list of objects all mapped to the zero matrix would have the very same two available matrices. The nontrivial comparison with actual twists is exactly where this shortcut fails.

## Inside the imported argument

* [II, pp. 50–52](https://arxiv.org/pdf/2207.05143v2#page=50) [SMITH2@50] [SMITH2@52] introduces independent uniform variables on a finite set, a Gaussian comparison and a procedure selecting components of twists. These steps estimate how many twists meet selection conditions. In our application the module calculation already makes every admissible twist favored. I have not established which of the other estimates can be dispensed with in proving the special case.
* [II, pp. 60–62](https://arxiv.org/pdf/2207.05143v2#page=61) [SMITH2@60] [SMITH2@61] [SMITH2@62] selects a representative uniformly **among elements with a fixed first rank** and controls failures of readiness for higher work. Replacing this by one vote per grid class could change the result. Each class contributes as many elements as it contains. The first-rank count and bounds on unsuitable classes do different jobs.
* There is an edition trap. II v2 pp. 56 and 60–62 refers to Theorem 4.16 of I. [I v1, p. 28](https://arxiv.org/pdf/2207.05674v1#page=28) does have the grid theorem there. In our pinned [I v2, pp. 31–32](https://arxiv.org/pdf/2207.05674v2#page=31) [SMITH1@31] [SMITH1@32], 4.16 is a heuristic. The theorem for ready grid classes is **4.18**, with Definition 4.19. The numbering mismatch gives no reason to replace that theorem by the heuristic or to reject II's statement.

I did not reconstruct the full arithmetic proof without probabilistic auxiliaries. Under a rule excluding even those auxiliaries from upstream proofs, the assertion about matching twists stays an explicit external input. The deterministic reader proof, the finite matrix counts and the limit reconstruction from residues can be checked independently.

The pinned copies of I and II are arXiv:2207.05674v2 and 2207.05143v2, dated 8 February 2023. Printed and PDF page numbers agree for the passages above. For the online v1 comparison printed and PDF p. 28 agree. No edition pin changed. Replay with `./scripts/read SMITH1 32`, `./scripts/read SMITH2 10`, `./scripts/read SMITH2 58` and `./scripts/read SMITH2 61`. The [finite controls](../experiments/test_appointments.py) enumerate forms through dimension six in even dimensions. No curve data are inferred from that enumeration.
