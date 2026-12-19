# Look for a negative tail

18 December 2026 · [Common choice of paths](witnesses.md#make-the-first-witness-fail) · [Densities](join.md#what-remains)

Both fresh readers reached the sum of real parts over the units at 25. A positive tail rules out one pointwise proof. Try a weaker necessary condition for the first witness. At which cuts does the signed integral **above** the cut become negative?

Use the [same two equations](row.md) at conductors 234446 and 53771, sign $+1$, the two central vanishings and $a_5=-4$. In the notation of the join take
$$
F(v)=\int_v^\infty G(u)\,du,\qquad
G(u)=4H(u-\log5)+12H(u)+4H(u+\log5).
$$
Here $H(u)=2\pi y f(iy)$ with $y=e^u/\sqrt N$. Thus $G$ is the density in the readers' second packet multiplied by $\Omega^+/2$. For $v>0$ ask whether $F(v)<0$. A strictly positive far tail and $\int u^2G(u)\,du\le0$ would require some such cut.

First run on both files at $v=\log k$ for every integer $2\le k\le25$, then $125$. Include the base tail at the same cuts. Use oddness of the base tail to reflect scaled heights below one, the known zero at one, 3200 Fourier coefficients with $|a_n|\le2n$, rational exponential bounds on a $10^{-16}$ grid and the geometric remainder. Print intervals in trillionths including the tail. Keep every cut, including unresolved intervals. This is a follow-up on old arithmetic, with the cut list fixed before evaluating it.
