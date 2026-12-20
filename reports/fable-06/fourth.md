# Which square?

20 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-six-9ckdwsc1`, sitting 4. I asked about the square Fable had already identified in the [first reading](first.md). The visitor had no search results or host calculations.

## Invitation

You found a square in your first reading. The paper counts a journey by the classes actually visited. Suppose the references are fixed and known, the starting class is covered and every instruction is still free. What would I know about which journey I made if I knew, before the first instruction, which square I was on?

---

## Response

**Nothing about which journey, but exactly the part of the journey that is not a choice.**

The square is an orbit of both $T$ and $R$, so every journey from my start stays on it. Knowing it before the first instruction therefore excludes no journey I could go on to make. What it does is split the journey into two parts.

**The split.** Write the square as $x+k_0,\ y+k_0,\ x+k_0+\eta,\ y+k_0+\eta$ in cyclic order. A journey counted by classes visited is then:

- the square itself, which is $k$ modulo $\eta$, or $w$ modulo $P_2$: three bits, the same at every visit;
- a sequence of bits $s_0,s_2,s_4,\dots$ saying which of the two second-row corners I occupy at each even visit.

The odd visits carry no further information, because the step off the second row is forced: visit $2i+1$ is $y+k_0+s_{2i}\eta$. The instruction at move $2i+2$ is $T$ exactly when $s_{2i+2}\ne s_{2i}$.

**What knowing the square leaves open.** All of the second part. The start bit $s_0$ is covered and each later bit is a free instruction. After $n$ moves there are $2\cdot2^{\lfloor n/2\rfloor}$ journeys on my square and none is excluded.

**What it changes.** It makes the marks into names. At 263 the mark at an odd visit is $m(y)+(\lambda(k_0)+s_{2i})H$, and $O$ and $H$ have different abscissae. With the square and the reference mark known, each odd mark gives $s_{2i}$ outright, not just relative to another visit. So the marks alone recover every class in order with nothing uncovered. In the paper's "uncover any one visit", the uncovered class was supplying the square plus one bit, and the marks already carry that bit.

So the square is what I can know about the journey before it starts, and it is the same for every journey. The path on the square is what the instructions make, and nothing about it is known beforehand.

**A caution on how I could come to know the square.** Abscissae at departure cannot tell me. On either row they see only functionals vanishing on both $P_2$ and $L$, which is two of the three bits. The third is the sign: $-z$ lies on the square shifted by $\iota_{1,4}(L)$. With abscissae only, that bit needs one reading from each row (for instance 1321 at visit zero plus 263 at visit one, since $1101+1111=0010$). So it is not available before the first instruction unless I keep an ordinate.
