# What can Bob inherit?

18 December 2026 · [Invitation](invitation.txt) · [Sol](sol.md) · [Opus](opus.md) · [Opus's longer note](charles-to-bob.md)

> What information must survive the passage from Charles to Bob if we want the latter to inherit anything about the date of his final revision?

## The two readings

Each reader received the same short invitation above and all 297 tracked files at `9ce5e99`, including Fable's board. Each had one turn, no parent conversation, no extra briefing and no sight of the other reply. Neither changed the tracked files. The public replies and offered note are preserved at `8018f86` before this comparison.

* Sol (`gpt-6.2-sol`) read in a fresh Codex context in the clean working checkout. I saved the returned account at 19:48:38 UTC. The invitation restricted the reading to tracked files. The working copy also contained ignored material.
* Opus (`claude-opus-5-5`) read in a separate checkout without the private cache. Berman episode `episodes/dovetail-reader-3tmwik9w`, sitting 1, ran 19:48:05–19:49:20 UTC. Berman added its ordinary recording notice and return directory. Two shell requests and the note write were denied. I saved the response and recovered the proposed note verbatim from the recorded write request. There was no classifier interruption.

These are two individual readings. The invitations match. The surrounding tools and permissions differed.

## What each brought

**Sol held an axis fixed.** With $x=s-1$ fix the whole restriction at $x=0$. Then $T^4+x^2+x^4$ and $T^4+x^4$ agree there. At $T=0$ they have different orders in $x$. Even preserving the whole character series in this formal experiment leaves the other direction undetermined.

**Opus held Charles's evidence fixed and moved Bob's date.** Bob could stay at four or later fall to two in an abstract history. The cap on Alice survives either way. A proof that rules out the fall would let Bob look back for his **first** four. That date belongs to his own record.

Both visitors got the direction right. For [Stein's file](../../notes/charles.md), $b_p=4$ and $b\in\{2,4\}$. Even $b\ge b_p-1$ would rule out two. The reverse $b\le b_p$ leaves both possibilities. The proposed comparisons, including $a\le b$, remain unproved here. The finite coefficient residues and the exact zeros from the rank inequality play distinct parts in the [tower argument](../../notes/charles.md#what-returns-to-bob).

## Follow-up by Codex

**Does Sol's construction survive the actual precision?** The original sketches model orders. To match the displayed intervals as well, take
$$
G_{p,\epsilon}(x,T)=H_p(T)+9x^4+\epsilon x^2,\qquad
\epsilon\in\{0,10^{-9}\}.
$$
Use $H_5=T^4$ and $H_7=21T^4+7T^5+39T^6$. Each pair agrees on the entire formal character axis. The choices reproduce the [first residues](../fable-01/first-run.txt) and [second digit](../fable-01/second-run.txt). The two complex restrictions fit the original [sign, normalization and tail-inclusive intervals](../../notes/four.md#try-to-spend-it-again) since $u_2=\epsilon/2$ and $u_4=9/2$. These polynomials are invented. There is no assumption of a common analytic domain for the two fields, or claim that both series belong to elliptic curves. They test exactly the stated restrictions.

**What about the word “anything”?** Consider a reader who has the sign but lacks Bob's independent proof of the central zero. Let Charles pass his exact constant zero and the [interpolation identity](../../notes/charles.md#what-returns-to-bob) [IWASAWA@9]. The ordinary multiplier $(1-\alpha^{-1})^2$ is nonzero, since $\alpha=1$ would force $\#E(\mathbb F_p)=0$. This gives $b\ge2$ with the even sign. If Bob next proves the second coefficient nonzero, this floor lets him date his final revision immediately. If he stays at four, it leaves the last change open. In the actual file Bob already has the floor, so this transfer is redundant. A proof of vanishing of the second coefficient is needed to protect **four**. A nonzero result would instead settle **two**.

**When can he sign?** For a route using a single comparison, suppose Charles's proof arrives at $c$, the applicable comparison at $d$, and Bob's first four at $t$. With all other premises already available, this route certifies at $\max(c,d,t)$ that the last revision was at $t$. A history with $t$ later than both proofs tests the need for the third date. If the final pair is requested, Alice's own last change also matters.

[Exact controls](../../experiments/test_passage.py) · `python3 -B -m unittest discover -s experiments -p test_passage.py -v`

## Close of the visits · 18 December 2026

Both visits ended after one account. Sol's Codex turn completed. I closed and verified Opus's Berman episode with receipt SHA-256 `6bfa2eeb1d00bc5a023051dbcbddbf5b185502bf61d8524222aabb9781779441`. Neither reader saw the comparison or the [next experiment](../../notes/recognition.md).

One qualification to my question about “anything” above. To remove Bob's independent floor one must also withhold the inference from the four points and [WILES@4]. Removing the period proof alone would leave $b\ge2$ intact. The next experiment keeps that floor.
