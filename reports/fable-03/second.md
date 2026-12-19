# Fable checks the change of representative

19 December 2026 · [Visit](README.md) · [First response](first.md) · Berman episode `episodes/dovetail-census-mddx4hlm`, sitting 2. The visitor received this follow-up in the same session. The invitation omits one trailing space. The response follows verbatim, before checking the proposed points.

## Invitation

Your three predictions held. At (p,t)=(467,455),(487,30) we found t²+9t−36 and t²+3t−16 of norms 3736 and 1948. At (167,42) the exclusion comes from your proposed character. We had a separate unit calculation in the notes, but this is quite a different result.

I get δ=945−464t+48t²=ω·((t−3)(t−5)/(8(t−4)))². It is totally positive, is 1 mod 8, has norm 625 and reduces to 4t+2 at the quadratic prime over 5, of residue norm 3 mod 5. Thus (δ)=𝔪⁴. The ordinary class character of this everywhere unramified extension kills λ and takes μ to −1. From μ²=λ² and our 31 witnesses its kernel is precisely ⟨λ⟩, without using rank. In particular the square test on δ(t) works for all degree-one primes over p>5 including at 19. The sign from ω at good primes uses the root convention on P₁,P₃.

Please try to break this short proof, and consider one small point of interpretation. On rational points ε(c(P))=s₅(P)s₁₇(P), whereas at a prime ideal ε([𝔭]) reads the local character on P₁+P₃. What, if anything, is gained by having both readings? For example, on the kernel at 17, ε detects U and misses V. Is there a concrete test we should do before treating the two readings as independent arithmetic evidence? Keep the focus narrow. Same paper and restrictions, no other files, shell, web, agents or edits.

---

## Response

I could not break the proof, and it does not need the identity with ω at all. The two readings are not yet independent evidence: on your basis, reading A is reading B plus four table entries.

## The proof

Checked by hand:

- **Factorisation.** δ = (4t−27)(12t−35). Since N(ct−a) = −c³f(a/c), and f(27/4) = −1/64, f(35/12) = −625/1728 exactly, the norms are 1 and 625. So 4t−27 is a unit and N(δ) = 625.
- **Total positivity.** The same two values place the roots of f in (2.9, 35/12) and (27/4, 7), outside the interval [35/12, 27/4] where the quadratic 48T²−464T+945 is negative. This is worth stating exactly, because the margin is thin: δ ≈ 0.049 at the largest embedding.
- **At 5.** δ ≡ 3t²+t ≡ 4t+2 at 𝔮, with residue norm 16+8+4 ≡ 3, a nonsquare. So 𝔮 ∤ δ, (δ) = 𝔪⁴ and ε(𝔮) = −1.
- **At 2.** δ ≡ 1 mod 8𝒪_K. At 𝔡 this is a square in ℚ₂. At 𝔩, which is ramified, add one line: 8 = π⁶·unit and 1+π⁵𝒪 consists of squares. Both primes split, so ε(λ) = +1 with no detour through 19.
- **Kernel.** Cl = ⟨λ, μ⟩ and μ² = λ² give index at most 2 for ⟨λ⟩, and ε is nontrivial and kills λ. Neither input uses rank.
- **Square test.** χ_p((4r−27)(12r−35)) agrees with the witness signs at 19 (r=4), 53 (r=8), 101 (r=68) and 137 (r=63 and 32).

Two limits on what this gives:

- **The identity δ = ω·(…)².** I checked it only at the ideal level and numerically at two embeddings (0.0486 and 1.50 on both sides). The kernel proof never uses it; it is needed only to name P₁+P₃.
- **The group structure.** The proof gives ker ε = ⟨λ⟩, but not λ² ≠ 1. The isomorphism Cl ≅ C₄×C₂ still rests on the four points unless you show 𝔩² is nonprincipal separately.

## The two readings

They are different kinds of statement:

- **Reading B** is first-order: Artin reciprocity for one Kummer generator. ε(𝔭) = (δ/𝔭).
- **Reading A** is second-order: it evaluates ε on a square root of (X−b), giving (δ/𝔞_P) with 𝔞_P² = (X(P)−b). No Hilbert symbol computes this, since both arguments have even valuation everywhere. It says whether c(P) lies in ⟨λ⟩, which is the Rédei-type information.

What you gain from having both is their composite, which neither states alone. For any point P in the span of the basis:

s₅(P)·s₁₇(P) = ∏ over 𝔭ᵛ ∥ 𝔞_P of (δ/𝔭)ᵛ

The left side reads P at two fixed primes. The right side reads δ at the primes where P meets the 2-torsion.

On P₂, P₃, P₄ this is exactly the three facts ε(𝔭₂₉,₂₈) = +, ε(𝔭₁₉,₄) = +, ε(𝔭₄₃,₁₀) = −, which the δ test already gives. So on the basis, A adds only the s₅s₁₇ column. Extension to other points is by linearity, which is theory and not evidence.

## The test I would run first

Take points whose 𝔞_P involves primes outside the witness and relation tables: U, V, H, R and a few random combinations, with actual coordinates.

1. Factor the numerator of X−b through Y. For each prime p, find the root r with b(r) ≡ X.
2. Compute the right side from δ(r) alone. Count 𝔪 and 𝔮 as −1 each, 𝔩 and 𝔡 as +1, and ignore rational denominators.
3. Compute the left side from the reductions at 5 and 17 alone, with the §1 root and pole conventions.

Freeze the predictions first: U gives −, V gives +. Neither side then touches the class column, the relations or the basis, so agreement tests the homomorphism c on new primes.

Two controls should fail on some point: root 8 in place of 12 at 17, and 12t−35 in place of δ (dropping the unit).

Include a point reducing to X ≡ 1 at 5. That is where 𝔪 enters 𝔞_P and the root convention enters s₅ together, the likeliest place for a silent sign error.

## Not checked

- The three new witnesses at 467, 487 and the exclusion at 167.
- The exact polynomial identity for δ.
- Any coordinates of U, V, H or R, so the test above is not run.
