# What has to get from Charles to Bob

18 December 2026 · a fresh reader's first account · read from the tracked files only (`notes/finality.md`, `notes/charles.md`, `RETURN.md`, `reports/fable-01/board.md`, `CLAIMS.md`). I didn't change anything in the checkout and didn't run `./scripts/check.sh`, because the sandbox would not run it unattended.

## The question, restated

Bob's last revision comes on the first date with $B_t=b$. His entry can only go down, since $b\le B_t$ and his reports keep a running minimum. Two different dates go with it:

* **Appearance:** the first date on which his final value showed up in the retained record.
* **Certification:** the first date on which we hold a proof of $b\ge B_t$, meaning the complex coefficients in orders $0,\dots,B_t-1$ vanish.

On Stein (1.4.1), $B_t=4$ and $b\in\{2,4\}$. The sign is $+1$, so $b$ is even. We can therefore date Bob's last change exactly when we hold a proof that $\widetilde\Lambda''(1)=0$, or something equivalent to it.

## What Charles actually hands over

Charles provides an upper bound on $a$ (rank $\le4$) and also $b_5=b_7=4$. From those follow finite $\mathrm{Sha}[p^\infty]$ and a nondegenerate $p$-adic height, nonzero central twists for every nontrivial character in both towers, and stable rank and complex order through every layer. All of it is about **Alice's** variable, about the **p-adic** order, or about **nontrivial** characters.

## What has to survive the passage

1. **A lower bound on $b$, not an upper bound on $a$.** Bob's possible revision is downward, to 2. The only standard bridge, $a\le b$, carries *lower* bounds on $a$ over to lower bounds on $b$. The four points already provide that ($a\ge4$). The cap $a\le4$ points the wrong way for Bob. In signed terms the cap only narrows $D=a-b$ to $\{0,2\}$, and Bob needs $D\le1$. `finality.md` already notes that $D\le1$ together with the points gives $b\ge3$ even without the cap. What the cap adds is the *converse*: with $a=4$, "$D\le1$" and "$b=4$" become the same statement. That changes the shape of the target, not whether it is true.

2. **Information at the trivial character in the complex variable.** At $T=0$, interpolation passes along only the value (zero), not any derivatives. The twist results are about characters of order $p^j$, $j\ge1$. What would have to get across is a comparison of *orders* at the trivial character, such as $b\ge b_p$ or $a\le b$ on this curve. Either one gives $b\ge4$. The direction is essential: $b_p\le b$ helps, and $b\le b_p$ does not. No theorem cited in the file supplies either.

3. **The same equation, not a transcript.** Fable's altered tables pass Charles's displayed checks without coming from the curve. A bridge theorem applies only to the actual minimal equation, with its sign (Charles uses the Fricke eigenvalue $-1$, and Bob uses parity). Anything Bob inherits has to be tied to that equation, not to the twelve integers.

4. **Bob's retained history.** Even with a bridge, the date we certify is the *first* 4 in Bob's saved record. None of Charles's runs reconstructs that date, just as `charles.md` says they do not reconstruct Alice's. The date of certification would be the later of the release of Charles's evidence and the release of the bridge. Keep the two dates separate.

## Negative control for the inference "Charles ⇒ Bob's date"

Take the abstract history in which Alice is final at 4 and Bob reports 4 and later drops to 2, so the final pair is $(4,2)$ and $D=2$. Every item on Charles's slip is consistent with it. The cap holds, $b_p=4$ is a statement about $L_p$, the twists are nontrivial, and the tower statement keeps $b$ at whatever value it has at the base. So the file as it stands does not exclude this history, and Charles's slip by itself can date nothing for Bob. (This history is not a curve. It is the same kind of abstract history as $(4,2)$ in `finality.md`.)

## Which of the three outputs Charles settles

Of the three things `AGENTS.md` asks us to keep apart:

* **Final pair:** Charles settles only Alice's coordinate.
* **Equal final pair:** this still needs $b$.
* **Settled yes/no verdict on equality:** still open, because a crossing to $(4,2)$ cannot be ruled out yet.

## In one line

For Bob to inherit a date, the passage has to carry a **dated proof of a lower bound on the complex order at the trivial character, tied to the same equation**. On this file that means vanishing of $\widetilde\Lambda''(1)$, whose enclosure is still $[-221871,221871]\,10^{-6}$. Charles's cap only makes that one statement equivalent to $b=4$.
