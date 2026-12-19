# Before comparing Bob's inputs

18 December 2026 · [Which ten?](last-prime.md) · [Original equation and run](four.md#try-to-spend-it-again)

Take the fixed equation $y^2+xy=x^3-x^2-79x+289$, conductor $2\cdot117223$. At 5 and 11 require $O$. At 17 fix the reduction of $P_1=(-10,7)$, hence $(7,7)$. Can one also obtain $(5,10)$ at 13, the reduction of $P_3=(-8,23)$? The previous calculation excludes it on Stein. Keep the same coordinates on the special fibres throughout.

Try to preserve any requested finite list of local curves while putting that very row on a quadratic twist. In the cubic coordinates of [the original calculation](four.md), let $f(u)=u^3-3u^2-1264u+18496$. Put
$$
m=8\prod_{p\in S\cup\{3,5,11,117223\},\ p\notin\{2,13,17\}}p,\quad
a=1+k m^2,\quad F=m^6 f(a/m^2),\quad b=1+jm,\quad D=b^2 F.
$$
Take the least $k\ge40$ giving $a/m^2=-32,-40$ modulo 13, 17 respectively. Take the least $j\ge0$ giving $b m^3\cdot152=1$ modulo 13 and $b m^3\cdot16=1$ modulo 17. Test the twist $Y^2=D^3 f(X/D)$ and the point $(Da/m^2,DbF/m^3)$.

First try $S=\{2,3,5,11,13,17,117223\}$. Then add every prime through 14653, the predicted squarefree level bound when both bad factors are included [Sturm, Theorem 9.21 in Stein](https://wstein.org/books/modform/stein-modform.pdf#page=188). Keep the first outputs. Check the two good primes 3 and 5 against possible small rational isogenies. No table data enter the tests.
