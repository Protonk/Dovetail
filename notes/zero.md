# What kind of problem is this?

18 December 2026 · [The question](../README.md) · [The day Bob wrote four again](recognition.md) · [Ledger](../CLAIMS.md)

**A change explains itself. What could explain the absence of one?**

At [Stein's four](charles.md), Alice has finished. Bob can tell us that today is the last change if he drops to two. If four was already right, he needs some finite evidence that the drop will never happen. This is a recognition problem. The two answers have different kinds of evidence.

## What changes with a rank cap

Temporarily hide the equation. Give the reader just the successive pairs of natural numbers, starting with a finite Bob entry. Alice never decreases, Bob never increases, and both attain finite final values. Date zero counts if there is no change. Ask for the last date of a strict change. Compare *uniform* procedures on all the allowed streams.

Information supplied | Equivalent question about infinite sequences
---|---
There will be finitely many changes | How many positive entries does this sequence of naturals with finite support have?
A numerical bound $K$ on changes, supplied with the input | For each of a given finite list of binary sequences, does a 1 ever appear?
Four forever or one fall to two | Does a 1 ever appear in this one binary sequence?

These are [Pauly and Steinberg's](https://arxiv.org/pdf/1512.03024#page=6) closed choice on the naturals, finite parallel uses of LPO, and LPO, respectively [PSTEIN@6] [PSTEIN@7]. LPO is the limited principle of omniscience. The distinctions are strict for these problems on streams. Here are both directions in each row, using just one call to the indicated oracle and otherwise ordinary computation.

1. Mark each day of change with 1. Given the count, replay to the last required mark, returning 0 for none. Conversely keep Bob at zero and let Alice count the positive entries seen through step $t-1$ on day $t$. Her value on the returned date gives the count.
2. Ask in parallel whether the first, second, through $K$th changes ever occur. Count the yes answers and replay. Conversely, for $K$ sequences, keep Bob at $K$ and let Alice count how many sequences have shown a 1 so far. Read the original sequences through the returned date to recover **which** ones. Simultaneous first hits may cause a single jump. Start before any observations in both constructions.
3. Mark the fall. Conversely release a two on the day after the first 1, if any. A positive last date answers yes. Waiting for a first 1 without the oracle can run forever.

An Alice cap $U$ supplies $K=U-A_0+B_0$ by counting units of improvement. A known Bob floor can be subtracted. The second row still works if the cap itself is the extra input, since the reverse construction has $U=K$. On the actual file, $a=4$ and $b\in\{2,4\}$ leave only the third question. **The cap changes how many questions we can specify in advance. It need not answer the last one.**

The reverse constructions make up histories. They give no reduction to elliptic curves. In particular the actual workers have [a signed equation and mathematical search procedures](arithmetic.md). The [Clay question](finality.md#return-to-clay) requires reaching contact and preventing a crossing for every curve. An algorithm dating possibly unequal pairs would still leave that work.

## A general solution for the reader

Write $x=\widetilde\Lambda''(1)/4$ in the [original normalization](four.md#try-to-spend-it-again). Given shrinking rational intervals for $x$, a nonzero value eventually announces itself. The missing operation is **a search that terminates on every zero and never certifies a nonzero**. Run the two searches together. In computable analysis this is asking whether the zero cases are effectively open in the information the reader gets [PAULY@5].

With arbitrary real inputs this is again exactly one LPO question [PSTEIN@7]. Mark intervals excluding zero. Conversely take $x=2^{-t}$ if the first 1 appears at step $t\ge1$, zero if none does. After $n$ steps without a hit give $[0,2^{-n}]$, then report the exact value on a hit. Testing zero would answer the binary question. The binary entries are observations. No distribution on them is used.

There is a direct way to see the connection to [polynomial degree](https://arxiv.org/pdf/1512.03024#page=13) [PSTEIN@13]. Given a nonzero completed coefficient $c_k$, reverse the first $k+1$ coefficients into $c_k+c_{k-1}X+\cdots+c_0X^k$. Its degree is $k-b$. We know the constant is nonzero. Finding the degree still requires recognizing which of the high coefficients vanish.

Here is an exact form of that requirement for the [interval reader](recognition.md#turn-one-signature-into-a-restriction-on-other-inputs). Charles sends a sequence of finitely encoded messages, one per day including silence. Independently, any truthful nested closed rational enclosures shrinking to the value are legal. There is no equation, timetable for precision or other oracle. On the promised family, a total correct decision procedure exists **if and only if** one can effectively list pairs consisting of a finite Charles record $w$ and a positive rational $r$ with both properties below.

* **Soundness.** Every input matching $w$ with $|x|\le r$ has $x=0$.
* **Coverage.** Every zero input matches at least one listed $w$.

Given the list, keep checking all entries as they appear. A match and a box inside $[-r,r]$ certify zero. Run the nonzero search alongside. Coverage ensures termination on zeros, even if the interval arrived first.

Conversely simulate the procedure on **all** finite message strings, feeding it the same zero intervals $[-2^{-i},2^{-i}]$ on day $i$ every time. Interleave the simulations, suspending each at the end of its supplied record. Whenever it signs zero through day $n$, list the prefix and $2^{-n}$. An input in that box could replay every observation and then refine around its own value. Soundness therefore gives the first property, even though some strings may have no realizations. Running on the prescribed intervals for each true zero gives the second. With a fixed initial box containing zero in its interior, start there and halve a positive rational inner radius thereafter.

Three cautions about this equivalence in ordinary classical mathematics.

* With only one possible message and at least one zero, one listed radius works for the whole family. This explains the [single message at 5](recognition.md#try-one-message-at-5). If there are no zeros, the empty list suffices.
* If Charles reports $n$ and $x\in\{0,2^{-n}\}$, list the radius $2^{-n-1}$ for that message. One rule works even though no common radius does.
* Even a gap on every separate input can be useless. Give the reader a program number $e$. In the preceding construction let the first 1 announce that program's halt. Each message now determines a single real, with computable enclosures. A covering list would decide halting. This example concerns programs. There is no encoding of them as curves here.

The list characterizes the required information. It need not enumerate proofs in any particular formal theory. With the whole equation visible, a [per-equation gap](four.md#the-price-as-a-uniform-question) or any other complete, checkable way to witness zeros suffices. A family of arithmetic identities is one way to get such witnesses.

## An attempt that nearly gives the integer

[Stein, pp.9–11](https://wstein.org/books/bsd/bsd.pdf#page=15) [STEIN@15]–[STEIN@17] takes $F(t)=L(E,1+t)$ and computes

$$
R_F(t)=\frac{F(t+t^2)-F(t)}{tF(t)}\longrightarrow b.
$$

If $F(t)=t^b u(t)$ with $u(0)\ne0$, then $u(t+t^2)/u(t)=1+O(t^2)$. This proves the limit. On our equation Stein gets about $4.00000223$ at $t=10^{-6}$. He explicitly leaves the error to the **limit** open. A bound on the rounding error in this quotient would address a different question.

Try to defeat even exact sampling. Let $S$ contain both $t$ and $t+t^2$ for every one of finitely many positive probes. Set $A=\sum_{s\in S}s^{-2}$ and form two synthetic completed functions

$$
G_\epsilon(z)=9z^4+\epsilon z^2(1+Az^2)\prod_{s\in S}(1-z^2/s^2),
\qquad \epsilon\in\{0,10^{-9}\}.
$$

Their orders are four and two. The factor $1+Az^2$ cancels the unwanted contribution to the fourth coefficient. Both are even and fit the saved second and fourth intervals with $u_2=\epsilon/2$ and $u_4=9/2$. These are exact polynomials with no omitted tail.

They agree at **every sampled argument**. Dividing both by the same nonvanishing completion factor preserves that agreement and their orders. On the polynomials themselves the four quotients at Stein's offsets all round to four. A new probe at $10^{-12}$ separates this pair. Include that probe in $S$ and another pair survives it. These examples test the sampling method. They do not reproduce Stein's numerical table or supply two curves.

## When somebody succeeds

[Gross's example](gross.md) concerns the first derivative on a different curve. A function has three specified zeros and a pole of order three. That exact accounting makes three points add to zero. Gross–Zagier turns their vanishing into vanishing of a derivative. The important change is what the investigator can go looking for.

There is even a second-derivative precedent. [Yun and Zhang, Theorems 1.2 and 1.7](https://math.mit.edu/~zyun/Taylor_Expansion_published.pdf#page=6) [YUNZHANG@3] [YUNZHANG@4] [YUNZHANG@6] [YUNZHANG@8] work over the function field of a smooth proper geometrically connected curve over $\mathbb F_q$ in odd characteristic. They use a geometrically connected étale double cover and an everywhere unramified cuspidal representation of $\mathrm{PGL}_2$. Take $r=2$. The second derivative at $1/2$ of their **normalized quadratic base change** (1.2), times $|\omega_X|/(2(\log q)^2)$, is the self-intersection of a projected Heegner–Drinfeld cycle. Its vanishing is equivalent to vanishing of the class in their quotient. Indeed, the trace of that pairing is positive definite there on the cuspidal part.

Two achievements come apart here. Given the exact polynomial for the unnormalized base change in $q^{-s-1/2}$, one can already test its order at $q^{-1}$ by exact division. The formula identifies **what vanishes geometrically**. It supplies no such cycle on our rational curve.

## What Charles could contribute to such an argument

On Stein's equation set $F(s)=L(E,s)$. For any finite layer $K$ of either [tower at 5 or 7](charles.md#why-the-difference-persists-in-the-towers), let $H(s)$ be the product of the nontrivial twists. In the ordinary normalization $L(E/K,s)=F(s)H(s)$. The file already gives $H(1)\ne0$ and $F(1)=F'(1)=0$. Hence
$$
L''(E/K,1)=H(1)F''(1)=4H(1)x.
$$
The completion used here multiplies $F$ by a unit of value one at the centre. If $H(1)$ vanished, the product could have order four even when $F$ had order two. The towers supply precisely the nonvanishing one would need to **bring a zero back**. They do not supply the zero. Their nontrivial layers have odd degree, and the function-field theorem concerns a different field and a double cover.

**Can we exhibit a finite relation on even one such layer that forces the product's second derivative to vanish?** One implication would settle this file if we found such a relation. A general method must also explain why its search will succeed on every zero in its stated family. These are different demands.

[Exact controls](../experiments/test_zero.py) · `python3 -B experiments/zero.py` · `python3 -B -m unittest discover -s experiments -p test_zero.py -v`
