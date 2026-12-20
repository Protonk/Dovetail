# Unscored check

I used the equation in the paper, reduced at 13 with d=118081, and the ordinary tangent-and-chord formula to enumerate multiples of R=(10,3). They are, in order from 0R to 7R,
[
O,(10,3),(3,-2),(2,-1),(4,0),(2,1),(3,2),(10,-3).
]
Thus
[
4G_{13}=\{O,(4,0)\},\qquad
2R+4G_{13}=\{(3,-2),(3,2)\}.
]
The request is the zero coset through 4, since (4,0)=4R. In the through-4 row the input is uniquely (u,v)=(0,0), since the last two coordinates identify Sha[4] with C4×C4. The two matches through 8 are still (0,2) and (2,2) in the p.40 input coordinates, producing (0,0,4) at that precision. Projecting to through 4 forgets local precision and doubles the Sha elements. Both inputs double to (0,0) in C4². In actual point coordinates the final reply (4,0) lies in 4G13, so this is consistent.

This differs from my first account in [the original file](../first/east.md), where I supplied a target 2 at through 4 and named (0,2) as the unique through-4 input. I confused the order-two point in C8 with the nonzero order-two element in its C4 quotient. Through 4 the former maps to zero. The multiplicity one and the joint count 480 were correct, but my input was wrong. The through-8 and higher calculations and the second sitting's projection argument are unaffected.
