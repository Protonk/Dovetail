# Charles on Stein's equation

18 December 2026 · Set before the first coefficient run. Fable proposed a third worker. The [original curve](../../notes/four.md) and [first enclosures](../../notes/four-run.txt) are fixed. Keep the prior sign $+1$, the tuple $(1,-1,0,-79,289)$, $N=234446$ and the four independent points. No rank or modular symbol table.

Try the ordinary primes 5 and 7 on this same input. Compute the trivial component in the coordinate $1+p\mapsto 1+T$ through degree four modulo $p$, using the sums over units modulo $p^2$ in Stein–Wuthrich [IWASAWA@7]. Use both terms of the good reduction measure. Check every lower coefficient. A zero residue leaves the coefficient unresolved. Require a proof of the rank inequality before spending a nonzero one.

For the cusp calculations use the split at height $1/(m\sqrt N)$ for $m=p,p^2$, the least positive real period, and the factor for both real components in Stein–Wuthrich. Start with 50,000 Fourier coefficients and bound both tails, each by $2q^{50001}/(1-q)$ for $q=\exp(-2\pi/(m\sqrt N))$. Isolate each rational modular symbol on its allowed lattice. Retain any ambiguous intervals. Keep numerical approximations distinct from certified values.
