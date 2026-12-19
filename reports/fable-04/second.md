# What matters at 5?

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-four-1fejamo3`, sitting 2. The visitor received only the agreed question after the [first account](first.md). We preserved the reply before our next message.

## Invitation

What is the least we would need to learn from the nonvanishing of the complex quadratic coefficient to distinguish 118081 from 341929 in the way that matters at 5, and would we have learned anything about \(V\) in the process?

---

## Response

**Short answer:** the least is one bit, and it is a statement about Selmer corank, not about rank. On every route I can name, learning it settles V completely; only the bare logical minimum leaves V untouched.

## What separates the two twists

At the five primes, in the 2-Selmer group and at the first lift, the two curves are identical. Both have S = P₄ and T = P₁+P₄ rational, and both read c = 0, so 5 is the only candidate prime.

Rational classes must be killed by every functional that vanishes on R_d. The functionals vanishing on S and T form a 2-dimensional space: {0, c, φ, c+φ}, where φ reads 0 on U and 1 on V. The annihilator of R_d is a subspace of it, which gives five cases:

| Annihilator of R_d | R_d | Rank | Does 5 see only doubles? |
|---|---|---:|:---:|
| everything | ⟨S,T⟩ | 2 | yes |
| {0, c} | ⟨S,T,V⟩ | 3 | yes |
| {0, φ} | ⟨S,T,U⟩ | 3 | no |
| {0, c+φ} | ⟨S,T,U+V⟩ | 3 | no |
| 0 | W | 4 | no |

The twist by 341929 is the last row. What matters at 5 on 118081 is exactly "c lies in the annihilator", the first two rows.

## What the nonvanishing would have to deliver

- **Rank ≤ 3 is not enough.** "Order two forbids rank four" leaves rows 3 and 4 alive. No statement about the Mordell–Weil rank short of rank ≤ 2 does the job.
- **Selmer corank ≤ 3 is enough.** Suppose b₂ ≠ 0 gave only this: not all sixteen classes lift forever, so some class fails at some depth. Your proposition then finishes the work. At the first decrease the alternating form has even rank, the dimension drops from four to two, W_{n+1} = R_d, and the surviving functional is forced to be c.
- **So the minimum is one failed lift**, of any class at any depth: B_n(U,V) = 1 for some n ≥ 2. That is strictly less than what BSD supplies, and it has the shape of Kato's theorem (order of vanishing bounds a Selmer corank) with the complex function in place of the p-adic one, at p = 2.

## What this says about V

- **Through a failed lift: everything.** The form is nondegenerate on ⟨U,V⟩, so V and U+V are excluded with U. The functional that excludes U is pairing against V, and by alternation the functional that excludes V is pairing against U. This mechanism cannot remove one without the other.
- **Through the bare bit "c kills R_d": nothing.** Row 2 survives. But there all sixteen lift forever, so Ш contains a copy of ℚ₂/ℤ₂ through U, and no pairing at any finite level can certify the exclusion. The rank is 3 with sign +1, against parity.

So the question "allow V" differs from "rank two" only in a world where the 2-part of Ш is infinite. I see no source for the bare bit other than the failed lift, though I cannot rule one out.

## One test to add

The needed implication, read backwards, says that U rational with 17 filled forces b₂ = 0. The twist by 341929 is exactly such a case, and the paper makes no claim about its complex order. An interval for b₂(341929) that contains zero, as on 23689, would not prove anything, but one that excludes zero would refute the whole programme.
