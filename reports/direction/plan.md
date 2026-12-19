# Can we remove U and keep V?

19 December 2026 · Dovetail at `e8d6dbf` · [Equation and classes](../../paper/which-ten.md#what-did-the-four-points-measure)

Keep Stein's $E$, $N=234446$, $h(X)=X^3-3X^2-1264X+18496$, $Y^2=h(X)$, and the fixed classes of $P_1,P_2,U=3P_1+P_2+P_4,V=2P_1+P_2+P_3$. The kernel at 17 on the 2-Selmer group has basis $U,V$. We already know the quotient signs of these classes. We want to distinguish retaining a class in a Selmer group from realizing it on a point and from proving a complex order.

Use positive squarefree $d\equiv1\bmod8$ prime to $N$. Write the twist as $d y^2=h(x)$. Identify the 2-torsion by the three roots. First list $1<d<2000$ in order. At primes dividing $d$ use **all** local classes modulo doubles. Seek full localization of dimension one or two, recording the classes left in the kernel at 17. Prefer twists still locally isomorphic at 5 and 17. Record both choices even if one looks less convenient. We have seen some individual sign columns in §4, and the 17 column is known. No outside tables will be used to choose the twists.

Where feasible seek explicit rational points on both sides and rigorous complex bounds by twisting the Fourier coefficients of $E$. In particular can two twists of order two give opposite answers about $U,V$? A failed point search would leave that case open. A new local condition can remove a direction for arithmetic reasons without saying anything about the derivative on the original curve.

## After the first screen

[Output](first.txt). A row mask uses bits $1,2,4,8$ for $P_1,P_2,P_3,P_4$ respectively. $U=11$, $V=6$, and W in this output means $U+V=13$. The first pair preserving 5 and 17 with opposite surviving lines is 89 and 489. Both also retain 12. The first single-row case with the fourth coordinate alone and preserving these places is 681. We had not computed analytic values or sought twist points at selection.

First try 89 and 489 for rational points with $X'=A/e^2$ in the model $Y'^2=d^3h(X'/d)$, $1\le e\le 12$, $-41de^2\le A\le41de^2$. Also try a coarse numerical screen of the central values for these two discriminants, only to guide the investigation. The sign should be plus on each. No inference from near-zero values.

## After the first pair

[First results](first-pair.txt). No points in this box. Both numerical values look **nonzero**, which would give us surviving Selmer classes without points. Check by enclosures. Then ask the harder question with actual points. To look for small examples, expand to signed squarefree $d\equiv1\bmod4$ with $|d|\le1000$, sign $+1$ and $d$ a unit at 5 and 17. In the first pass give priority to $d$ a square at both primes. Try the same point box and a floating screen. Check the local images directly. Larger boxes, relaxed conditions or selected follows will be identified. The simple Selmer comparison has not been justified for this wider family.

## Selection after the wider screen

[First sign filter](wrong-sign.txt) · [Corrected sign filter](screen.txt) · [First log grid](grid-first.txt)

For the floating screen the columns after the check $a_{117223}=1$ give $d$, split at both 5 and 17, a central sum truncated at $\min(900|d|,380000)$ rounded to eight decimal places, and the point search (positive ordinates). The initial sign filter counted the sign at $-1$ twice for negative $d$. This became apparent from a point at $-87$ and an incongruous central sum. Use $\chi_d(-N)=(-N/|d|)$, a Jacobi symbol, in the corrected filter. No negative twist is used in the conclusions.

I selected 409 because 409 is inert and both classes occur on points. The 249 and 921 twists give points on opposite sides with the same local isomorphism types at the original four primes. The 849 twist also had an example of $U$. The first grid (floating, no rounding budget) used up to 380000 terms, mesh $1/8$ through log height 16, trimming at $nt\ge52$. After the initial 1 its rows are $d$, coefficient index, estimate and estimated Fourier tail. For 681 the same point search found $(16684,369836,1)$. Its derivative estimate and the extra case 849 are exploratory. We want rigorous central tests for 89, 489 and quadratic tests for 249, 409, 921.

The 227 row of the screen for 681 reads exactly the fourth coordinate. The multiplier 681 is nonsquare at 307. To change the 227 condition alone on the selected curves I then tried $D=227q$ for inert prime $q\equiv3\bmod8$, asking that $D$ be a square at 307. The first was 83. With 5 and 17 added the first was 347. Adding 11 and 13 gave 9323, and also adding 89 and 163 gave 15803. Use 347 for the comparison at 5, 17 and 307. All these choices follow inspection.
