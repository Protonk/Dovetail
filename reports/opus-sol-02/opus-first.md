**Short answer: yes as a one‑way filter, no as an "if and only if."** Keep it as a subroutine only after cutting the converse — or better, replace it.

**The sound half.** Over a split p the slip's prime is $P_r=(p,\,t-r)$ for the unique root $r$ of $f$ mod $p$ with $x(r)\equiv 0$; uniqueness comes from $p\,\|\,N(x)$, since $N(x)\equiv\prod_i x(r_i)$. If $x,y$ account for the *same* $P_r$ then $(x-y)(r)\equiv 0$, so $p\mid N(x-y)$. Contrapositive: $p\nmid N(x-y)\Rightarrow$ different primes $\Rightarrow$ all three classes over $p$ lie in $H$, via $P_1P_2P_3=(p)$. Valid for every split $p$ in this cubic, and note it never used equal norms.

**The broken half.** $x-y$ is a *linear* form $\ell=(a-c)t+(b-d)$. When $a\not\equiv c$, $p\mid N(\ell)$ says only that $x\equiv y$ at *some* single root — which may be the third root, where neither vanishes. Then the slips do account for two different primes and the verifier still records a repeat. Equal signed norms impose no condition mod $p$ beyond $N(x)\equiv N(y)\equiv 0$, so they do not exclude this; the hypothesis is inert in both directions.

**Test worth keeping** (verified by hand). Roots $32,43,63$ at 137 (sum $\equiv1$, product $\equiv-33$ ✓); common norm $10960=2^4\!\cdot\!5\!\cdot\!137$. Using $N(t-c)=-f(c)$:

| pair | difference | norm | $137\mid$? |
|---|---|---|---|
| $A,B$ | $-t-20$ | $f(-20)=-6950$ | no |
| $A,C$ | $-6t+55$ | $58225=137\cdot425$ | yes |
| $B,C$ | $-5(t-15)$ | $125f(15)=295000$ | no |

Direct evaluation: $A(32)=822=137\cdot6$, $B(43)=1644=137\cdot12$, $C(32)=959=137\cdot7$. So $A\to P_{32}$, $B\to P_{43}$, $C\to P_{32}$, and all three verdicts are right. Keep this as a fixture — it exercises both outcomes and simultaneously shows the equal‑norm clause is doing no work (three equal norms, two different verdicts).

**What it establishes here.** If the pair is $A,B$ or $B,C$: all three classes over 137 are in $H$. If the pair is $A,C$: only $[P_{32}]\in H$ — and that is a gap in the submission, not information about $P_{43}$, $P_{63}$, or about $H$ being the full class group.

**The change I would make.** Drop the resultant test and tabulate the roots: for each slip compute $x(r)\bmod p$ at each of the three roots, confirm exactly one vanishes (this *is* the $p\,\|\,N(x)$ check, which the current verifier silently assumes), and declare completeness iff the two recorded roots differ. Cheaper, exact, needs no norm equality, and it reports *which* prime each slip accounted for — which the norm test never does. Equivalently: $\gcd(x,y,f)\bmod p$.

**Separation.** A false "repeat" is a failure of evidence: no class‑group claim is harmed, only unproven. The verifier as written never over‑claims membership in $H$ — its error is always to withhold. That asymmetry is why it is safe to deploy, and why it is still worth fixing.
