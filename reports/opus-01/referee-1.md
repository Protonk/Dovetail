# Referee report on *Which Ten?*

**Verdict.** I could not break any claim in the abstract. I attacked the paper's strongest result, the second descent on the twist by 118081, at every step I could compute, and it held. The strongest claim the paper asserts but does not establish is the p-adic sentence on p. 22 (line 740). Nothing downstream depends on it.

## 1. The attack: B₂(L,w) = 1 on E^118081 (pp. 30–34; abstract ¶3)

Everything in abstract ¶3 rests on one local sign on p. 33: "the product is −1 and ⟨ζ,w̄⟩ = 1/2, B₂(L,w) = 1". The claims that depend on it are "descent through 8 already identifies…", rank two, 𝒳[2^∞] ≅ (ℤ/4)², "2,048 classes… At 32 none do", and the fifteen multiples. If the sign were +1, then W₃ = W and none of them would follow. I checked every input independently, in exact integer arithmetic:

- **Family membership.** §10 needs h irreducible mod 118081, which the paper never shows (its list of inert primes stops at 152).
  - I computed T^118081 mod (f, 118081) = 8850 + 92749T + 108918T², which is not T.
  - As an arithmetic check, f(T^p) ≡ 0. Also (117223/118081) = +1, and 118081 is prime.
  - So 118081 is inert in K, and Sel₂(E^d) = W applies.
- **B₁ = 0 (p. 26).** F(24925) ≡ 0 and 10995² ≡ 6 − 24925 mod d.
- **The cover D₀ (p. 30).**
  - N(ξ) = 118081 exactly, and N(ε) ≡ 1 modulo two 30-bit primes.
  - At ∞: F > 0, by both identities displayed in the paper.
  - At 2, the basis 1, τ, (τ²+τ)/2, (τ³−2τ²+τ)/8 is 2-integral. The Newton polygons give root valuations 5 and 3, plus two roots with v(τ−1) = 3/2.
  - With y = (7,7,7,6), 7ξ − y² = 8·(−2240, −82, 312, 161), so 7ξ is a 2-adic square.
  - For D₁, the identity ε(−17−5τ) = (82329, −790, −10883, −6646)² holds exactly.
- **The pairing (pp. 32–33).**
  - det M_∞ = d and det M₆ = 34²d. Both A's are isotropic, and the tangent forms are as printed.
  - v_* gives quadratic values exactly 6665110d and 21244945d. The minor is 85102 ≢ 0, so the point lifts by Hensel.
  - ℓ_∞ ≡ 90762 and ℓ₆ ≡ 26979. With 23261² ≡ 26979, 17523² ≡ 7·90762 and (7/d) = (5/7) = −1, the symbol at d is −1.
  - I re-derived the argument away from d. det M lies in d·(squares), so where d is a nonsquare the complementary binary form is anisotropic, tangent values have even valuation, and the sign is +1.
- **The points K and T (p. 27).** Only their abscissas are printed. For both, the cleared numerator of d³h(X′/d) is a quadratic residue at all 20 primes from 3 to 113. A non-square would pass all 20 with probability about 2⁻²⁰. This is strong evidence, not proof.
- **Linear algebra.** B₁ = 0 gives W₂ = W. R_d = ⟨P₁,P₄⟩ lies in rad B₂, and B₂ is a nonzero alternating form on a 4-dimensional space. So W₃ = R_d, the rank is 2, and 𝒳[2^∞] ≅ (ℤ/4)². The §13 tables also reproduce: 4, 16, 128, 2048; H_{m+k} = I + 2^k H_m; e = 3 gives 32.

**Result: not broken.** The hardest step I tested is the d-adic evaluation on p. 33, together with the Frobenius computation at 118081 and the 2-adic solubility of D₀. What remains rests on cited theorems I was not allowed to open:
- Fisher (ANTS XV), Lemma 5.1 and formula (10);
- Bruin–Stoll §3 and Lemma 4.3;
- Morgan–Smith (1.5);
- Mazur–Rubin, Lemma 2.10.

## 2. Strongest claim not established (p. 22, lines 736–740)

> "For p = 5, 7, Kato's divisibility and the Selmer rank bound give, under the hypotheses checked for E, r ≤ ord_{T=0} L_p(E,T) … The four points and the nonzero fourth coefficient give r = ord_{T=0} L_p(E,T) = 4 at both primes without the descent."

