# Before computing the two comparisons

18 December 2026 · [The cut on Stein](cuts.md)

**An odd example.** Fix $y^2+y=x^3-7x+6$ and the candidate points $(0,2),(1,0),(2,0)$. This is a familiar rank-three example. I know the expected answer. Can we certify a single switch on the positive half of the log axis for the density $H$ itself? If the sign is odd, two independent points should force the first moment to vanish by the low-rank theorem. Try to sign the third moment from the crossing. Check the points, conductor and sign from the equation before consulting tables.

**An even control.** Look for a real elliptic curve on which the criterion “one crossing of the base tail implies the first witness” gives a wrong answer. Prefer the same trace $a_5=-4$ and a single crossing of the unit tail as well. Start with $y^2+xy=x^3+ax+b$ and small integers. Use a deterministic floating-point screen only to find candidates. Freeze any chosen equation before a separate calculation with rational bounds. Try to verify two independent points, both switches and a strictly positive weighted area. Keep failures. There is no claim of an exhaustive search.

Use $y=e^v/\sqrt N$, $k=e^v$ and $H(v)=2\pi y f(iy)$ with $a_1=1$. Retain the [first cut conventions](first-cut-input.md) for the even case, and the same bounds on the Fourier remainder and Taylor cells as in [the complete sign check](cuts.md#checking-every-cut), extended to derivatives if necessary. Keep the first outputs. No data from an elliptic curve table enter either proof.
