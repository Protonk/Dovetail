# What the two searches had earned

19 December 2026, Pacific time. “Independent” below means independent of importing the December OpenAI results. The [paper](../paper/which-ten.md) credits the earlier mathematics, external calculations, visiting readers and other investigations on which it draws.

## Which copy?

There are two different answers to “when it appeared”. All times in this table are UTC on **20 December**.

| Event | Time | Immutable record |
|---|---|---|
| Last local commit by committer time preceding the public PR | 01:14:06 | [1cc3f65](https://github.com/Protonk/Dovetail/tree/1cc3f650f3f5fa98a83f8d08372f41f07f790b4b) · tag `at-rank-pr-2026-12-19` |
| Release commit, then opening of [PR 10](https://github.com/openai/math/pull/10) | 01:14:40, 01:18:51 | [da599f2](https://github.com/openai/math/commit/da599f2cecbc41da346df8a6f7af76ef37f27771) |
| Paper given to the visitors | 01:40:45 | [6c736d1](https://github.com/Protonk/Dovetail/tree/6c736d14cfc94eead5fbf26987d973cf8dfc50f9) |
| Last Dovetail commit before we learned of the release | 01:56:19 | [fff7676](https://github.com/Protonk/Dovetail/tree/fff767673a74aa25d35598819caeb18bc76703d8) · tag `independent-2026-12-19` |

These times establish neither first public availability nor priority. [Between the two tags](https://github.com/Protonk/Dovetail/compare/1cc3f65...fff7676) came the reader exercises and proof revisions, typesetting, abstract and the host's five-place investigation. The two full source trees have Git IDs `a224c9f1ea98b817fa32500b725a31dff41ae283` and `63022689e37bf4650c306880e1c12a0426352b0d` respectively. [Selected SHA-256 records](hashes.txt) travel in a flat copy. To replay either version without changing this checkout, substitute its tag below.

~~~sh
dest=$(mktemp -d)
git archive independent-2026-12-19 | tar -xf - -C "$dest"
(cd "$dest" && ./scripts/check.sh)
~~~

The last independent check passed 283 Python tests plus the local Lean audit. Its [ledger](https://github.com/Protonk/Dovetail/blob/fff767673a74aa25d35598819caeb18bc76703d8/CLAIMS.md), [source manifest](https://github.com/Protonk/Dovetail/blob/fff767673a74aa25d35598819caeb18bc76703d8/sources/manifest.json) and [questions](https://github.com/Protonk/Dovetail/blob/fff767673a74aa25d35598819caeb18bc76703d8/RETURN.md) are frozen with the experiments. The subsequent adversarial responses are later evidence.

## What survives if we take the new papers away?

* **At four primes.** [§§1–3](../paper/which-ten.md#1-one-sign-at-each-prime) use local characters, a cubic Kummer representative and reciprocity to exclude half of 86,400 records. Integer combinations of four displayed points attain the remaining 43,200. No upper bound on rank enters that construction. The separate rank cap uses the descent, the integral basis and ideal computations, including the [31 witnesses](../paper/which-ten.md#thirty-one-witnesses). The four local directions supply the lower bound. Thus $r=4$. They need not generate the integral Mordell–Weil group.
* **The complex calculation.** The low-order theorem quoted by Wiles excludes orders zero and one. The root number is $+1$. [The quartic estimate](../notes/four.md) and [the quadratic interval](../notes/strip.md), using modularity, Euler data, the functional equation and explicit tails, leave $\rho\in\{2,4\}$. In particular the narrow interval still straddles zero. [The paths](../notes/paths.md) do not give the required exact cancellation. A finite set of local signs proves no such cancellation either.
* **Other inputs.** [389a1](../notes/389.md) is a worked meeting at two. On [118081](../paper/which-ten.md#13-back-to-13) the two rank witnesses, the transported Selmer space, explicit covers and higher pairing calculations give rank two and the 2-primary group $(\mathbb Z/4)^2$. A separate nonzero quadratic enclosure gives order two with the low-order theorem. Through 8 we know the rational first classes. The request $O,O,(4,0)$ at 5, 19, 13 still admits 2,048 entries through 16. Through 32 all fifteen remaining records are attained. A different request can pass every power of two and fail at three. No general test of full records follows.
* **General conditional results.** [§§8–9](../paper/which-ten.md#8-who-chooses-the-three-primes) recover rank from the maximum simultaneous dimension with the rational 2-torsion correction, using Kummer theory and Chebotarev. The finite witness need not come with a stopping date. [§13](../paper/which-ten.md#when-does-agreement-certify-the-rank) proves the equivalence of a meeting and primary finiteness for the indicated twist family given effective fixed descents. [Lean coverage](../paper/README.md#which-parts-are-in-lean) is narrower than the mathematical paper.
* **Still owed independently.** Neither general rank inequality, primary finiteness in general, nor a proof that a third independent point forces a quadratic zero on this one curve. Even after the rank-four result, we lacked the implication from the rational count to analytic order. On the twists a nonzero quadratic coefficient would have to exclude enough directions. [Which of twelve?](../paper/which-ten.md#12-which-of-twelve) gives an exact finite question. Its analytic premise remains an obligation. The leading coefficient formula is a separate question.

## Why try undecidability?

[Our first account](../notes/archive/first.md) already knew the conditional algorithm. The wager was that neither side could tell when the last improvement had happened, even with the whole equation in hand. One can find a point whose absence was previously consistent with every observation. A real number can remain in every shrinking interval around zero without any interval certifying equality. This made late changes worth trying to force. We varied [what a reader could see](../notes/delay.md), [which dates it could name](../notes/appointments.md), and [which branches survived](../paper/which-ten.md#how-many-entries-can-we-make).

We learned to keep the equation available. Hiding it and defeating a restricted reader proves no impossibility for an algorithm given the equation. No reduction from an undecidable set was obtained. In ordinary classical mathematics either of the [two proposed termination arguments](computing.md), with its effective inputs, would defeat the wager. Neither concerns independence from a chosen formal theory.
