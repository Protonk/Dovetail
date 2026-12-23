# Can we keep them both?

20 December 2026 · Longer calculation for [Which Ten? §14, pp.67–68](which-ten.md#can-we-keep-them-both) · [You write](request.md) · [Inputs](interchange-inputs.md) · [First counts](interchange-first.txt) · [Movements](interchange-marks.txt) · [Keep one more prime](which-ten.md#15-keep-one-more-prime)

At 47 and 991 I get the same comparison on **every one of the sixteen departures**. I want to move a sign from 809 to 1321. I offer to leave the entire point at 47 undisturbed. You can have the same promise at 991 if you prefer.

Can you have both promises?

## Move the sign

Stay on the twist by 118081. Take the reference $X$ through 4 above $L=P_1+P_3+P_4$. Let the departure be $X+j(w)$ for any $w$ in our space $W$. Use [§11](which-ten.md#11-can-we-keep-47-fixed). At a good odd prime $p$ with one root and group order $4n_p$, multiply a representative through 4 by $n_p$. Call the resulting point $m_p$. Write $H_p$ for the point of order two. Then
$$
m_p(X+j(w))=m_p(X)+\lambda_p(w)H_p,\qquad
2m_p(X)=\lambda_p(L)H_p .
$$

Each row we use below is nonzero, so both marks occur. If $\lambda_p(L)=0$, they are $O,H_p$. Cover the ordinates and we can still compare the marks. If $\lambda_p(L)=1$, they are negatives of each other with the same abscissa. We need a sign.

Use the following rows in the order $P_1,P_2,P_3,P_4$. Roots refer to $h$ before twisting.

| Prime | Root | Multiply by | Row | Name |
|---:|---:|---:|:---:|:---:|
| 47 | 41 | 14 | 1000 | $A$ |
| 991 | 340 | 234 | 1000 | $A$ |
| 809 | 665 | 210 | 0101 | $F$ |
| 1321 | 884 | 324 | 1101 | $D$ |

Since $D+F=A$, a reviewer with $A(w)$ who obtains either of the last two comparisons can supply the other. A chooser without $A(w)$ cannot do this in general. Try offsets $0,P_1$. Both give $F=0$.

**Take a copy before covering anything.** Add the same rational point $Q$ to the reference and to every departure in the copy. Write $q$ for its class in $W$. The gap $j(w)$ stays fixed. What decides whether we need an ordinate is now $\lambda_p(L+q)$. To move the obligation from 809 to 1321 we need
$$
F(q)=D(q)=1.
$$
This changes the class below the reference. If we require the copy to stay above $L$, the proposed exchange is impossible. Adding $j(q)$, locally twice a representative, would keep it there.

Try $Q=K-34T$ with the rational points of §11. Here $T$ is the point. Since $K=P_4$ and $T=P_1+P_4$ in $W$, we have $q=P_4$.

| Prime | Original marks | Translated marks |
|---:|---|---|
| 47 | $(42,15),(42,32)$ | $(42,15),(42,32)$ |
| 809 | $(492,150),(492,659)$ | $O,(707,0)$ |
| 1321 | $O,(826,0)$ | $(988,190),(988,1131)$ |

At 47 the reduction of $Q$ is already $O$. At 991 use $13K$ instead. There $K$ has order thirteen. Both choices give the same $q$.

What does it mean to keep the entire point when the class supplies only a coset? Choose any representative at the protected place. We require that adding $Q$ leave that very reduction fixed. This happens for one representative exactly when it happens for all, since it requires $Q$ to reduce to $O$. Keeping the mark alone requires only $m_p(Q)=O$.

## Keep 47 and 991

For any rational movement write
$$
Q=iK+jT+4N
$$
with $N$ rational. Here $j$ is an integer. We know the classes of $K,T$ span modulo doubles by [§11](which-ten.md#what-does-19-decide). Apply that fact twice. We need no assertion that the points generate the entire rational group.

At each prime use the marked point of $T$ as one unit. It has order four in each case.

| Prime | Mark of $T$ | Mark of $K$ | Mark of $Q$ in units of $m_p(T)$ |
|---:|---|---|---|
| 47 | $(42,32)$ | $(39,0)$ | $u=2i+j\pmod4$ |
| 991 | $(259,30)$ | $O$ | $v=j\pmod4$ |

The two marks always have the same parity. Every pair with that parity condition occurs. Take $j=v$ and solve $2i=u-v$. Now $D(q)=i\bmod 2$ and $F(q)=(i+j)\bmod 2$. Since $u-v=2i$ and $u+v=2(i+j)$, we obtain
$$
D(q)=[u\ne v],\qquad F(q)=[u\ne -v].
$$

**The choice of which mark of order four to call one matters.** Reverse both choices and both answers stay put. Reverse just one and the questions answered by the two tests exchange places. We used the same rational point $T$ to make the choices.

For an exchange we need $i$ odd and $j$ even. Try all the possibilities. A zero in the table means the mark of the movement is $O$, so the old mark stays fixed.

| $i\bmod 2$ | $j\bmod4$ | $(u,v)$ | Which mark stays fixed? |
|---:|---:|:---:|---|
| 1 | 0 | $(2,0)$ | 991 |
| 1 | 2 | $(0,2)$ | 47 |

Exactly one mark must change. Keeping both whole reductions would already require $(0,0)$ here.

### Could we repair the movement by adding a double?

Start with $K$. It gives $(2,0)$. Subtract twice a rational point to clear both marks without changing $q$. We need a half of 2 and a half of 0. The first must be odd. The second must be even.

Both marks have halves. **No pair of halves occurs.**

In general let $\rho$ record any list of reductions by a group homomorphism on the rational points. Put $I=\rho(E^d(\mathbb Q))$. Ask to preserve every recorded value while moving by a point of class $q$. Choose one rational representative $Q$ of $q$. Then
$$
\exists Q'\equiv Q\pmod{2E^d(\mathbb Q)},\quad \rho(Q')=0
\quad\Longleftrightarrow\quad
\rho(Q)\in 2I .
$$
Indeed $Q'=Q-2N$ works precisely when $\rho(Q)=2\rho(N)$. For the two marks $I$ consists of the eight equal-parity pairs. Its doubles are just $(0,0),(2,2)$. Doubling in the two columns separately would also admit both entries of the preceding table.

### What if we keep just 47?

Here is when we can go straight from keeping a bit to keeping a point. Suppose the local group has cyclic 2-primary part and some rational point $S$ reduces to a non-double. Suppose $Q$ reduces to a double. On the 2-primary part $S$ gives a generator. Subtract an even multiple of $S$ to kill the component of $Q$ there. Multiply what remains by the odd part of the group order. This kills the remaining reduction and preserves $q$.

At 47 and 991 we can use $T$ in either calculation. Doing the two calculations separately is exactly what failed above.

## Which movements are forbidden?

Give me any list $\rho$ as above. Let $f,g$ be binary linear comparisons on our space of classes. We want to reverse the requirements for both ordinates while keeping the list fixed. If initially just one ordinate is needed, this exchanges their roles.

**Test the comparisons one at a time.** For each comparison, find two rational points with the same record but different answers. The two pairs may be different. They may even have different records.

This is necessary and sufficient. Subtract the two points in the first pair to get a movement with zero record and $f=1$. Do the same for $g$. If either movement answers one to both questions, use it. Otherwise add the movements. Conversely a successful movement and $O$ supply both pairs.

Thus the exchange is forbidden exactly when **at least one comparison on rational points is determined by the record**. If the record supplies $f+g$, determination of either implies determination of both. With 47 and 991 we have just exhibited the two formulas. They apply to rational movements. We have made no assertion that a reader of the two marks on an arbitrary Selmer departure can use those formulas.

Try a third demand. Each of $D,F,A$ takes value one somewhere on the rational points of 118081. We cannot get three ones together since $D+F+A=0$.

### How many comparisons may we change together?

For a finite list, **look at every odd number of the requested comparisons**. Add those rows modulo two. If the record determines any such sum on rational points, we cannot reverse every requirement while keeping the record fixed. The sum would have to change.

Conversely, suppose no movement does the job. Write down the strings of changes produced by all rational movements with zero record. They form a binary vector space. Its basis can be enlarged by the missing string of all ones. Complete this to a basis of the space of all strings. Read the coefficient of the added string. This linear function vanishes on every available change and gives one on the missing string.

In the original coordinates the function adds some selection of the entries. The selection has odd size since the function gives one on all ones. Its sum on rational points is determined by the record. Indeed subtract any two points with the same record. Their difference gives an available change, on which this sum vanishes.

For a prescribed pattern of changes, use that pattern in place of all ones. The forbidden selection must meet the entries to be changed in an odd number of places. For two reversals the only odd selections are the two individual tests. This explains why we could do them separately.

Thus two records permit exactly the same patterns of movement for a given list of comparisons if and only if they determine the same sums of those comparisons on rational points. For necessity, the permitted patterns themselves tell us which sums vanish on every permitted change.

### Three instruments with the same row

Stay on 118081. In each trial require just one whole reduction to be fixed. All three primes below have row $0010$. They see the same comparisons on all sixteen offsets. Each sees only doubles on rational points.

| Prime kept | Order | Mark of $K$ | Mark of $T$ | Classes of permitted movements |
|---:|---:|---|---|---|
| 13 | 8 | $O$ | $O$ | $0,K,T,K+T$ |
| 43 | 40 | $(2,0)$ | $O$ | $0,T$ |
| 479 | 484 | $O$ | $(48,0)$ | $0,K$ |

At 13 both points already reduce to $O$. At 43 the mark forces $i$ even, and $10K+5T$ reduces to $O$ since $10K=5T=(2,0)$ there. At 479 the mark forces $j$ even, and $121K$ reduces to $O$.

Try moving the sign between 1321 and 263, then between 47 and 233. The rows in either pair sum to $0010$. On rational movements the first pair both read the parity of $i$ and the second pair both read the parity of $j$. Keeping 13 lets us perform either exchange. Keeping 43 permits just the second. Keeping 479 permits just the first.

## Two curves, the same sixteen readings

Return to 809 and 1321. For an empty list of protected reductions the test asks whether each row takes value one somewhere on rational points. We can read both rows in the [table of twelve](which-ten.md#12-which-of-twelve).
$$
D=\lambda_{1321}=\lambda_{79},\qquad F=\lambda_{809}=\lambda_{379}.
$$
So the exchange is possible precisely when neither 79 nor 379 sees only doubles. It automatically preserves the bit at 47. When 47 sees a rational non-double the repair above keeps the entire reduction there.

Take the twists by **1281 and 1561**. Use the first two points in [§10](which-ten.md#can-the-coefficient-force-the-first-failure) on each curve, now called $M,N$, with positive ordinates.

| Twist | $M$ | $N$ | Reference through 4 |
|---:|---|---|---|
| 1281 | $(24592,648152)$ | $(25432,304912)$ | $M+N$ |
| 1561 | $(37888,1150568)$ | $(38900,1522676)$ | $2M+N$ |

Both references lie above label 15, the sum of the four basis classes. We changed the starting fibre for this comparison. Neither twist lifts label 13 through 4.

At 809 and 1321, transport points from the first twist to the second by $(x,y)\mapsto(t^2x,t^3y)$. Check $1281t^2=1561$ in each residue field. The marks are listed with the reference first.

| Prime | $t$ | Multiplier | 1281 | 1561 |
|---:|---:|---:|---|---|
| 809 | $189$ | 195 | $O,(797,0)$ | $O,(118,0)$ |
| 1321 | $-339$ | 324 | $(831,934),(831,387)$ | $(298,158),(298,1163)$ |

The transport matches both columns in order. Each offset chooses its mark by the same row on both twists. We have matched **all sixteen departures**, even with the ordinates. We have made no such match at 47.

On 1561 add $5N-3M$. It reduces to $O$ at 47. The two pairs of marks become
$$
(710,38),(710,771)\quad\text{at }809,\qquad O,(800,0)\quad\text{at }1321 .
$$
On 1281 the [rational classes](../reports/three/classes.txt) are $0,1,14,15$. The row $0101$ vanishes on every one. This is the 379 of §12. Even releasing 47 will not permit the exchange.

### How far do the existing calculations decide it?

For each twist below ask for a rational movement changing both ordinate requirements at 809 and 1321 and reducing to $O$ at 47. The [first run](interchange-first.txt) gives the triples $A,D,F$ on known points and the classes lifting through 4. A triple $011$ suffices here since a rational non-double at 47 is also known in each positive case. The movement test is independent of which fibre we start in. We are free to choose a liftable reference on each curve.

| Verdict | Twists | Evidence |
|---|---|---|
| Yes | $1,409,1561,23689,118081,341929$ | The exhibited rational classes supply both witnesses. |
| No | $201,249,849,1281,3049,4201$ | Even the image from the 4-Selmer group omits $011$. |
| Open from these inputs | $132697$ | The exhibited classes give $000,101$. All sixteen lift through 4. |

On 132697 the remaining question is precisely whether **79 sees a rational non-double**. We already have one at 379 and one at 47. The [search](../reports/one/plan.md) cannot certify a negative answer by exhaustion of its budget.

With [OpenAI, Theorem 1.2, 19 December 2026](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2), the [nonzero quadratic coefficient](../reports/one/intervals.txt) bounds the rank by two. The [two independent classes at 17](which-ten.md#keep-all-five-local-curves) exhaust the dimension since there is no rational 2-torsion. The middle bit $D$ vanishes on both generators, hence on the entire rational image. Thus 79 sees only doubles and the exchange is impossible. The larger image from the 4-Selmer group still admits $011$.

## Can greater precision cost us another movement?

On 118081 fix arbitrary positive integers $a,b$. Prescribe entire points modulo $47^a$ and $991^b$, including points near infinity. **The pair occurs on a single rational point if and only if its two reductions modulo the primes agree on being doubles.** Moreover the pair already fixes the rational class modulo doubles through $u,v$ above.

Necessity is the common row $1000$. For sufficiency, $T$ has orders 56 and 936 at the two primes. Count the points and multiply $T$ by the group order divided by each of its distinct prime divisors. None gives $O$. For higher powers repeat the [formal parameter calculation of §11](which-ten.md#can-we-insist-on-the-whole-point-at-47). Put $n=\#E^d(\mathbb F_p)$ here and $z=-X'/Y'$ near infinity.

| $p$ | $T\bmod p^2$ | $(n-1)T\bmod p^2$ | $z(nT)/p\bmod p$ |
|---:|---|---|---:|
| 47 | $(458,607)$ | $(364,2166)$ | 35 |
| 991 | $(913401,288448)$ | $(159250,821472)$ | 797 |

Each last entry is nonzero. Successive multiplications by $p$ raise its parameter valuation one step at a time, so $T$ generates at each precision. The two 2-primary components still have order eight. In units of $T$ the contributions of $K$ are 2 and 0 modulo eight since $K=34T$ modulo 47 and $13K=O$ modulo 991.

For targets $s,t$ modulo eight with the same parity, choose $j=t$ and solve $2i=s-t$ modulo eight. Subtract $iK$ from the targets. The remaining odd components prescribe $j$ modulo $7\cdot47^{a-1}$ and $117\cdot991^{b-1}$. These moduli and eight are pairwise coprime. Combine the three prescriptions and use $iK+jT$.

Every attainable pair through 4 thus has all its finer representatives available. The two marks through 4 already fix the rational class modulo doubles. Further digits can restrict the point within that class. The point may depend on the precisions.

## Replay

~~~sh
python3 -B experiments/interchange.py --keep 47
python3 -B experiments/interchange.py --keep 991
python3 -B experiments/interchange.py --keep 47 991
python3 -B experiments/interchange.py --first
python3 -B experiments/interchange.py --scan
python3 -B experiments/interchange.py
python3 -B -m unittest discover -s experiments -p test_interchange.py -v
lake build Client.Interchange
~~~

In the [experiment](../experiments/interchange.py) give `--keep` any nonempty list of good odd primes on 118081 with one root and group order divisible by four. Each line supplies the possible parities of $i,j$ and, when possible, coefficients for an exchange. The trials keep the reductions modulo doubles, modulo fourth multiples and in full, respectively. The coefficients need not be the smallest.

For the full reductions strip off the odd parts by multiplying each local point by the odd part of its group order. Compare the lists of multiples of $K$ and $-T$ simultaneously at all primes for one period of the largest 2-part. This suffices since $K,T$ span modulo doubles and repeated substitution spans modulo every power of two. For a match multiply both coefficients by the least common multiple of the odd parts. This restores the full requirement without changing the parities.

[Scan](interchange-scan.txt) · [Marks and movements](interchange-marks.txt) · [Independent checks](../experiments/test_interchange.py). The scan bound limits the places tried. It imposes no height bound on the rational movement.

Use `criterion`, `same_rivals` and `clear` in [`Dovetail.Interchange`](../Dovetail/Interchange.lean) for an arbitrary record with the stated subtraction or doubling laws. The [client](../clients/Client/Interchange.lean) checks replacement, both orientations, the exact image through 4 and the impossibility of joint halving. The descent, the identification of the local rows and the higher precision argument remain on paper.