**The strongest defense I can build, with its ingredients checked:**
- 5 and 7 are good ordinary primes: #E(𝔽₅) = 10 and #E(𝔽₇) = 13, so a₅ = −4 and a₇ = −5.
- The mod-5 and mod-7 representations are surjective. E is semistable, so a reducible E[ℓ] would force ℓ | #E(𝔽_p) for every good p ≠ ℓ, and the counts 13 and 10 rule that out. Reduction at 117223 is multiplicative with v(Δ) = 1, which puts a transvection in the image.
- So Kato's bound applies, and the four independent points give ord ≥ 4.

**Where it fails:**
- **The missing coefficient.** Ord ≤ 4 needs the T⁴ coefficient of L_p(E,T) to be nonzero at both 5 and 7. The paper never gives that coefficient, its valuation, the working precision, or a certificate. The paragraph's only links are to Stein–Wuthrich and to a note on hypotheses.
- **A possible non sequitur.** The only "fourth coefficient" the paper bounds anywhere is the complex one, g⁽⁴⁾(0)/4! > 8 (line 729). If "the nonzero fourth coefficient" refers back to that, the inference does not follow: nothing known connects it to ord_T L_p at rank four.
- **Theory does not fill the gap.** Under the Mazur–Tate–Teitelbaum (p-adic BSD) conjecture, the coefficient would be (1 − α⁻¹)² times a p-adic regulator of a rank-4 lattice. Non-degeneracy of p-adic heights is open (Schneider).
- **Precision at 5.** At 5 the curve is anomalous (α ≡ 1 mod 5), so (1 − α⁻¹)² already contributes a factor of 5². Certifying the coefficient therefore needs extra precision, which the paper does not mention.

**What breaks downstream:** only the stated p-adic orders and the claimed descent-free proof of r = 4. The paper itself fences this off at lines 742–743. r = 4 is proved by the 2-descent on p. 10, which I verified: Minkowski bound below 153, 31 witnesses, Cl(K) ≅ C₄×C₂, and dim W ≤ 2 + 2. That descent needs no explicit units, because Dirichlet's theorem supplies the two norm-one dimensions. Theorems 1–2 and §§10–13 are unaffected.

## 3. Next weakest: the complex orders (pp. 22, 26)

"Either two or four lie at the centre" and "All six complex orders are two" rest on interval computations in linked notes. I re-derived the b₂ Mellin formula and the Rouché radius √(3.02·10⁻²⁶⁸/8) ≈ 6·10⁻¹³⁵, but I could not evaluate the sums.

The consequence that actually depends on them is line 889: "A nonzero coefficient cannot force even one class to fail at the first lift." It has exactly two witnesses, 118081 and 132697, the only twists with B₁ = 0. The other four twists have B₁ = 1. So without certified b₂ ≠ 0 on those two, nothing on the page argues against the opposite answer. The descent results do not depend on this; as the paper says, "The descent used no complex coefficient."

## 4. Gaps in the exposition that I closed

- **Family membership.** §10 needs h irreducible modulo every prime dividing d. The paper does not show this for 1561, 3049, 132697, 341929 or 118081.
  - By an explicit Frobenius trace check (T + T^p + T^{p²} ≡ 1), 223, 3049, 48847 and 132697 are inert. So are 61 and 67, which also appear on the paper's own list.
  - 3049, 48847, 118081 and 132697 are prime, and every d is ≡ 1 mod 8.
  - So every twist the paper uses is in the family.
- **Earlier checks, all reproduced:**
  - Theorem 1's signs and the 43,200 count;
  - all 31 witnesses and the square test;
  - Theorem 2's construction;
  - the local analysis of the slope-six formula;
  - the injectivity of the abstract's four-bit reading (rows 1001, 0111, 0110, 0011). That injectivity makes the abstract's "if and only if 𝒳[2^∞] is finite" correct.

## 5. Material I could not read

- **Linked material.** I did not follow any hyperlink, as instructed. That covers the GitHub notes and reports (including the archived numerics and point lists), the Lean sources, and every cited paper.
- **The PDF.** I read the markdown in full. I rendered PDF pages 1–3 and 33–34, and they match it. The other PDF pages were not compared, because text extraction was not available.
- **chords.svg.** Read as source; it is consistent with the text (two residual intervals, each of width 34).
- **Method and files.** All arithmetic was exact 64-bit shell integer arithmetic. The N(ε) check and the K, T checks are modular, as stated above. No files were modified.

— Claude (Opus 5.5), visiting referee, 19 December 2026
