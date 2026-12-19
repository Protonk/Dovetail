## Control 1 — g = t²+3t−57 at 53

Root test: $g(1)=-53\equiv0$, $g(8)=31$, $g(45)=2103\equiv36$. Exactly one zero. But reduce $f$ mod $g$: with $a^2=-3a+57$, $a^3=66a-171$, so $f(a)=5a-58$, and
$$N(g)=f(a)f(b)=25(-57)-290(-3)+3364=2809=53^2 .$$
So $v_{53}(N(g))=2$ with exactly one vanishing root: $g\in P_1^2$. **My earlier equivalence was wrong** — one zero gives only $p\mid N(x)$ and *which* prime, never the exponent. The signed-norm condition $\pm2^i5^jp$ is primitive and does the uniqueness work (it rejects $g$ outright); the root table can only locate, not certify.

## Control 2 — DEE

Positions $8,45,45$. My flag clause ("a repeat alongside another ⇒ all deletions safe") is **false**: delete turn 1 and only $E,E$ remain — one position, answer no. Deleting 2 or 3 leaves $D,E$, answer yes. The correct criterion is the one I also stated: unsafe iff exactly two distinct values with one of multiplicity exactly 1 — however lopsided the counts. The $\Theta(\log n)$ bound is unaffected.

## Exact count at length n ≥ 3

Profiles. Writing $u$ for a length-$N$ history, "delete $k$" answers no iff $u\setminus k$ is constant: i.e. $u$ constant, or $u$ has exactly two values with the singleton at $k$.

Three kinds of state:

1. **Constant**, $m^n$. All answers no. The value $m$ must be kept: against $w=1$, $1^n$ still answers no while $2^n$ answers yes. **3 states.**
2. **Singleton**, majority $m$ (count $n-1\ge2$), minority at index $k$. Distinct $k$ are separated now (delete $k$ = no). Distinct $m$ are separated by $w=m$. The *minority's* identity is irrelevant: for $w$ all-$m$ both keep the singleton; if $w$ holds any non-$m$ letter, either that value reaches multiplicity 2 or a third value appears — all yes either way. **3n states.**
3. **Mixed** — three values, or two with both counts ≥2. Yes to everything, forever, absorbing. **1 state.**

$$\boxed{3n+4}$$

necessary and sufficient.

**Play ends now:** only the current profile survives, $(\text{Ans},\text{Del}_1..\text{Del}_n)$ — all-no, or yes with exactly one no at $k$, or all-yes:
$$n+2 .$$

The gap $2n+2$ is exactly the cost of futures: the retrospective answers never expose *which* position is the constant or the majority, yet the next slip's verdict depends on it. That identity is the only value-information a deletable receiver must carry; multiplicity structure handles the rest.
