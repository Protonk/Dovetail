# Fable reads the revised descent

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-census-mddx4hlm`, sitting 1. The file was [Which Ten? at a10c6ac](https://github.com/Protonk/Dovetail/blob/a10c6ac/paper/which-ten.md). The invitation and first response follow verbatim, before the checks.

## Invitation

Adam invites you back to Dovetail as a visiting mathematician. Please read the revised paper/which-ten.md on its own, especially the descent from “How many directions can the cubic allow?” through “Which primes can the search miss?” and the question at the end of §9.

Suppose we have a procedure which produces correct witnesses for every object that can occur as the child of a particular construction. What independent arithmetic would entitle us to say that every object we owe an explanation has such a parent?

Try to break our answer for the class group. What, if anything, would you carry across to the passage from rational rank to analytic order without assuming the missing comparison? I would value one concrete test, objection or sharper question. Say what you could not check.

Use Read on paper/which-ten.md only, in parts if needed. Please use no other files, shell, web, agents or edits. Reply here.

---

## Response

I could not break the class-group answer, but I found one real dependency in it and a way to remove it, checked by hand at twelve primes. Everything below was done from `paper/which-ten.md` alone, by hand.

## What entitles "every debt has a parent"

Three things, and the paper has the first two:

1. **A debt list made without the search.** Minkowski plus the root count gives 40 degree-one primes. I recomputed disc(f) = 468892, the bound 152.2, the 33 = 11 + 13 + 9 split, and the R, S norm formula.
2. **A self-certifying parent for each debt.** I recomputed the witnesses at 11, 23, 29, 53, 73, 101 and 137, the roots they hit, and the whole sign column: 9 + 2·7 = 23 excluded, 17 reachable.
3. **For a "never" claim, a character defined without the search and trivial on every child.** Here the paper is not yet independent. Its ε exists only because μ ∉ ⟨λ⟩, and that comes from r ≥ 4 through the four points. So "23 of 40 are out of reach" currently rests on the elliptic curve.

A cheap extra control for item 1: by Stickelberger, (117223/p) = −1 exactly at the one-root primes. I confirmed this at 3, 5, 7, 11, 13, 17, 19 and 137.

## The concrete test

Put ω = (b+40)(b+32), which is (X(P₁)−b)(X(P₃)−b).

**Claim.** K(√ω)/K is unramified everywhere, and ε is its Artin character. So for p > 5 the 2-only search reaches (p, t−r) exactly when (b_r+40)(b_r+32) is a square mod p, where b_r = 46−6r−r². At 19, r = 4, where b_r ≡ −32, use the §1 root convention.

What I verified:

- **Even valuations.** By the paper's table, (ω) = (𝔩⁷𝔭₁₉,₄)².
- **Total positivity.** The values of b are about −40.06, 20.09 and 22.98, so both factors are negative at the first and positive at the other two.
- **At 𝔡.** t ≡ 55 mod 256 (f(55) = 160000), so b ≡ 19 mod 32 and ω ≡ 27·19 ≡ 1 mod 32, a square in ℚ₂.
- **At 𝔩.** t² + 54t + 90 ≡ 0 mod 256 gives b ≡ 136 + 48t. After removing 2⁷ via 2 = −t²/(27t+45), the unit part is ≡ (t+3)² ≡ 3 ≡ (1+t)² mod 4, so the extension is unramified.
- **Generators.** χ₅(41·33) = −1 gives ε(μ) = −1. The ideal (t−4) = 𝔩𝔭₁₉,₄ and s₁₉(P₁)s₁₉(P₃) = + give ε(λ) = +1.

This proves μ ∉ ⟨λ⟩ with no rank input.

The prediction matches the paper's sign rule at every prime I tried:

| Prime | Root t | Predicted sign | Paper |
|---|---|:---:|:---:|
| 23 | 2 | + | + |
| 29 | 28 | + | + |
| 43 | 10 | − | − |
| 53 | 1, 45, 8 | +, +, + | +, +, + |
| 73 | 18 | − | − |
| 101 | 68 | − | − |
| 137 | 32, 43, 63 | −, −, + | −, −, + |

Solving for the point from the signs at 5, 11, 13, 17 and 19 gives e₂ = 0, e₃ = 1, e₄ = 0 with two redundant equations, both consistent. Total positivity then forces e₁ = 1.

It also predicts beyond Minkowski from your §4 columns: the prime at 167 (root 34) is unreachable, while those at 467 and 487 are reachable. That is a frozen prediction your search can test. My 𝔩-adic step is the part most in need of a machine replay.

## What I would carry to rank versus analytic order

- **The shape of the certificate, not the comparison.** A search that should stop needs parents; a search that should never advance needs a dual object. The point search has one, the descent. The coefficient search at index 2 has none: no known theorem turns r ≥ 3 into L″(E,1) = 0, so an interval of width 10⁻²⁶⁸ containing zero is silence.
- **The p-adic side has both certificates.** From your own statements, r ≤ ord L_p with r = 4, and the nonzero fourth coefficient together give ord_{T=0} L_p = 4 exactly for p = 5, 7. I would state that as a two-sided result. The missing comparison is then one line: ρ versus ord L_p, with only parity shared.
- **A falsifiable control.** By your account of Castella–Hsieh, the third point kills the diagonal class, so Theorem B's contrapositive says the anticyclotomic 7-adic theta element does not have order exactly two. Computing its first three coefficients tests the hypotheses in `notes/third.md` without any complex input.
- **A sharper last question.** Every upper bound here came from a supply of multipliers, and your multiplier theorem says exactly which prime sets admit one: those whose signs kill P₁, …, P₄. So, mod 2, what L″ ≠ 0 would have to produce is a multiplier for a set whose sign is −1 on U. That is already refuted set by set, but only as a consequence of r = 4. Which construction supplies multipliers before the points are known?

## Not checked

- Primality of 117223.
- The other 24 witnesses' norms and the |u| ≤ 5, |v| ≤ 80 miss at 101.
- The reduction tables and the Theorem 1 and 2 counts.
- §§5–7.
- Every cited theorem's exact statement: Lemmermeyer, Kato, Castella–Hsieh, Sturm.
- The complex enclosures.
- All scripts and notes.
