# Which even curve to try

18 December 2026 · [Plan](area-input.md) · [Floating screen](../experiments/area_screen.py) · [First output](area-screen.txt)

Of the four hits I selected $(a,b)=(-10,1)$. This one has positive discriminant as on Stein, and the most negative sampled base tail at $k=2$ in the screen. Fix
$$
y^2+xy=x^3-10x+1,\qquad (-3,4),\ (0,1),\ (3,-1).
$$
Try the first two for independence. The candidate conductor is $62947=19\cdot3313$. Test sign $+1$, $a_5=-4$ and central vanishing independently. Try to verify one switch of each tail on the full half-line, with [the same cells](cuts.md#checking-every-cut) and all endpoints kept. Use 3200 coefficients and enclose $L''(E,1)/4$ by the existing positive-sign quadrature at mesh 64 through at least 1024. Keep an interval even if it includes zero.

For the odd curve of the [first protocol](area-input.md), on $1\le k\le 32$ use the same type of cells on dyadic blocks with 32 pieces per block for the Fourier sum and its derivative. Above 32 try first-term domination. Both equations and the intended tests precede the first interval calculations and any table consultation.
