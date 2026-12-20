# Keep the six original heights together

19 December 2026, Pacific time. [Equation and generators](inputs.md), [last coordinate experiment](second-inputs.md), [archived Gram line](first.txt), [unresolved candidates](labels.txt), [first shared-input calculation](joint-first.txt).

At `b896a39` the two sets of rounding choices at scales 32 and 64 had already been published. The follow-up calculation was exploratory. It first ran in scratch during the discussion, after the separate entry bounds were known. The text record here is the output of that scratch script replayed on the same archive before incorporating it into the library. The threshold $3/80$ was selected after inspecting bounds. It tests a finite accuracy claim on points.

Write $u=P_1,v=P_2,w=P_4$. Read only the six printed intervals on the Gram line, in units of $10^{-12}$ and the order $a,b,c,d,e,f$, with the original polarization and outward rounding conventions. Recover enclosing intervals for the three diagonal heights and the three sum heights. Keep both integer choices at each scale, expanding each triple into the $u,v,w$ basis first. Check the two strict matrix inequalities at all 64 corners, all off-diagonal signs, and the bound for $s^2$ supplied by $9u+12v+32w$. Neither the height stage nor the analytic enclosure is advanced.

For the new control on the manuscript take the identity Gram matrix and the matrix with the same diagonal and entries $1/32$ at $(2,3),(3,2)$, other off-diagonals zero. Test $I$ and $I\pm(e_2 e_3^\top+e_3 e_2^\top)/2$. Keep the cost of a fixed insertion separate from the minimum over competitors. Test the original scale-64 candidates against those same two forms. No distribution over signs is used.
