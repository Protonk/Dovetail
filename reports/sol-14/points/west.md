# Unscored check at 13

The cyclic group at 13 has order eight. The table on p.41 gives R=(10,3), 2R=(3,-2), and 4R=(4,0). In particular R indeed generates it. Since 6R=-2R=(3,2), the two relevant cosets are

- 4G₁₃ = {O,(4,0)}.
- 2R+4G₁₃ = {(3,-2),(3,2)}.

The through-4 request is the zero coset at each of 5, 19 and 13. In particular (4,0) at 13 is 4R, hence represents 0 in G₁₃/4G₁₃. On p.40 the through-4 map is (u+v mod 2,u,v), so the unique matching input is (0,0).

With generator R the through-8 map at 13 gives 2vR, so 2v=4 mod 8. At 19 it gives 2u mod 4, hence u is even. The two matching inputs are (0,2) and (2,2). On projecting from through 8 to through 4 we either reduce their local cosets or double the input in the primary Sha group. Doubling gives (0,0) in both cases, as required.

This agrees with my first account: the first matching input was the zero class at level 4, and at level 8 I found even u and v=2. Here the actual cosets explicitly exhibit why the nonzero point of order two belongs to the zero through-4 coset. The apparent alternative with v=2 would select the two points of order four and would miss the request.

Only the paper was used. Earlier records were left untouched.
