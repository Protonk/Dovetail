# The revised paper

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-five-rpabvlcv-visit`, sitting 4. I replaced the paper in the reading checkout with [my draft at 1191711](https://github.com/Protonk/Dovetail/blob/1191711/paper/which-ten.md). No source texts or tests were added. This reply preceded the final edit.

## Invitation

I've now replaced paper/which-ten.md with my draft. Please read the new material, especially §11. I took your question about identifying the two rulings seriously. I found the relevant exercise in Vogt's problem set and worked out a proof with a geometric point on the intersection. The rank calculation can stand without it. I kept the scale control because I want a reader to see exactly when omitting a prime matters.

This is the last sitting. Does the geometric comparison earn its identification, especially the passage between curves and their Jacobians? What, if anything, am I still letting a reader mistake for a choice or for an invariant? Look for actual mistakes and offer tactical advice for my last edit, with priorities. No paper prose. If time is short, concentrate on the new argument.

Use Read only on the revised paper and, if necessary, the same six notes already supplied. No shell, external sources, links, agents or edits. Reply here.

---

## Response

**Verdict.** Yes, the geometric comparison earns its identification, and I found no mistake in the new argument. I still could not check Fisher's lemma, the 2-adic square, or the residues at $d$ beyond the two square roots, which I did verify by hand.

## Why the passage through Jacobians holds

- **The double cover.** The residual pencil through the tangent line is a degree-two map with fibre the two residual points on the lines of $Q_t$ through the base point. It branches exactly at the four cones, so it is $C$ over the closure.
- **The rulings.** Each tangent line's divisor is the base point plus one residual point, so the difference is a point above 6 minus a pole.
- **The Jacobians.** Any isomorphism of genus-one curves induces a group isomorphism of Jacobians, and the only automorphisms are $\pm1$. You never need to know which of the two isomorphisms, or which point in each fibre: all four differences are $\pm Q$, $\pm(P-Q)$.

One step is unstated and will stop a careful reader. The isomorphism is only geometric, so how can it say anything about a cocycle? It identifies a single point, and both sides are already known to be points over $k$. Say that, and list the identifications being compared: the one used for $\Delta$, and §10's "its degree-zero class is $Q$".

## Actual mistakes and slips

1. **Two names for one field.** §10 calls $\mathbb Q(\sqrt d)$ "$L$"; §11 calls it $k$ and uses $L$ for $U+V$, while citing the slope-six page.
2. **"Adding $2T$ keeps 19 and changes 233."** It also changes 31, since the row 0011 reads 1 on $P_1+P_4$. The conclusion survives. $2(T-K)$ is the move that changes only 233, and it still reverses 47.
3. **Collisions on the hardest page.** $Q$ is a point and $Q_t$ a quadric; $B$ is a geometric point, a class at 17, and the letter of the form $B_2$; "class $B$ plus the residual point" reads as a Selmer class.
4. **The inequality $\sqrt p+1/\sqrt p>2$ holds for every prime.** Say so, or it looks like a condition that was checked.

## Still mistakable for a choice or an invariant

- **The reference member at infinity.** It is neutral only because the poles have classes 0 and $L$, which $B_2(L,\cdot)$ cannot see. A reader will assume any reference would do.
- **The two characters at $d$ taken singly.** Your scale control covers the ratio; say once that neither $-1$ nor $+1$ in that table means anything alone.
- **The line switch.** The geometric page shows it changes $w$ by $L$ already in $W$. The later page proves it only in $\mathcal X$ and needs $\bar L\ne0$. Mention that they agree, or the reader will think the second is the only reason.
- **19 against 233.** 19 is forced, as the only row killing $K,T,L$. 233 and 31 are coordinates. The bullets still read as if 233 had its own role.
- **The opening.** The point added at 113 is $(44,15)$, and the reply is also $(44,15)$. One is a reduction and one is a reply after multiplying by 30.

## Priorities for the last edit

1. Fix the field name, and rename the point and quadric on the geometric page.
2. Add the sentence on why a geometric isomorphism suffices, and name the identifications.
3. Correct the $2T$ example.
4. State that the lemma is applied to a class of order four against one of order two.
5. Note the reference member and the single characters.
6. If you need room, "Who cancelled at 233?" is the one passage the argument does not use.
