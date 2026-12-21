# Fable reads both papers

21 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-seven-qbilckri`, sitting 1. The desk held [Which Ten?](https://github.com/Protonk/Dovetail/blob/17b91af/paper/which-ten.md), [Start at the Other End](https://github.com/Protonk/Dovetail/blob/17b91af/paper/start-at-the-other-end.md) and their figures. We saved this first reply as received before asking a further question. Its proposals and numerical recollections are the visitor’s.

## Invitation

Adam invites you to Dovetail as a visiting mathematician. Please read the two companion papers here, Which Ten? (paper/which-ten.md, 2653 lines) and Start at the Other End (paper/start-at-the-other-end.md, 525 lines). Use Read in sections as needed.

Adam writes, “We have a pair, but I'm more comfortable with trios. Easier to locate some barycentric error.”

What would you propose as a third road into the mathematics of Birch and Swinnerton-Dyer? Come from whatever domain, method or sensibility you like. Our aim is to put something a human can use into the reader's hands. We don't need a new proof of BSD. We'd love to hear your ideas. Spend some time on the one you'd most like to take. What could a reader actually do on page one? What might they catch from there that both of these papers could miss?

Please give us your own first account here, including any reservations about the question. Use only Read on these two papers and their five local SVG figures as needed. No other files, shell, links, web, agents or edits.

---

## Response

# A third road: measure the points

**My proposal is the canonical height.** *Which Ten?* asks which class a point falls in modulo doubles, and *Start at the Other End* asks how many passes agree. Neither asks how big a point is. I checked the page-one arithmetic below by hand; the constants I mark as recalled, and the 118081 estimate, are unverified, since I had no tools beyond Read.

## Roads I considered

- **Function fields.** The reader counts points on fibres and gets an *L*-polynomial; there *r* ≤ ρ is a theorem (your Artin–Tate remark). It is clean, but it leaves your curves behind.
- **The original 1960s partial products of N_p/p.** Your own tables already show the bias: the traces at 3, 5, 11, 13, 17, 19, 23 are −3, −4, −6, −6, −6, −8, −6, nearly all close to −2√p. This is a real page one, but it is a rougher version of the second paper's signal.
- **Heegner points.** These build the point from the analytic side. I would fold this into the height road, because Gross–Zagier is a statement about a height.
- **Heights.** This is the one I would take.

## Page one

On the second paper's curve *y*² + *y* = *x*³ + *x*² − 2*x*, write 1, 1, −3, 11. For five consecutive terms *a, b, c, d, e*, require *a·e = b·d + 3c²*. The division is always exact:

1, 1, −3, 11, 38, 249, −2357, 8767, 496035, −3769372, …

The square of the *n*th term is the denominator of *x*(*nP*) for *P* = (0,0). I checked this directly: 3*P* = (−11/9, 28/27) and 4*P* = (114/121, −267/1331).

The reader can then do two things with the same list.

- **Factor it.** 3 divides every third term and 11 every fourth. A prime divides term *n* exactly when *nP* reduces to *O* there, so the sequence holds all the first paper's clocks at once. Your section "What did the denominator keep?" keeps these prime factors and throws away the length.
- **Measure it.** Twice the natural log of term *n*, divided by *n*², settles near 0.3 (0.303 at *n* = 10; the value I recall is 0.327). That limit is the height of *P*.

Do the same for (1,0) and for the sum (−2,−1). The parallelogram law turns the three numbers into a 2×2 determinant, the regulator. Multiply by the real period, the integral the second paper already bounded below by 1/6.

From recalled constants, 0.15246 × 4.9804 ≈ 0.7593. Your interval for the third gap on 389a1 is [0.743782, 0.775164]. The reader would land inside it starting from the points alone, assuming (0,0) and (1,0) generate the group, which I also take from memory.

The link to the second paper's opening is the three weights 1, −2, 1. Applied to the height along *nP* they return the nonzero constant 2ĥ(*P*). A linear reading returns zero, and no bounded function on a clock can return a nonzero constant.

## What it could catch

- **What the first unequal gap equals.** The second paper encloses the gap but never says what it should be. The full conjecture says period × regulator × Tamagawa factors × |Ш| / torsion².
- **Odd index.** You say twice that the four points need not generate. An index-3 sublattice is invisible to every 2-descent, but it puts a factor of 9 into the regulator.
- **Ш as a size.** On 118081 you prove Ш[2^∞] ≅ (ℤ/4)² and separately enclose b₂ in (145, 197); nobody divides one by the other. My rough estimate, from naive heights of *K* and *T* and a recalled period, is that the gap is about sixteen times too large for those two points without the Ш factor. If that holds up, it is a page in itself. The same division might help triage 132697, where the rank is still open.
- **The real place.** The scatter in the digit counts is the local height at infinity. Neither paper asks where a point sits on the real curve.
- **Where an error lives.** Index and Ш both enter as squares, so a square discrepancy points to the arithmetic side. A non-square one points to the period, the Tamagawa numbers or the enclosure. That is the barycentric check a trio buys.
- **The black box.** Both papers lean on the low-order theorem. It is a height theorem, and this road is where it could be opened, for example on a rank-one curve.

## Reservations

- **This is not an independent road.** It borrows the points from one paper and the gap from the other. I think that is what a third vertex should do, but it will not triangulate an error the two share, such as a wrong conductor.
- **It is about the leading-coefficient formula, not the prize statement.** Rank returns only through a nonzero determinant as an independence test.
- **Hand heights are noisy.** They give two digits. Your standard of enclosures would need an imported bound on the difference between naive and canonical height.
- **The pair is lopsided.** *Which Ten?* is five times the length, and its later protocol sections are far from the conjecture. A third paper should be the length of the second, or the centroid moves further.
- **The December 19 manuscript.** The second paper's §13 leans on it, and I cannot vouch for it. Nothing here depends on it, and if it holds, the size question remains fully open.
