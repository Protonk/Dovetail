# What was discarded with the generator?

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-four-1fejamo3`, sitting 4. We sent the three generators and 193. Fable had not seen the examples with 17 filled or our local verification. This was the last sitting.

## Invitation

Your tentative quartic proposal gave us a useful failure. In L = Q(τ), F(τ) = 0 from the slope-six page, I found generators of the products of degree-one primes. These are integral, of norm d.

118081   36τ³ + 174τ² + 384τ − 3241
132697   3τ³ + 16τ² + 43τ − 227
341929   (−40τ³ + 985τ² − 4601τ + 6058)/2

Also d = 193, with ξ = (τ³ − 5τ² + 4τ + 6)/2 of norm 193. The unique root there is 180. 6 − 180 is 19 modulo 193, a nonsquare. So B₁(U+V,U) = 1 and U+V cannot lift through 4 although the prime is principal. Here 17 is not filled. The product formula for (ξ,6−τ) seems to put the compensating sign above 2.

With the three generators on the board, what is the first piece of information we have discarded that you would ask to have back?

This is our last sitting. Please stay with the paper and conversation only. No other files, shell, links, web, agents or edits.

---

## Response

The first thing I would ask back is the generator as an element near 2: the square class of ξ at each prime of L above 2. Taking the ideal and the norm threw that away, and it is exactly what 193 shows cannot be ignored.

## What 193 corrects in my proposal

I wrote "is [𝔓_d] a square" in the plain class group. That was wrong: the character cut out by √(6−τ) has conductor at 2, so the right group is a ray class group modulo a power of 2. A principal prime can still fail, and 193 does.

The sign above 2 does not depend on which generator you chose:

- F has no real root (its minimum is about 1.8, near t = 2.82). So L is totally complex, with unit rank one, and every norm is positive.
- At 17, 6−τ has valuation 2 at one degree-one prime, since 6 is a simple root of F there. Against a unit that symbol is trivial.
- So for a unit ε the product formula leaves only the places above 2, and ∏(ε, 6−τ) over those places is 1.

Hence B₁(U+V, U) = ∏ over v above 2 of (ξ, 6−τ)_v for any generator ξ. For prime d this is the product formula; for 341929 it holds as long as ξ is a unit above 17. The same holds for the whole row B₁(U+V, ·), with 6−τ replaced by the element attached to each class.

## Why this is the right thing to ask for

- **It is twist-dependent and invisible over ℚ.** d ≡ 1 mod 8 says d is a 2-adic square. It says nothing about the 2-adic class of ξ, whose norm is d. This is the situation of Rédei symbols, where the next rank of a class group is read off a factor of p in a quadratic field and not off p itself.
- **It is small.** After dividing by ℚ× and squares, the unit ambiguity is one bit: ξ or εξ, with ε the fundamental unit. So the request is: ε, and the residues of ξ and ε above 2 modulo squares.
- **It normalises the generator.** On your three twists the row B₁ vanishes, so some multiple ξ* by a unit and by the eight elements coming from W/⟨U+V⟩ passes the local conditions. I expect ξ* to be the lift through 4 itself, though I have not derived the descent for this quartic.

## What I would do with it

1. **A check on 341929.** There U+V is rational, so dz² = F(t) has a rational point (t₀, z₀). Then t₀ − τ should equal your generator times a unit, one of the eight elements, a rational and a square. Reducing a point to the ideal 𝔓_d discards exactly t₀.
2. **The distinction on 118081.** U+V is rational there if and only if one of the eight admissible classes contains a linear element t₀ − τ. BSD predicts none does.
3. **The second pairing.** My guess is that B₂ is a symbol in an extension built from ξ* and its conjugates, so the field moves with d. If so, the second request would be the conjugates of ξ* relative to one another, not just ξ* up to squares.
