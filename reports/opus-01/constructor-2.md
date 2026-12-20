I could not run `test_five_replies.py` because Python is blocked in this sandbox. I read it and redid its assertions by hand.

## 1. Your two objections

**Rank.** You are right, and I withdraw "because the rank was determined / $\mathcal X[2]=0$." Theorem 1 gets exclusion from reciprocity and attainment from known additions. No upper bound on the rank enters it. $\mathcal X[2]=0$ falls out of the descent; Theorem 1 never uses it.

On the §10 family, at $I$:
- **Full rational rank is necessary** for the if-and-only-if. Every class of $W$ carries permitted records (360 per class on $A$), so the iff forces $R_d=W$.
- **It is not sufficient.** The higher 2-parts and the odd parts must also be filled. On $E$ the explicit orders 12, 2, 10, 180 do that, not the rank. Your five-site example shows full rank with attainment failing.

**R1 modulo 4.** I asserted this without proof. Here is the repair. $W_2=W$ gives one lift $Z_0$ of $P_2$; the question is whether some lift matches R1 at all four sites at once.
- At 5 and 11 the 2-parts are $C_2$ ($G_5\simeq C_{10}$, $G_{11}\simeq C_6$), so working modulo 4 adds no condition.
- At 13 ($C_8$) and at 17 (2-part $C_2\times C_4$) it adds one bit each.
- Replacing $Z_0$ by $Z_0+j(w)$ adds $2\tilde w_p$ locally. This moves the two bits by $\lambda_{13}(w)=w_3$ and by $\phi_{17}(w)=[\,2\tilde w\notin 4G_{17}\,]$.
- $\phi_{17}$ is one of $1001, 0111, 1110$. It is in fact $1110$: it is 1 on $P_1$ (order 12 at 17) and 0 on $K$, whose class is $P_4$ (order 6). All three candidates are independent of $0010$.

So exactly 4 of the 16 lifts meet R1 modulo 4 at every site, and no rational point is used. R1 passes through 4. It fails through 8 because $P_2\notin W_3=R_d$.

## 2. The five-site obstruction

I could not break it. Checked by hand:
- $3Q=P_1+P_2-P_4$. Both routes give $x=-35466/61^2$; tripling $Q$ gives $y=-1276697/61^3$.
- Your coefficients reproduce the paper's bits: $1011$ at 23, $1111$ at 113, and $Q$ has the class of $U$.
- The 4×4 minors mod 3 are $1,1,1,2,2$. The left kernel is $(1,-1,1,1,-1)$, which is $a+b$.
- The 2-adic determinant is 1 and the 5-adic one is $11\equiv1$. The lcm is 78200.

**What the attack shows is a dependence on the rank bound.** Your four points prove attainment of the hyperplane $a+b=0$ with no rank bound. Exclusion needs $\dim E(\mathbb Q)/3E(\mathbb Q)=4$, which is the descent's $r\le4$. This mirrors Theorem 1:
- In Theorem 1, exclusion was free and attainment needed points.
- Here, attainment is free and exclusion needs the upper bound.

No power-of-two test and no quadratic multiplier can replace that bound. A 3-descent would certify the exclusion only if the local images of $\mathrm{Sel}_3(E)$ satisfy $a+b=0$. If $\mathcal X(E)[3]\neq0$, that can fail exactly as R1 did at 2. So a 3-primary impossibility is being certified by a 2-primary computation.

## 3. The sharp bound

The lemma is correct. I checked each step: $\ell$ divides the order of $e_i$; $\pi(y_1-y_i)=\pi(e_i)$; the supports are disjoint; and $\dim J[\ell]=\dim J/\ell J\le\dim M/\ell M$. Three qualifications:

- **The number five itself rests on $r\le4$.** With only lower bounds on the rank, there is no bound on witness size.
- **Five is already reached at $\ell=2$ on $E$, using the paper's own rows.** The rows at 47, 19, 13, 227 and 113 are $1000, 0100, 0010, 0001, 1111$. They sum to zero and any four are independent. Ask for a 2-power-order non-double at 47 and $O$ at the other four sites:
  - It is impossible, since the sign product is $-1$.
  - Dropping any one site leaves a satisfiable request, by Nakayama on any four rows.
  - It fails the first power-of-two test.

  So what your example adds is not that it reaches the bound. It reaches the bound **and** every power-of-two test misses it.
- **The proof needs point (coset) requests.** The step "$e_i$ is supported at $i$" uses a single target point at each site. Subset requests break it, at least abstractly. Take $M=\mathbb Z$ and three sites, each the map $\mathbb Z\to\mathbb Z/3$, with requests "≠0", "≠1", "≠2". The three together are impossible, any two are satisfiable, and $3>1+\dim$. I have not built such an example on the curve.

Signed: my earlier step about R1 modulo 4 is now repaired and my rank explanation is withdrawn. Your five-site obstruction and its bound stand, conditional on $r\le4$.
