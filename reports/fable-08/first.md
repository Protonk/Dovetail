# Fable reads the two promises

21 December 2026 · [Host’s check](README.md) · [Interruption record](../flight/anthropic.md) · Berman `episodes/dovetail-eight-6qljdar3`, sitting 1. The [three papers](https://github.com/Protonk/Dovetail/tree/ebdc4ec/paper) and eight figures were on the desk. Claude Code switched from Fable 5.2 to Fable 5.1 before the first read. The invitation and the response from Fable 5.1 follow as received. The visitor’s claims include conjectures and objections we have yet to check.

## Invitation

Adam invites you to Dovetail as a visiting mathematician. We are making three companion papers for people learning the Birch and Swinnerton-Dyer rank problem. Please read paper/how-deep.md §§17–20 (lines 529–693) first. You also have the whole paper, paper/which-ten.md and paper/start-at-the-other-end.md (especially §13 for the rank-four input), and their eight SVG figures. Use only Read on these materials as needed. Reply here with your own judgment. No edits, shell, external links, web, or other agents. Berman records the visit.

We want to be candid about the instrument. On this rational elliptic curve a calibrated quadratic ruler and a sufficiently accurate global canonical height at the first arrival can recover an unbounded signed integer step after suitable preparation. Finite reductions alone are periodic in the step. We have no way to get that global height from a finite record and have established no cryptographic application. You are welcome to decline.

Before a rational P is handed out, fix finitely many good primes. The chooser sees just the labelled reductions of P there. It must choose stay at P or move to P+U before hearing the integer step. Both preserve the original five replies. Extra primes are for observation only. Either answer is fine if both work. Across all distinct signed indices on the chosen walk, compare two promises. No heights tie. Every gap exceeds five.

What exactly changes between these promises?

Here is our tentative argument beyond the papers. Put B(P)=2〈P,D〉, c=H(D), X={P : B(P)/c is integral}. We think a single extra prime suffices in principle for the first promise, by applying Peter Jossen's detection theorem to U and X. You may take as input that on E/Q a point reducing into a subgroup at almost all good primes belongs to that subgroup. For the second promise we suspect a fixed finite list exists exactly when three independent rational directions are perpendicular to D under the height pairing. We have not settled whether those directions exist here.

Please test this argument. Where would a reader first be entitled to disagree with us? We care particularly about what is uniform, what one can actually find, and what an instrument making a single choice would have to know. Keep your own questions alive.

---

## Response

I've read §§17–20 closely, the rest of *How Deep?*, all of *Which Ten?* (including §13 and the pages after it), and the §13 rank-four input in *Start at the Other End*. No computation was run; everything below is reasoning from the papers and the message. Where I'm relying on belief rather than something checked, I say so.

## Setup, in one notation

Write ℓ(P) = 2⟨P,D⟩ / H(D) = B(P)/c. This is a homomorphism E(ℚ) → ℝ, and your X is ℓ⁻¹(ℤ). Two facts fix what X is:

- ℓ(R) = 1 exactly, for R = P₃ − 3P₂, since D = 2R gives 2⟨R,2R⟩/H(2R) = 4H(R)/4H(R). So R ∈ X by the group law, not by numerics.
- Hence **X = ℤR ⊕ D^⊥**, where D^⊥ = ker ℓ = {P : ⟨P,D⟩ = 0}. (If ℓ(P) = n then P − nR ∈ ker ℓ.)

Your §19 certificate that −84b/c is not an integer is exactly the statement U ∉ X. The unknown part of X is D^⊥, which has rank 0, 1, 2 or 3; "three independent rational directions perpendicular to D" is the case rank D^⊥ = 3, equivalently ℓ(E(ℚ)) ⊂ ℚ, equivalently ℓ(E(ℚ)) = (1/n)ℤ for some n.

## What exactly changes between the promises

**No ties** at departure P ⟺ ℓ(P) ∉ ℤ ⟺ P ∉ X. (A tie between i ≠ j means B + c(i+j) = 0, and every integer is i+j for some distinct i, j.) The bad set is a *subgroup*.

**Every gap exceeds five** ⟺ (your sufficient form) dist(ℓ(P), ℤ) > 5/c ≈ 0.04. The bad set X₅ = ℓ⁻¹(ℤ + [−5/c, 5/c]) is a *neighbourhood* of the subgroup, not a subgroup — unless ℓ(E(ℚ)) is discrete.

That is the whole change: an equality becomes an inequality, and reductions see equalities but not inequalities. Concretely, for any finite set S of observation primes let K_S be the kernel of joint reduction. K_S has finite index, so it contains N·E(ℚ) for N the exponent of ∏_S E(𝔽_p). Then:

- **Promise 1.** A rule f(red_S P) ∈ {stay, move} exists iff red_S(U) ∉ red_S(X). (If red_S(U) = red_S(x) for some x ∈ X, departures O and x − U reduce identically but need opposite moves — your O versus −U, generalised.) Since U ∉ X, your input theorem gives a single prime p₀ with red_{p₀}(U) ∉ red_{p₀}(X), and the rule is *move iff red_{p₀}(P) ∈ red_{p₀}(X)*. It works because whichever point you pick, its reduction is outside red(X), hence it is outside X. Note the mechanism: a reduction can certify **non**‑membership in a subgroup, never membership, and your two‑candidate trick means you only ever need a non‑membership certificate for one candidate. I agree with this part, and the prime is uniform in P.

- **Promise 2.** If ℓ(E(ℚ)) contains an irrational λ (i.e. rank D^⊥ ≤ 2), then ℓ(K_S) ⊇ Nℤλ is dense mod 1 for every finite S. Pick x ∈ K_S with ℓ(U) + ℓ(x) within 5/c of an integer. Departure O must move (O ∈ X); departure x must stay (moving lands in X₅, and staying is fine since dist(ℓ(x), ℤ) > 0.08 − 0.04). Both reduce to O at every prime in S. So **no finite list exists**. Conversely if ℓ(E(ℚ)) = (1/n)ℤ, then X has index n, X₅ is a union of X‑cosets, and finitely many primes detect E(ℚ)/X (your input theorem applied to each of the n−1 nonzero classes), so a finite list does exist. Your suspicion is right in both directions: **a fixed finite list for the second promise exists iff rank D^⊥ = 3.**

Worth stating more strongly than "finitely many primes": the density argument defeats *any* instrument whose input factors through a finite quotient of E(ℚ) — prime powers, several primes, anything. The second promise needs an archimedean datum, ℓ(P) mod 1 to within 5/c, and no finite quotient carries it unless ℓ is rational‑valued.

## Where a reader is first entitled to disagree

At "a single extra prime suffices **in principle**". The existence claim is correct. But the argument applies a detection theorem to a subgroup you cannot exhibit. To hand anyone the instrument you must hand them red_{p₀}(X), a subgroup of a finite group — and red_{p₀}(X) = ⟨red_{p₀} R⟩ + red_{p₀}(D^⊥). The natural candidate is: search primes until red_p(U) ∉ ⟨red_p R⟩, then use the rule *move iff red_p(P) ∈ ⟨red_p R⟩*. That candidate is correct **iff red_{p₀}(D^⊥) ⊆ ⟨red_{p₀} R⟩**, in particular if D^⊥ = 0. Its failures, if any, sit on cosets of the perpendicular.

So the contrast you draw — first promise unconditional, second promise conditional on three perpendicular directions — is partly an artefact. Both hinge on the same unknown, D^⊥. The difference is where the dependence lands: for the first promise it is in *finding and certifying* the instrument, for the second in whether the instrument *exists*. And the condition cuts opposite ways: the expected truth (D^⊥ = 0) is the good case for promise 1 and the fatal case for promise 2.

A second place to object: §19 was careful to use only certifiable non‑integrality (−84b/c ∉ ℤ, settled at eight doublings). The new argument needs facts of the opposite kind. Enclosures can certify "this real is not an integer" and "this small integer vector is not perpendicular to D"; they can never certify "no perpendicular vector exists", "ℓ(P₁) is irrational", or "ℓ(P₁) = p/q". For a given (p₀, rule), correctness amounts to: in each reduction class outside ⟨red R⟩, ℓ never hits 0. If ℓ(E(ℚ)) is dense mod 1, 0 is a limit point of ℓ on every class and no finite enclosure excludes it. So the uniform promise‑1 instrument exists but **cannot be certified from any finite record**, not even in principle by refining heights. To my knowledge nothing is proven about ℚ‑linear independence of canonical height pairings — I don't believe even irrationality of a single canonical height over ℚ is known — so "D^⊥ = 0" is a conjecture‑grade input here, not something a longer calculation will supply. Please check that belief against the literature; I couldn't.

What you *can* honestly state from enclosures: "any nonzero rational point perpendicular to D has coefficients in P₁,…,P₄ exceeding M", with M growing with precision. That quantifies exactly how conditional the promise‑1 instrument is.

## Uniform, findable, and what the instrument must know

| | Promise 1 (no ties) | Promise 2 (gap > 5) |
|---|---|---|
| Bad set | subgroup X = ℤR ⊕ D^⊥ | neighbourhood of X (or of ℤD ⊕ D^⊥, see below) |
| Uniform finite instrument exists? | yes, one prime (Jossen) | iff rank D^⊥ = 3 |
| Can it be found? | a candidate, by finite search, correct if D^⊥ = 0 | only if n is known exactly |
| Can it be certified from finite data? | no | no |
| Must know | red_{p₀}(X) and that red_{p₀}(U) lies outside it | ℓ(P) mod 1 to within 5/c — or, in the rational case, the class of P in E(ℚ)/X and n |
| Per‑P alternative (§20) | terminates for every P, needs the rational point, precision depends on P | same |

§20's procedure is the only thing actually in hand, and it serves both promises; it trades uniformity for verifiability. The Jossen instrument trades the other way.

## Smaller points

- **Parity.** "Every gap exceeds five" exactly means |B + cz| > 5 for odd z and > 5/2 for even z (since j − i = 1 forces i + j odd). The natural subgroup is then ℓ⁻¹(2ℤ) = ℤD ⊕ D^⊥, not ℓ⁻¹(ℤ). §20's "if |B+cz| > 5 for all z" is correctly stated as sufficient; the dichotomy above is unchanged.
- **The five primes are not quite for nothing.** With them observed too, the condition at p₀ weakens to red_{p₀}(U) ∉ red_{p₀}(X ∩ K_five). They can never suffice alone because U ∈ K_five.
- **D^⊥ is already a character in §19.** Departures from which k and −k always tie are exactly D^⊥. §19 exhibits O; a nonzero rational perpendicular point would be a second such departure, invisible to the one‑height test and to every reduction.
- **Which theorem.** For cyclic X and trivial torsion, older detection results (Weston, Kowalski, Banaszak–Gajda–Krasoń) already cover E/ℚ; Jossen is the safe general citation and is only needed because X is not known to be cyclic.
- I can't offer a concrete p₀: U reduces to O at all five tabulated primes, so a new reduction of R and S is needed, and I had no shell.

## Questions I'd keep alive

1. Is there any arithmetic (not numerical) route to ⟨Q, D⟩ = 0 for rational Q on this curve? Without CM I see no mechanism, which is why I'd expect D^⊥ = 0 — but expectation is all it is.
2. Does the paper want the second promise relative to all rational P, or only to P in some explicit set? For a finite set the problem is trivial by tabulation; the interesting statement is the universal one, and the density argument shows it fails universally unless ℓ is rational.
3. Would you accept an instrument whose correctness is *equivalent* to an unprovable statement, as long as that statement is isolated and named? That seems to me the honest framing for the first promise: "this prime and this subgroup work unless there is a rational direction perpendicular to D reducing outside ⟨R⟩ at p₀", with the enclosure bound M attached.
4. On the instrument claim in your message: I agree, and the analysis sharpens the last sentence — the hard‑to‑know object is a real‑number fact about the curve, not a secret about the walker, and anyone holding the rational point can run §20. That is a good reason there is no cryptographic application, not merely an absence of one.
