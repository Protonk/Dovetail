# What did we keep fixed?

19 December 2026 · [Paper](../../paper/which-ten.md#11-can-we-keep-47-fixed) · [Ledger](../../CLAIMS.md) · [Earlier calculation](../keep47/README.md)

At 47 and 113 a rational translation does just what we asked. Four classes could have supplied those two changes. Which destination did we mean?

## Before editing

1. [Two readings](first.md). Fable saw the [paper through §10](https://github.com/Protonk/Dovetail/blob/beee1e8/paper/which-ten.md) and the opening question. The four candidates follow from the two rows in §10. We preserved the reply before showing any notes.
2. [The unit and the sign](second.md). I added the [eight pairs](../cancellation/eight.md) and [the comparison](../cancellation/relative.md). The visitor distinguished a choice of target from a choice of sign once the target is given. Changing a generator by a unit can change the target here.
3. [The choice of a quadric](third.md). I added [the four notes on the obstruction](../keep47/README.md). Fable proposed checking whether a line of the ruling singles out a residual point on the original cubic. The rank argument only needed the nonzero product. The proposal asks for an identification before that calculation.

## Two checks during the visit

**Six local points.** Use the fixed equations for $\delta=\xi\epsilon^e$ in [the prior report](../cancellation/relative.md#which-row-has-equal-signs), constant coordinate first. In order $p=233,31,19$ and $e=0,1$ start at $(1,0,0,0)$ and try $v=(1,b,c,f)$ with the last three entries from $0,\ldots,p-1$ in lexicographic order. Reduce $\delta v^2$ in the power basis. Require both high coefficients zero, linear coefficient nonzero, finite slope off the branch locus and nonzero Jacobian minor in the middle two variables. Stop at the first success in each case. The first six rows on [p.31](../../paper/which-ten.md#which-choices-of-sign-travel-together) give the first run in order. Their two ordinates on the twist, in increasing order of least nonnegative residues, were $(74,159),(103,130),(6,25),(8,23),(3,16),(9,10)$. Multiplying both gives the same answer within each pair. Only the last pair gives the nonzero point killed by two. A search that found nothing in this chart would give no exclusion.

**Three slopes.** The values at $6,-5,3$ were already in [the controls](../keep47/controls.md#choosing-a-different-member). Fable noticed that the old sign at 19 predicts all three products. I checked the lines and proved the geometric identification [on p.36](../../paper/which-ten.md#which-class-did-the-slope-select). The [Arizona Winter School exercise](https://swc-math.github.io/aws/2020/2020VogtProblems.pdf#page=29) asks for the relation between rulings and degree-two divisor classes. The proof here works over the algebraic closure, using the tangent planes through an auxiliary point of the intersection. On differences the only possible discrepancy is negation. This is enough modulo doubles.

Run the [two tests](../../paper/README.md#checking-the-two-covers) or `./scripts/check.sh`. The visitor had no access to the source texts or tests. We checked the suggestions independently.
