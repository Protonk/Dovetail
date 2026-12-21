# A change of generators

21 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-seven-qbilckri`, sitting 2. [First reply](first.md). The desk was unchanged. This is the visitor’s answer before seeing our computations on 118081.

## Invitation

On your 389 curve I do something before the reader arrives. I keep P = (0,0) and replace Q = (1,0) by 3Q. I hand over the resulting two points, without their history, as my claimed generators. All my tests modulo powers of two still look good.

How could the reader catch me? I'd like a specific experiment in which we can tell exactly what gave me away. In particular, how much can the size of the first unequal gap tell us about the source of a discrepancy, and what would we have to supply to know more? Keep the distinction between evidence and an implication of the full BSD formula. Same desk and Read-only conditions. Please answer here.

---

## Response

**The reader can convict you without the gap, and the gap alone cannot say who is at fault.** Your second point is Q′ = 3Q = (56/25, 371/125), which I computed by hand via 2Q = (6, −16) and checked on the equation. The height and period constants below are recalled, not computed here.

## The experiment

**1. The alarm (heights against the gap).** The regulator of (P, Q′) is exactly 9 times that of (P, Q), by bilinearity. With my recalled constants, period × regulator comes to about 6.83. The second paper's interval for the third gap is [0.743782, 0.775164]. The ratio lies in about [8.8, 9.2].

**2. Localise the fault (read modulo triples).** The curve has 6 points at 3 and 9 points at 5 (my hand counts), so each prime gives one reading in ℤ/3.

| Point | At 3 | At 5 |
|---|:---:|:---:|
| P | 1 | 1 |
| Q′ | 0 | 0 |
| Q (hidden) | 1 | 0 |

- At 3, P has order three in a cyclic group of order six, so it is not a triple.
- At 5, P has order nine, and Q′ reduces to *O* because 5 is in its denominator.
- If your pair failed to generate at 3, one of the classes P, Q′, P + Q′, P − Q′ would be a triple. The reading at 3 clears three of them unconditionally. Only Q′ remains.

A zero reading never proves a point is a triple; as in *Which Ten?*, that search runs forever.

**3. Convict (divide).** If Q′ = 3R, the height of R is one ninth that of Q′, so R is tiny. The search finds R = (1, 0) at once, and two chord additions verify 3R = Q′. R reads (1, 0) in the table, outside the span of your two rows.

What gave you away is the point (1, 0). Step 2 said which class to divide, the height said where to look, and the gap only rang the bell.

## What the gap can and cannot say

**Unconditional:** 3R = Q′, so the index is divisible by 3. The gap interval, the heights and the period are also unconditional, given a certified bound between naive and canonical height.

**Implication of the full formula:** here torsion is trivial (group orders 5, 6, 9 at 2, 3, 5) and the Tamagawa number at 389 is 1 (discriminant valuation one). The formula then says

period × claimed regulator / gap = index² / |Ш|.

- **Direction matters.** Ш can only enlarge a gap. A gap too small for the points implicates the points: under the formula, index ≥ 3.
- **The quotient is all you get.** Index 3 with trivial Ш, and index 9 with |Ш| = 9, give the same ratio. Had you hidden index 3 on a curve with |Ш| = 9, the ratio would be 1 and the gap would be silent.
- **An interval does not give "exactly 9".** Rational squares are dense, so [8.8, 9.2] contains many values of index²/|Ш|. Bounding the index needs a certified minimum height *m* over all nonzero points; then index² ≤ 4 × claimed regulator / (3*m*²). If *m* is near 0.33, as I recall for P, the index is at most 4.

**Evidence only:** once Q is restored, the ratio lies in about [0.98, 1.02]. That agrees with the formula with trivial Ш. It proves nothing about Ш, whose finiteness is unknown at rank two.

## What we would have to supply to know more

- **A certified height-difference bound and point search.** This bounds the index unconditionally. Your 2-power tests and the second paper's descent leave only odd candidates.
- **A division test at each remaining prime.** This fixes the index exactly, with no use of the gap.
- **An independent handle on Ш.** A 3-descent would bound Ш[3]. Nothing available bounds all of Ш, so that factor is only ever inferred from the formula.
- **Fixed conventions.** A factor of 2 in the height normalisation changes a rank-two regulator by 4, which is also a square.

That last point corrects my first answer. A square discrepancy does not by itself point to the arithmetic side, and index and Ш can cancel.
