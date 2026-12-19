# Second even candidate

18 December 2026 · [Reason for the screen](area-order-input.md) · [Screen](../experiments/area_order_screen.py) · [Record](area-order-screen.txt)

Fix $y^2+xy=x^3-x^2-19x-66$, points $(6,0),(22,88)$ and candidate conductor $1712213$. The last columns of the screen approximate a base crossing in $k$ and the value of the unit tail there. I selected the first candidate with the latter below $-0.05$. This search did not require the discriminant to be positive.

Try sign $+1$, trace $-4$ at five, an odd count and independence modulo doubling at small good primes. Use 8000 coefficients, the same Taylor enclosures and cells as the [earlier cut calculation](cuts.md#checking-every-cut), extending the upper endpoint to 500 for the base and 2500 for units. For $L''(E,1)/4$ use mesh 64 through at least 4096 with $1/c<210$, including all remainders. Keep any unresolved cells and enclosures. The search does not use the area formula to select among curves.
