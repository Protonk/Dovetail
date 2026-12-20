# Before the journey began

20 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-six-9ckdwsc1`, sitting 2. Only this question followed the [first account](first.md). No additional reading or calculation was supplied.

## Invitation

What did we have to know before the journey began in order to say which journey we made?

---

## Response

**One bit of the departure, read at a place that sees $P_2$, and kept. Nothing else about the start is needed to say which journey was made, though naming the classes visited takes more.**

The two candidate journeys from $z$ on the second row end at $R^2z=z$ and $T^2z=z+\eta$, with $\eta=\iota_{1,4}(P_2)$. The final class $w$ alone fits both: start at $w$ and reflect twice, or start at $w+\eta$ and translate twice. So the question is whether we can tell $z$ from $z+\eta$ at departure, and that is a single bit.

What has to be in hand beforehand:

1. **The references $x,y$, fixed.** They define the instructions: $T$ uses $y-x$ and $R$ uses $x+y$. This is less than it looks. Replacing $y$ by $y+\eta$ turns $T$ into $T^{-1}$ and shifts $R$ by $\eta$, which only renames the marks $A,B$; $T^2$ and $R^2$ are unchanged. So the distinction between the two journeys does not depend on which of $y,\,y+\eta$ we called $y$.

2. **A reading at departure that $\eta$ changes.** That means a prime $p$ with $\lambda_p(P_2)=1$. Where the bit sits depends on $\lambda_p(L)$:
   - At 263, $\lambda(L)=1$. The reading on the second row is a half of $H$, and $\eta$ negates it. The bit is the ordinate, and the abscissa 145 shows nothing.
   - At 1321, $\lambda(L)=0$. The reading is $O$ or $(826,0)$, and $\eta$ exchanges them. The bit is visible in the abscissa.

   Either way we must save it and compare at the return.

What we did not have to know:

- **The class $z$.** All eight starts with a given first mark give journeys that fit the same record; the differences persist and the marks move together.
- **Anything, if we are allowed a third move.** The marks at visits one and three (both on the first row, where $2m=O$) differ exactly when move two was $T$. That comparison uses no knowledge of the start. It tells us which instruction was given on leaving the first row, which is the same as which journey in the paper's sense of relative displacement.

So there are two different questions with different costs:

| Question | Needed beforehand |
|---|---|
| Which instruction at move two? | Nothing about the start, if we keep the mark from visit one and take a third step |
| Same, read at the return itself? | One saved bit of departure at a prime with $\lambda_p(P_2)=1$ |
| Which classes were visited? | The offset $k$: four bits, from one uncovered visit, or from three abscissae at departure plus one at visit one, with the marks of $x,y$ for comparison |

With the references covered too, even that last item is unavailable from abscissae: $(x,y,z)\mapsto(-x,-y,-z)$ preserves every abscissa at every visit.

The instruction given on leaving the second row is not recoverable from any of this, because $T=R$ there. That is not a gap in what we knew beforehand; the two instructions are the same move on that row.
