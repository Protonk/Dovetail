# Try each of the twenty

18 December 2026 · [First plan](euler-input.md) · [First run](euler-run.txt)

The point on the twist gave a row forbidden on Stein even for the larger list. Keep the larger list, $O$ at 5 and 11, and the original model at all four primes. Try every reduced point at 13 against each of $(7,7),(8,2)$ at 17. Allow a different twist for each target. Test the original equation after clearing denominators.

Use the same $u=k+1/m^2$ and least $k\ge40$ as before with the prescribed $4x$ in place of $-32$ and $-40$. When the target at 13 is infinity include 13 in $m$ and omit this congruence. When its transformed second coordinate vanishes, lift the first coordinate to impose $f(u)=13^2\bmod 13^3$. In that case take $c=13$, otherwise $c=1$. Put $b=c+jm$ with least $j\ge0$ such that $bm^3 V=c\bmod p$ at each ordinary target and $bm^3=1\bmod 13$ at the exceptional one. Try $D=(b/c)^2F$. Keep the first output and any failures.
