# Which pieces have a parent?

19 December 2026 · Dovetail at `8cf6e05` · [the census in Martingale](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/CHECKS.md#L129-L135)

Keep [Stein's equation and the cubic](../../paper/which-ten.md#2-a-restriction-on-every-rational-point). Write $f(T)=T^3-T^2-64T+170$ and $f(t)=0$. No outside class group table. Minkowski's bound has floor 152. The known enumeration gives 43 linear primes, three above 2 and 5 together. We know the conclusion of the earlier descent. The question concerns what a new procedure can certify on its own.

## What we saw before the two visits were proposed

The first exploratory box for $A+Bt+Ct^2$ was $|A|\le80$, $|B|\le18$, $0\le C\le4$, taking $B>0$ for $C=0$. Keep absolute norms of the form $2^i5^jp$ for primes $5<p\le152$. The first box covered all 40 obligations. A replay gave 28 with $C=0$ and 40 with $C\le1$. Monic quadratics alone gave 40. On that slice, $|A|\le30$, $|B|\le18$ missed only $(139,102)$ and 31 sufficed. With $|A|\le80$, $|B|\le5$ missed $(101,68)$ and $(139,102)$. Six sufficed. These limits were selected after inspection. The [transcription](opening.txt) preserves the first screen and subsequent checks from the conversation.

An earlier fault injection removed a row from the input dictionary to `descent_audit.inventory`. The per-row checks returned even on removing 37 or 73. Removing 37 left the totals unchanged. A row for 73 falsely declaring no roots was rejected. The saved transcript comparison detects both missing rows. No evidence of an omission in the actual run.

## Next tests fixed before running

* Reconstruct the obligations independently of the producer. Keep affirmative answers, certified empty rows, unvisited rows, missing evidence and inferences from rational integers apart. Try every single deletion and substitutions that preserve counts.
* On the two monic boxes, count **direct** replies, then permit the relation from $(p)$. Keep a separate account of what a presentation modulo two could lose. Test whether an unchanged binary answer certifies the entire group.
* Repeat with $|A|\le80$, $|B|\le6$, $C=1$ and just $2^ip$. Predict that of the three primes over 137, only $(137,63)$ has such a parent, even without coefficient bounds. Test whether the remaining omissions are all permanent. Use the earlier point and unit data, or find an independent obstruction. A box alone is insufficient evidence of impossibility.
* Investigate whether the proof still needs every root to be named. Give both visitors the same small problem after our own attempt. Keep their first replies before the comparison. No revision of the paper in this pass.
