**Moving line 38 to the opening**

The move helps. With line 38's sentences at the top and the price references deferred, the two rows were enough for me to work out Q, g and B myself:

- **Q** = 50 − 16 − 16 = 18 in both rows. That is 2V₁V₂, the largest Q can be. Q compares the two vertical edges, which are parallel, so it can't see the turn at all.
- **g and B.** Take F(x) = 16, F(y) = 9, and the diagonal squares as F(x ± y). Then g = 25 − Sum/2 = 0 in both rows. B = d₁₄² − 25 is 12 in one row and 0 in the other, which is half the Difference column.
- **Q and g are one fact.** Once opposite sides match, g = V² − Q/2. So the midpoint section's conclusion, Q = 2V₁², is the statement g = 0.
- **The 60° row passes the midpoint test.** It meets every hypothesis there: both horizontals are 4, and d(M,N) = |u| = 4 = L.

**Where I'd still want the author to stop:** `rectangles.md:61`, right after "The lengths agree and Q = 2V₁²." I'd want one sentence there: both rows satisfy this, so we have a parallelogram (g = 0), and the slant B hasn't been touched. Line 92 nearly says this, but thirty lines later. Separately, "the charge" at line 30 is a price word that would be left behind by the move.

**My proposed sentence would have misled me in three ways:**
1. "A right angle" doesn't say which one. Line 30 introduces Q = 0 as the sign of perpendicular edges, yet the proof pushes Q to its maximum.
2. "The midpoint condition makes the vertical sides equal" reads like progress toward that right angle. The 60° row shows it isn't.
3. "Show the slant vanishes" claims too much. Only an exact bound holding for every n would force B = 0. At any single n, ρ = 1/n keeps all three promises with B = 2/n. Approximate gaps leave a floor of 3ε, and line 151 disclaims exact orthogonality.

What I'd stand by instead: the slant is made negligible using distances alone. The midpoint condition gives only a parallelogram, and counting copies bounds B by Ks/n.

**"The same move"**

I tried to break it by applying the triangle's fix to the overwrite table. That fix separates a small part from a known large part: 1 − cos γ = 2 sin²(γ/2), so you keep c/2. The walk's version is D − u² − 9 = 2ux. At u = 0 that is zero for both 60° and 120°, so it recovers nothing. Exact arithmetic doesn't help the walk either, though it would rescue the cosine, because the exact value 1 − 2⁻⁶¹ still determines γ.

So the two failures differ. The cosine loses γ only to rounding. D at u = 0 never contained x in the first place. Keeping x adds the extra information the next move needs. That is the chapter's induction lesson, not a numerical one.

The strongest version I'd stand by: both fixes keep a quantity that changes noticeably with what later questions need, instead of one that is flat there. They are the same move only when the flatness is a rounding problem. Far east, at u = 2⁵⁶, binary64 rounds D to u² for either turn, and keeping x is then exactly the c/2 fix. At the table's u = 0 it isn't, so I withdraw the unqualified claim.
