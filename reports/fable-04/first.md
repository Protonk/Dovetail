# Fable reads through §10

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-four-1fejamo3`, sitting 1. The only project file was [the paper at 4deae77](https://github.com/Protonk/Dovetail/blob/4deae77/paper/which-ten.md). We saved this first response before sending our question. It stands as received, including claims to be checked.

## Invitation

Adam invites you to Dovetail as a visiting mathematician. Please read Which Ten? on its own, all the way through §10. I'd like your first account before we discuss it. Where would you stop to think? Feel free to object to the argument or the question itself.

Use Read on paper/which-ten.md only, in parts as needed. Please use no other files, shell, links, web, agents or edits. Reply here.

---

## Response

I read it through §10 and the provenance page, using nothing but the paper and hand arithmetic. I found no error in anything I could check by hand, but the paper's closing question looks to me like the rank bound in disguise.

## What the paper does, as I read it

- **Reciprocity (§§1–3).** Four quadratic characters on Stein's curve multiply to 1 on every rational point, proved by Hilbert reciprocity against one element β of the cubic field. This is why the two columns of ten at 13 are the two cosets of the doubles.
- **Descent.** A self-contained 2-descent gives r = 4 and no 2-torsion in Ш.
- **Twists (§§5–7).** Any forbidden record is realised on a quadratic twist, with the missing sign carried by a Jacobi symbol.
- **§10.** In a family of twists sharing the same sixteen Selmer classes, the first Cassels–Tate pairing is computed as a product of Legendre symbols and compared with certified nonzero L″.

## What I checked by hand

- **Opening and §1:** the four points, the change of model, all sixteen signs in the §1 table, and both opening columns against s₁₃ (step 5 is the 2-torsion point).
- **β:** the norms of 2t+15 and 2t+17, total negativity, and the residues of b.
- **Witnesses:** five of the 31 norms and roots (11, 73, both at 137), plus 467 and 487.
- **δ:** both norms, δ ≡ 1 mod 8, and the 167 prediction.
- **Extra primes:** the bit columns at 19 and 47, and the 137 transfer example.
- **§10:** the slope-six quartic with F(6) = 34², and the Legendre products for d = 201, 1281 and 1561.

I could not check the reduction orders in the recipe, the interval enclosures, or the cited lemmas.

## Where I would stop to think

1. **The pairing formula in "A line of slope six".** This is the step I trust least on a first read. I would want Fisher's formula written out for this case: why (Q) − (O) over L represents the class of Q in Sel₂(E^d), and why no local correction terms appear. The numerical agreement on 210 pairs is reassuring, but it is not a proof.

2. **The first pairing has a governing field.** For prime d = p, B₁(U,V) is decided by whether 6 − r_p is a square, a Chebotarev condition in a fixed number field. That is Rédei-symbol behaviour and should split about half and half. So the finding that nonzero b₂ does not force a failure at the first lift is what one expects; BSD only predicts failure at some finite level. The paper should say so.

3. **A simplification in §10.** If h is irreducible mod p, Frobenius is a 3-cycle, so disc h = 2¹⁰·117223 is a square mod p. With d ≡ 1 mod 4 this makes d a square at 117223 for every allowed d. The odd-valuation clause is then unnecessary, and the sign +1 is automatic for the whole family, not just "these six twists".

4. **The two open twists look like uncomputed cases.** On 118081 and 132697 the next pairing B₂ (an 8-descent) would decide the rank. So might the route used for E itself, Kato's bound with a nonzero quadratic coefficient of L_p, if its hypotheses hold for the twists.

5. **W always maps onto Cl(K)[2].** One of ±α has positive norm, so dim W = 2 + dim Cl[2] before any points are used. Reading C₄ × C₂ off the four points is a nice touch; I would still want one independent confirmation of the class number 8.

## Objections

- **The closing question.** As posed, it includes d = 1, where a positive answer gives L″(E,1) = 0 for a rank-four curve. That is the direction r ≥ 3 ⟹ ρ ≥ 3, where nothing is known over ℚ for the complex function. The weakening from "rank ≤ 2" to "U and U+V are absent" also looks cosmetic. V is singled out only by the choice of 5; with 11 in its place the excluded classes change. Any mechanism that does not know about the prime 5 would prove R_d ∩ ker₁₇ = 0, which is the rank bound.

- **Value versus nonvanishing.** BSD ties the lifts to the size of b₂, through |Ш|, not to whether it is zero. On 201 it predicts a 2-part of exactly 4; on 118081 at least 16. Comparing b₂/(Ω·Reg) across the six twists would be a sharper experiment than the present table.

- **The finite observer in §7.** A reader given only finitely many local replies cannot certify any global fact, so this is correct but proves little. The transfer formula is the real content of that section.

- **The two-obligations table.** It restates r ≤ ρ and ρ ≤ r. Reductions only ever give lower bounds from known points; the upper bound came from the class group.

- **The relation itself is generic.** In a 4-dimensional space, four random characters are dependent about 70% of the time. What deserves the emphasis is that the exclusion is proved on all of W without a rank bound, and that a multiplier must exist.

- **Notation.** R, S, T, V, b, c, t and δ each carry three or more meanings, and the numbered sections interleave with unnumbered ones. "The roots in §4" is cited before §4.
