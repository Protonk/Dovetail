# What did Bob learn on the day he wrote four again?

18 December 2026 · [After Opus and Sol](../reports/opus-sol-01/README.md) · [The two dates](finality.md) · [Ledger](../CLAIMS.md)

**Could Charles leave every possible history of Bob's number intact and still teach him to date his last revision?**

Yes, if Bob keeps the evidence that failed to move his number.

## Give both readers the same intervals

Start on Bob's first four, day 0. Grant the even sign, the central zero and a nonzero fourth derivative. Write $x=\widetilde\Lambda''(1)/4$ in [the saved normalization](four.md#try-to-spend-it-again). If $x=0$ Bob stays at four. Otherwise he drops to two as soon as his accumulated enclosure excludes zero. In either case the file stays open. Fix Alice at a certified four so that Bob's date is also the pair's date.

For the experiment allow every real $x$ in the saved interval $I_0=[-221871,221871]10^{-6}$, tails included. For instance the even polynomials $9z^4+2xz^2$, $z=s-1$, have precisely this second quantity $x$ and fourth quantity $9/2$. These are synthetic. Any nested closed rational intervals containing $x$ and shrinking to it are allowed, with repetitions. There is no deadline for a given accuracy.

Give one reader an extra theorem on day 0. Take $g=10^{-6}$ and promise

$$x=0\quad\text{or}\quad |x|\ge g.$$

**This promise is invented.** The saved precision supplies no such theorem. The later intervals below are invented too.

Day | Interval seen by both | Number written by both | What can the reader with the promise sign?
---|---|---|---
0 | $I_0$ | 4 | Nothing yet
1 | $[-g,g]$ | 4 | Nothing yet. Both endpoints are possible.
2 | $[-g/2,g/2]$ | 4 | Last revision on day 0
3 | $[-g/4,g/4]$ | 4 | Same date. Keep the evidence.

Continue halving forever. Without the promise, after **each** finite prefix a small nonzero $x$ inside the last box can copy the prefix and then be enclosed away from zero. No sound signature on this run ever arrives. With the promise, even a different schedule must eventually license the signature if $x=0$.

At the outset both readers allow **exactly the same complete histories of the number**. Four forever is possible with $x=0$. For any day $d>0$, repeat $I_0$ until day $d$, then report $[g,2g]$ and shrink to $g$. This realizes a first fall to two on any chosen day in both files. These exhaust the possibilities. Even the joint list of possible final numbers and dates is identical.

A reader seeing just the numbers cannot benefit from the extra theorem here. Every finite string of fours still permits a fall tomorrow. The useful observation on day 2 is an interval that **failed** to prove nonvanishing. The promise changes what can follow that observation. A compulsory rate of refinement would change the experiment. For example, width below $g$ by Friday forces every fall under the promise to occur by Friday.

## Turn one signature into a restriction on other inputs

Now consider Bob alone. Fix a family with the same sign, central zero and nonzero fourth derivative. Let $C_i(E)$ be Charles's message on date $i$, including any silence. The reader gets the dated messages and Bob's intervals, with no equation, hidden label or other trace of the calculation. The messages on each input are fixed independently of which honest intervals are released. To sign four is to be right on **every** allowed continuation of the observed record.

Take a true zero and a run with zero strictly inside every interval. Suppose the reader signs after seeing a finite record through $n$. Write $I_n=[l,r]$. Then necessarily

$$
\forall E'\ \text{matching Charles through }n,\qquad
x(E')\in I_n\ \Longrightarrow\ x(E')=0.
$$

Indeed, a rival in $I_n$ can reproduce every earlier interval by nesting. It can then refine around its own value. The same signature would have been made on that rival. Conversely the displayed implication and the record through $n$ suffice to sign.

So one successful signature gives a **reusable exclusion**. Set $\delta=\min(-l,r)>0$. Every matching input with a nonzero value has $|x(E')|>\delta$. Throw away Bob's timetable. On any matching zero input, wait for both the messages and an interval contained in $[-\delta,\delta]$. That suffices to sign even if this interval arrived before the last message. On nonzeros the ordinary search eventually finds two.

The [Lean proof](../Dovetail/Recognition.lean) separates finite use, the equivalence at a nested prefix and reuse at the later of the two evidence dates. It takes honesty, nesting and extension of truthful prefixes as hypotheses. In this interval model an extension exists by taking successively finer rational enclosures of the rival and intersecting with the last box. A singleton $[0,0]$, perhaps obtained by intersecting two one-sided reports, can certify directly and yield no positive radius. A prescribed calculation might also forbid copying a prefix.

This is a statement about possible records. If a sound procedure actually signs, its run gives the rational radius and the finite list of messages to check. The procedure's soundness justifies reuse. Mere existence of an exclusion supplies no way to find or verify it. A search waiting for an unproved exclusion can run forever on a zero. Compare [the uniform zero test](four.md#the-price-as-a-uniform-question).

## Even a complete identification can arrive too late

Give input 0 value zero and input $j>0$ value $g/2^j$. Charles reports 0 until day $j$ and then reports $j$ forever. Input 0 gets only zeros. The complete messages distinguish all inputs. Yet on the zero run with intervals of radius $g/2^n$ at date $n$, input $n+1$ still fits both records through $n$. No finite prefix suffices. [Delayed in Lean](../clients/Client.lean) checks both assertions. In [Sol's polynomial exercise](../reports/opus-sol-01/README.md#follow-up-by-codex) one can even keep the entire character axis fixed and let the positive second coefficient tend to zero.

## What would count on a curve?

On [Stein's equation](charles.md) the lower bound $b\ge2$ already follows in two ways. The period argument kills the constant and the sign kills the odd indices. Also, the independent points give $a\ge4$, whereas $b\le1$ would imply $a=b$ [WILES@4]. Withholding only the period argument would leave that second route. A fall to two is already recognizable. Four remains open.

The actual workers know the equation. If it is included in Charles's message, matching can reduce to a single input, for which existence of some gap is automatic. The missing work is to **produce and justify** one. No pair of matching curves or new bound on the complex order has been found here.

## Try one message at 5

Keep only Charles's first congruence $L_5(T)\equiv T^4\bmod (5,T^5)$ with [his period, branch and generator](charles.md#from-integers-to-coefficients). Consider semistable curves over $\mathbb Q$ with good ordinary reduction at 5, integral series in this normalization, sign $+1$, central zero and nonzero fourth completed derivative. Use each curve's own conductor in the [same complex normalization](four.md#try-to-spend-it-again). Impose no conductor cutoff. Leave Alice's points out of the filter. A congruence alone does not give Charles four exact zeros.

> Among curves giving that message, is zero separated from the **nonzero** values of $x(E)$? Does some rational $\delta>0$ work throughout, or for every $m$ is there a curve with that message and $0<|x(E)|<2^{-m}$?

The two alternatives for existence are exhaustive in ordinary classical mathematics. A usable bound requires a proof and a value. The second alternative would defeat a finite signature on an interior zero run **if there is a zero in the class** and only this message and the intervals are visible. Stein's membership supplies no proof of that zero. Requiring four independent points in the filter would make even one nonzero example a counterexample to rank BSD.

Erase the congruence and ask again. If the same proof works, identify what Bob could have done alone. There is an [actual precedent at index zero](389.md) using a denominator and a period. The corresponding step at index two is missing.

[Exact controls](../experiments/test_recognition.py) · `python3 -B -m unittest discover -s experiments -p test_recognition.py -v` · `./scripts/check.sh`
