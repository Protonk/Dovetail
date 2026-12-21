# Return to the last revision · Before Charles (5565661)

18 December 2026 · [Question](../../README.md) · [What is proved](../../notes/finality.md) · [Earlier return notes](../../notes/archive/README.md)

**Can we bound what remains to change on [Stein's example](../../notes/four.md)?** The file already has four independent points and a certified nonzero fourth coefficient. The reported pair is $(4,4)$. The central value vanishes and the sign leaves $b\in\{2,4\}$.

Try for an independent upper bound of **one** on $a-b$. By [the signed calculation](../../notes/finality.md#how-much-change-is-left) even this would protect Bob's four. The stated inequalities would leave $a=5$ possible. An upper bound of zero would protect both. We have neither. Identify any use of rank parity, finiteness of a part of Sha or rank BSD in a proposed proof. State what it would still give without that input.

For an argument about just one worker, ask which change it rules out.

* To protect Alice's four, exhibit and justify an upper bound of four on rational rank. Check which input gives the upper bound. An additional proof of independence alone leaves the question open.
* To protect Bob's four directly, prove the second coefficient vanishes. The saved interval still contains zero. A certified nonzero value would disprove equality on this input given the four independent points. The constant-term denominator theorem has already done its work.

Test the proposed inference on [389a1](../../notes/four.md#a-successful-purchase) and the [false zero exclusion](../../notes/small.md#can-either-side-finish). Keep the signed equation, inputs, normalization and the original enclosures. In a claim about all curves, say which inequality it establishes and on what family. Keep the other inequality visible.

Run `python3 -B experiments/walk.py --thursday` to separate when the numbers settled from when the evidence arrived. Compare the [two routes on 389a1](../../notes/389.md) with `python3 -B experiments/dated389.py`. Run `./scripts/check.sh` for the complete offline checks. The [new cards](../../onboarding/README.md) are separate from the two recorded classes.
