# Three questions on 19 December 2026

[Starting file](../direction/README.md#what-i-would-ask-next) at 8d0c4f4. Preserve the curve and point order of [Which Ten?](../../paper/which-ten.md). No table lookup. Use the already certified complex intervals without changing their signs, twists or endpoints.

1. With two rational directions at 17, does a nonzero complex quadratic coefficient make the class at 5 a function of the class at 17?
2. How much choice do we have in the primes?
3. Can we show all eight replies on a curve with that nonzero coefficient?

Use good odd primes of local dimensions two and one. Distinguish keeping the equation fixed from keeping the primes fixed. Test the two unresolved ranks from the previous file, on
$Y'^2=d^3h(X'/d)$, $h(X)=X^3-3X^2-1264X+18496$, $d=249,409$.
Keep 921 as a comparison and Stein as the original open analytic case.

The rational subspaces already exhibited on 249 and 409 both have codimension two in their common Selmer space. In each case try $P_1,P_2,P_4$ as representatives of the other three cosets. Check this choice. For each $P=(x,y)$ use the slope of a line through $-P$ on the original equation
$y^2+xy=x^3-x^2-79x+289$. Test the necessary discriminant condition
$$
(w^2+w+1-3x)^2-4(3x^2-x-79+y+w(2y+x))=d\,z^2
$$
by quadratic reciprocity in the algebra of the four roots. First try linear factors with square norm coming from rational lines, and record the first local signs even if inconclusive. Keep a rational point on the untwisted equation as a control. Failure to find a point or an obstruction is an open result.

## After the first signs

[First calculation](first.txt). For each of the three representatives there is a row with signs $+,-,-$ at 3, 83, 409. Check the product above 2 separately. To test a real instance of the premise, look for a common split prime where 249 and 409 both fill the quotient, preserving the local isomorphisms with Stein there. Keep 5. Look for both agreement and disagreement of the resulting functions.

At the literal 17 revisit the positive twists congruent to 1 modulo 8 with multiple points in the [previous screen](../direction/screen.txt). Start with 177, 201, 577 and 849. Check which fill 17, then try to certify the complex coefficient and rational space on any such example. No new table input.

## After the first local images

[Screen](prime-first.txt). For each twist the first parenthesis gives the available local dimension at the twist primes and common masks, then square signs at 5 and 17. Each point entry gives the numerator of $X'$, denominator root, candidate masks and signs at 17 and 5. When a denominator is divisible by a tested prime the local class is zero. Use exact certificates for all conclusions. The search for matching functions below 2000 found only disagreement at the first working pair, 137 and 5. Extending to 8000 found agreement at 3947 and 5.

177, 201 and 577 fill 17. The other new case 849 has one direction there. Try the rigorous $j=2$ grid from the previous investigation on all four as it stands. For 201 and 849 try the same reciprocity test, using the small integral representatives of masks 14 and 7 in addition to the four basis points. The inputs for 249, 409, 921 remain unchanged.

## A narrower comparison

For the literal 17 and 5 can we also keep every local 2-Selmer condition and both local isomorphism types unchanged while changing the function? The inert products below 6000 that are squares at both primes have been listed in scratch. Extend the search to either square class at 17 with 5 still split. Keep the positive squarefree inputs congruent to 1 modulo 8 supported at inert primes. For each nonzero mask use an integral point from the original equation. Try the same quartic obstruction with lines through the other three or four basis points. Retain candidate masks even when a residue test is undefined. If two independent rational points seem accessible for an additional example, try to certify it. A surviving mask alone has no such status.

## Before the longer enclosures

[Obstructions](narrower.txt) using the listed representatives. The columns give $d$, the square sign at 17, surviving masks, number of distinct images there and, in the four by four case, the bits at 5 for $A,B,A+B$. [First point search](explore.txt) and floating estimates of the central value using 380000 terms. The point box is unchanged from the earlier screen. The other inputs in those files remain exploratory.

Together with 201 the twists 1281, 1561 and 3049 have actual points giving **all four** candidate functions. All four are nonsquares at 17 and squares at 5. Seek rigorous bounds for the three larger inputs on the same mesh through log height 18. Try retaining the original prime counts and bounding missing coefficients. Compare with Stein at 17 using 4201 if feasible. Preserve unresolved intervals.

[First larger bounds](larger.txt) settle the four functions with 201. For 4201 the interval still includes zero. Keep all the signs, nodes, traces and tail blocks. On the nodes using 380000 terms, also add in the composite terms between 380000 and 760000 with their signs. Their prime factors are already in the file. Leave primes in that interval in the error budget.
