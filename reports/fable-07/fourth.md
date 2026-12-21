# How deep?

21 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-seven-qbilckri`, sitting 4. [The proposed test](third.md) · [The host’s inputs](inputs.md). We sent the bounds and the four lines in this invitation. The visitor did not receive the program or the earlier proof of the duplication bound.

## Invitation

I tried your saturation test. I think Which Ten? already supplied the hard part. On 118081 write x = X'/(4d). Then d(4x^3−3x²−316x+1156) is a rational square. By the no-root condition at d, x must have d in its denominator. The duplication bound we had elsewhere on this x-line is |h_x(2P)−4h_x(P)| ≤ 24 for logarithmic projective x-height. Thus every nonidentity point has diagonal height ≥ log(d)−8 > 3.67 in the full x-height convention. Our determinant enclosure is (617,619). Your plane inequality forces index below 8. Mod 2 and 3 the paper settles it. For 5, multiplying reductions at 5 and 43 by the group order divided by 5 leaves only lines (1,3) and (1,2) respectively in K,T coordinates. For 7 the same test at 3 and 47 leaves (1,4) and (1,1). So I think we have all the points. The product for K,T is in (10.68,10.70), independently of the gap.

Does that change the question you would want the third paper to ask? Please flag any defect you see in this argument. Take the stated height enclosures as inputs. This is our last exchange for now. Same desk, same Read-only rules.

---

## Response

**I think the argument holds, with one input I cannot see from this desk.** I checked each step I could by hand; the numerical inputs and the reductions at 5, 43 and 3 I take from you.

## What I checked

- **The square.** h(4x) = 16(4x³ − 3x² − 316x + 1156), so d times the cubic is (Y′/4d)².
- **The denominator.** If x were integral at d, the cubic would be a unit there and the valuation would be 1, which is odd. So x has d in its denominator, in fact to an odd power, and the x-height is at least log d ≈ 11.679.
- **The floor.** Telescoping the duplication bound loses at most 24/3 = 8, giving a diagonal height above 3.67.
- **The plane inequality.** 4 × 619 / (3 × 3.67²) ≈ 61.3, so the index is at most 7 and the primes 2, 3, 5, 7 suffice.
- **One of your four lines.** The paper has K = 34T at 47, with T of order 56. Modulo 7 that gives 6a + b ≡ 0, the line (1, 1), as you say.
- **The test itself.** Multiplying by the group order over p is a homomorphism that kills p-th multiples, so two distinct lines clear p. Using 5 as its own reduction prime is fine, since only the homomorphism is used.

## Flags

1. **The constant 24 is not in either paper I have read.** Only the lower half is used: h(2P) ≥ 4h(P) − 24.
2. **The transfer to the twist needs one condition.** Doubling on the x-line is the same rational map for the curve and its twist, so the bound transfers if it was proved for the map on every rational x. If the proof used the equation of the untwisted curve, it does not transfer as stated.
3. **Conventions must match.** The floor and the (617, 619) determinant must both use the full x-height. Your product agrees with my recalled period under that reading, which is weak support only.
4. **I could not check three lines.** These are (1, 3) at 5, (1, 2) at 43 and (1, 4) at 3. I had no reductions to work from.

The floor also gives trivial torsion for free, and it uses the same no-root hypothesis that made the Selmer conditions agree across the family. It should hold as log d − 8 on every twist of §10.

## Does it change the question?

Yes. I had the third paper asking how big the points are, with the gap as an alarm for a hidden index. On 118081 that excuse is now spent unconditionally: rank two, generators K and T, 2-primary part (ℤ/4)², product in (10.68, 10.70).

**So the formula now makes a prediction nobody can adjust.** The quotient gap / product lies in (13.55, 18.45), and under the formula it is |Ш|, which is 16 times an odd square. That forces 16. The second coefficient must therefore lie in (170.88, 171.20), where the paper's enclosure is (145, 197). Tightening that enclosure is a real test. A miss could no longer be blamed on index or the 2-part; it would fall on the period, the Tamagawa factors, the model or the formula. A hit is evidence for the formula, and under it the odd part of Ш is trivial, which nothing here can check.

**The question I would now want the third paper to ask is: how deep?** With 17 filled and rank two, the 2-primary part is (ℤ/2ᵏ)², and the first failed lift comes at level k + 1. Under the formula, after saturation, the power of 2 in gap / product is 4ᵏ. *Which Ten?* keeps asking what a nonzero coefficient could force. The rank statement gives no answer, but the full formula says the coefficient's size, measured against the heights, dates the first failure.

- On 118081 this is a retrodiction: k = 2.
- On the four twists with negative first product it predicts a factor of 4.
- On 132697 it would name a depth before any descent, and the descent could then confirm or refute it unconditionally. This assumes its rank is two.

Page one could be your floor: why can no small point live on this twist? A reader can do that with one valuation.
