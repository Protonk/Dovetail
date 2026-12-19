## p = 53

Roots check: $1+8+45=54\equiv1$, $1\cdot8\cdot45=360\equiv42\equiv-170$ ✓. Norm $1696=2^5\cdot53$, so $i=5,j=0$.

| | $r=1$ | $r=8$ | $r=45$ | accounts |
|---|---|---|---|---|
| $D$ | $42$ | $0$ | $28$ | $P_8$ |
| $E$ | $42$ | $10$ | $0$ | $P_{45}$ |
| $F$ | $52$ | $16$ | $0$ | $P_{45}$ |

($D(8)=64-120+56=0$; $E(45)=1749=53\cdot33$; $F(45)=2014=53\cdot38$.)

**EF** is a genuine repeat, and the verifier says repeat: $E-F=-7t+50$ vanishes at $r\equiv50\cdot7^{-1}\equiv50\cdot38\equiv45$, and $N(E-F)=343f(50/7)=9010=53\cdot170$. Correct.

**DE** is the counterexample I predicted last time. $D,E$ account for *different* primes, so truly $[P_8],[P_{45}]\in H$ and hence $[P_1]\in H$ by $(53)=P_1P_8P_{45}$ — a complete account. But $D-E=-9t+62$ and $62\equiv9$, so the form vanishes at $r\equiv1$, the *third* root: $D(1)=E(1)=42$. Hence $N(D-E)=729f(62/9)=6254=53\cdot118$, and the verifier records a repeat and moves on. Equal signed norms did not prevent it.

Keep this as the negative fixture. The lost conclusion is a failure of the evidence pipeline; the class-group fact (all three classes over 53 lie in $H$) is true either way.

## State needed

**Without deletion: 2 bits, exactly.** Between turns the Nerode-minimal reachable states are $\{1\},\{2\},\{3\},\textsf{YES}$. They are pairwise inequivalent: from $\{i\}$ the next slip $i$ answers no while $j\ne i$ answers yes, so no two $\{i\}$ merge; $\textsf{YES}$ is absorbing and never answers no. Four states, so 2 bits suffice and 1 bit cannot. (Counting the pre-first-turn empty state gives 5 and hence 3 bits.)

**With deletion: $\Theta(\log n)$ bits — unbounded.** Deleting turn $k$ answers no only if the remaining $n-1$ slips are all equal, i.e. only if turn $k$ was the unique odd one out.

*Separating family.* For $k=1,\dots,n$ take the stream $1^{k-1}\,2\,1^{n-k}$. Deleting $k$ answers no; deleting any $k'\ne k$ answers yes. So these $n$ streams must sit in pairwise distinct states: at least $n$ states, hence $\ge\log_2 n$ bits. No constant-size receiver exists.

*Matching upper bound.* Keep the turn count $n$, the set of distinct positions seen (2 bits), and the turn index of any position of multiplicity exactly one — there are at most two such (if both distinct values are singletons then $n=2$). If some value has multiplicity $\ge2$ alongside another value, or three values occur, record a single flag: every deletion still answers yes. That is $O(\log n)$ bits.

So deletion is a real break, not a constant-factor cost: the ordinary receiver is a 4-state automaton, the deletable one must grow with the number of turns, because it must remember *where* the lone dissenting slip arrived, not merely that it did.
