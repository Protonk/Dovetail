# Did we bring all the points?

21 December 2026 · [Two papers as read](https://github.com/Protonk/Dovetail/tree/17b91af/paper) · [Fable’s first account](first.md) · [Inputs](inputs.md) · [Enclosures](enclosures.txt) · [Replay](../../experiments/third_road.py)

On 389a1 someone gives us two rational points and says we can make every rational point by adding and subtracting them. Test the claim on $P=(0,0)$ and $V=(56/25,371/125)$.

Can we make $(1,0)$? At 3 use $P+V$. At 5 use $6P$. Can we use the same instructions at both?

Write $Q=(1,0)$. In the group at 3, $P$ has order three and $V$ has order two. To get $Q$ from $aP+bV$ we need $a=1\bmod 3$. At 5, $P$ has order nine and $V=O$. We need $a=6\bmod 9$. There is no such $a$.

Back over the rationals, $2Q=(6,-16)$ and $3Q=V$. Replace $V$ by $Q$. The two lists generate **the same subgroup in every quotient by $2^n$ multiples**, since 3 is invertible there. A reader keeping the individual labelled points can still notice the replacement. We kept only what we could generate.

## Four questions for Fable

1. [A third road?](first.md) Fable considered function fields, partial products, Heegner points and heights. The suggested opening gives one list to two readers. The first factors the terms to date returns. The second measures their growth. We checked the first ten terms against $x(nP)$ by rational addition. An argument from the denominator alone to a height limit would need to control the numerator too. Below we keep both.
2. [I give you $P,3Q$. How could you catch me?](second.md) Fable found the same obstruction at 3 and 5 modulo triples. The size of the gap can warn us. It cannot identify the fault. Scaling one generator by three multiplies the determinant by nine. Changing the height convention can also produce a square.
3. [What if two mistakes cancel?](third.md) On the twist by 118081, give out $K,4T$ as generators and leave out the factor of sixteen coming from the 2-primary obstruction group. The two changes cancel exactly. A reader at 17 can catch this pair even if the numerical fit is perfect. Fable asked for a proof that $K,T$ generate.
4. [How deep?](fourth.md) After receiving the denominator argument below, Fable proposed using the size of the first unequal gap to predict which lift fails. The visitor asked whether our duplication estimate transfers to the twist. Its proof is a polynomial identity and a bound on **all** primitive pairs of integers. It transfers.

The four replies are preserved as received. In the second reply, a search for a local disproof may run forever. Deciding whether a specified point is a triple is a different task. One can solve the multiplication equation over the rationals. The equalities in the third reply’s comparison table need hypotheses and exact values beyond the displayed numerical intervals. We use no judgment from the visit about the status of proposed general theorems.

## Can we account for every point?

Use the two rank-two results in [*Start at the Other End*, §7](../../paper/start-at-the-other-end.md#7-a-curve-we-can-finish-twice) and [*Which Ten?*, §11](../../paper/which-ten.md#what-does-19-decide). Neither needs a leading-coefficient formula. Take the canonical height pairing with squared length
$$
 H(P)=\lim_{j\to\infty}4^{-j}h_x(2^jP),\qquad
 h_x(P)=\log\max(|u|,|v|),\qquad x(P)=(u:v)
$$
in primitive integers. At infinity use $(1:0)$. This is [STEIN@10], printed p.4. The diagonal is twice the one in [the earlier calculation](../third-direction/calculation.md). Write $D$ for the determinant on the two points offered and $I$ for their index in the free group.

If every nonzero lattice vector has squared length at least $m>0$, then
$$
 I^2\le \frac{4D}{3m^2}.
$$
Indeed a shortest vector is primitive, so complete it to a basis. Subtract a multiple of the first vector from the second until the projection onto the first has length at most half the first length. The second is at least as long as the first. The squared area is therefore at least $3m^2/4$. The two points offered span $I$ times that area.

**389a1.** For the equation $y^2+y=x^3+x^2-2x$, the tangent gives
$$
 x(2P)=\frac{x^4+4x^2-2x+3}{4x^3+4x^2-8x+1}.
$$
Use the homogeneous quartics and the [degree-seven certificate](../third-direction/calculation.md#a-bound-valid-at-every-step). Here the two identities give $389u^7$ and $389v^7$. The largest absolute row sum is $1728$, so $|h_x(2P)-4h_x(P)|\le\log 1728<8$. After $j$ doublings the remaining error in $H$ is at most $8/(3\cdot4^j)$.

If $H\le1/4$, then $h_x\le1/4+8/3<3$. Try all numerators of absolute value at most 20 and positive denominators at most 20. The denominator polynomial above must be a rational square, since it equals $(2y+1)^2$. This leaves [thirteen abscissas](enclosures.txt). Three doublings put every one above $1/4$. This excludes torsion as well. For $P,Q$, six doublings give $0.151795\le D\le0.153071$. Thus $I^2<4$. The two generate.

**118081.** On the primed model in [§10](../../paper/which-ten.md#10-which-prime-sees-only-doubles), set $d=118081$ and $x=X'/(4d)$. Every affine rational point satisfies
$$
 \left(\frac{Y'}{4d}\right)^2=d(4x^3-3x^2-316x+1156).
$$
The prime $d$ is one at which the cubic has no root. If $x$ were integral there the right side would have valuation one. **Every such $x$ has $d$ in its denominator.** So $h_x\ge\log d$.

Over $\mathbb Q(\sqrt d)$ the substitution gives the original curve with this very $x$ and $2y+x=Y'/(4d\sqrt d)$. Hence doubling uses [the original quartics](../third-direction/calculation.md#a-bound-valid-at-every-step). Their bound 24 applies even if $y$ is irrational. Scaling $X'$ by a fixed rational changes its logarithmic height by a bounded amount and leaves the limit unchanged. We obtain
$$
 H\ge \log d-24/3>3.67 .
$$
This also excludes torsion. The same argument gives $H\ge\log d-8$ throughout the family of §10, by applying the valuation argument at every prime dividing squarefree $d$. The bound may be uninformative for small $d$.

On the two positive points $K,T$ of [§11](../../paper/which-ten.md#11-can-we-keep-47-fixed), five doublings give $617<D<619$. Taking $m=3.67$ gives $I^2<64$. **Only 2, 3, 5 and 7 remain to try.**

If a prime $\ell$ divides $I$, some $aK+bT$ is an $\ell$-multiple with $(a,b)$ nonzero modulo $\ell$. Indeed the two columns of basis coordinates would be dependent modulo $\ell$. At 17, $K,T,K+T$ all lie outside the six doubles, excluding 2. For odd $\ell$, reduce at a good prime $p$ in the table and multiply by $\#G_p/\ell$. Every $\ell$-multiple goes to $O$. Record the one surviving line in coefficient space.

| $\ell$ | $p$ | $\#G_p$ | $K$ | $T$ | Surviving $(a,b)$ up to scale |
|---:|---:|---:|---|---|---|
|3|17|24|$(10,4)$|$(15,13)$|$(0,1)$|
|3|19|12|$O$|$(4,16)$|$(1,0)$|
|5|5|10|$(0,1)$|$(2,2)$|$(1,3)$|
|5|43|40|$(37,29)$|$(18,25)$|$(1,2)$|
|7|3|7|$(2,1)$|$(0,2)$|$(1,4)$|
|7|47|56|$(16,11)$|$(35,43)$|$(1,1)$|

The two rows for each prime leave no common line. Even at $p=\ell=5$ we use only that reduction respects multiplication. Thus **$K,T$ generate the full rational group**. This step needs the rank upper bound. An extra independent direction would escape a test of the index inside a plane.

## What could a perfect fit hide?

For an offered pair write $A$ for its height determinant times the full real period times the finite Tamagawa product. Write $b=L''(1)/2$ with all Euler factors, the positive third gap (left less right). These curves have trivial torsion. Only if we import the [BSD leading-coefficient formula](https://www.wstein.org/books/bsd/bsd/node25.html) do we assert
$$
 \frac bA = \frac{|\mathcal X|}{I^2}.
$$
Here $\mathcal X$ is the Tate–Shafarevich group. [WILES@2], Remark 1, distinguishes this formula from the rank assertion. The equality of ranks alone supplies no such equation.

| Offered pair | $I$ | Enclosed $A$ | Independent interval for $b$ |
|---|---:|---|---|
| $P,Q$ | 1 | $[0.756003,0.762355]$ | $[0.743782,0.775164]$ |
| $P,3Q$ | 3 | $[6.804033,6.861190]$ | same |
| $K,T$ | 1 | $[10.680612,10.696424]$ | $(145,197)$ |
| $K,4T$ | 4 | $[170.889800,171.142770]$ | same |

The two $b$ intervals come from [389](../../paper/start-at-the-other-end.md#7-a-curve-we-can-finish-twice) and [118081](../one/bounds.md), with the latter rounded out as in §10. On the last line an experimenter could omit the obstruction factor and see agreement at this precision. The known 2-primary factor is sixteen. The unwanted index contributes exactly sixteen in the opposite direction. At 17, $4T=O$ locally. The pair can supply only two of the four classes modulo doubles. That convicts the pair independently of the numerical comparison.

**Run it backwards.** On 118081 with the correct pair, suppose we admit the full conjecture. Then $13<b/A<19$ traps the order of $\mathcal X$. A finite Tate–Shafarevich group here has a perfect alternating Cassels–Tate pairing and hence square order. Only sixteen fits. In particular the formula predicts
$$
 170.889800\le b\le171.142770.
$$
The wider enclosure alone has not established this improvement.

We can withhold the descent in §11 for this conditional prediction. Use rank equality and the independently established analytic order two as the rank input instead. The sixteen classes of $W$ in §10 leave four in $\mathcal X[2]$ after allowing for the four rational classes. A group of order sixteen with four elements killed by two and a perfect alternating pairing has to be $(\mathbb Z/4)^2$. The other possibility $\mathbb Z/8\oplus\mathbb Z/2$ would put twice the first generator in the radical. Thus
$$
 W_n/R_d\simeq 2^{n-1}\mathcal X[2^n]
$$
has sizes $4,4,1$ at $n=1,2,3$. **All sixteen initial classes lift through 4. Only four lift through 8.** Now uncover [the independent pairing calculation](../../paper/which-ten.md#what-does-19-decide). It finds that drop without the formula. This is a comparison with a known answer. The full record at three primes can still change [through 32](../../paper/which-ten.md#13-back-to-13).

The group argument uses the [Cassels–Tate pairing](https://arxiv.org/abs/math/9911267) modulo its divisible kernel, trivial under finiteness. A finite abelian group with such a perfect alternating pairing splits into pairs of equal cyclic factors. Pair a maximal-order element with one giving a value of that order, split off the nondegenerate pair and repeat. For 389 the same conditional comparison confines the order to one. For neither curve do we infer the odd part from rank equality or from numerical agreement.

**What would we ask on a fresh curve?** Suppose the four-dimensional $W$ of §10, rank two and a basis are given. Include the torsion denominator in $A$ if needed. Assuming the full formula, the 2-primary part consists of a single pair of cyclic groups of order $2^k$, since $\dim\mathcal X[2]=2$. Then $b/A=4^k s^2$ for some positive odd integer $s$. The first drop is from $W_k$ to $W_{k+1}$. An interval containing several such values can still name the drop if they all give the same $k$. Can we date that drop before doing the next descent?

## How the intervals were obtained

* **Heights.** Polarize using $H(L+M)-H(L)-H(M)$ divided by two. The [earlier log bounds](../third-direction/calculation.md#a-bound-valid-at-every-step) use 64 leading bits, 18 terms for the logarithm and an explicit positive tail. The twist calculation doubles both endpoints after rounding out in units of $10^{-12}$. Use rational intervals throughout. Round the displayed results out to millionths only after multiplying.
* **Periods.** Write $r<s<t$ for the roots of $4x^3+4x^2-8x+1$ on 389, or $4x^3-3x^2-316x+1156$ on the twist. Take $d=1$ in the first case. The minimal differential on the positive branch is $\mathrm dx/\sqrt{4d(x-r)(x-s)(x-t)}$. For the twist use $X'=4u+d-1,\ Y'=8v+4u$ to put the equation in integral coordinates with differential $\mathrm du/(2v+u)$. The discriminant is $468892d^6$, with every prime valuation below twelve, hence minimal. Here $u=d\cdot x-(d-1)/4$. Both branches above $t$ give one real component. Translation gives the other the same measure. Thus the full period is $2\pi/M(\sqrt{d(t-r)},\sqrt{d(t-s)})$ by [the AGM integral, DLMF 19.8.4](https://dlmf.nist.gov/19.8.E4). Bisect each root bracket 40 times, round square roots out to $10^{-14}$, and keep the lower geometric and upper arithmetic means after six iterations. The [Machin bounds](../../experiments/companions.py) bracket $\pi$.
* **Finite factors.** We import 1 on 389 and $2\cdot1\cdot1$ at $2,117223,118081$ respectively on the twist from [PARI/GP 2.17.1](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellglobalred), [control output](control.txt). Neither generation proof uses these inputs.

~~~sh
python3 -B experiments/third_road.py
python3 -B -m unittest discover -s experiments -p test_third_road.py -v
~~~

**First trials.** The exploratory [GP input](first.gp) requested 55 decimal digits. Its [output](first-stdout.txt) has no certified tails. The first order scan [stopped at 5](first-stderr.txt) when we tried to invert the denominator of $V$. Reduce $Q$ first and triple in the local group. The [corrected run](control.txt) is reproduced below. Both saved outputs trim a trailing space after the heading 389. The untrimmed first stdout has SHA-256 `a91382649d3740239936128b2ba7ef7cf5fdd6b299a818bd4fd7b81ad23399fc`. In the separate search for 5 and 7 the first filter skipped good primes and printed nothing. Correcting it gave [these four rows](remaining.txt). The [controls](../../experiments/test_third_road.py) use the individual primes directly.

~~~sh
cd reports/fable-07
{
  sed 's/ellorder(G,V)/ellorder(G,ellmul(G,Q,3))/' first.gp
  echo 'print("389 global reduction ",ellglobalred(C));print("twist discriminant ratio ",L.disc/(468892*d^6))'
} | gp -fq | sed 's/ $//'
~~~

**Visit record.** The isolated checkout contained the two Markdown papers at `17b91af` and the five referenced figures. Claude Fable 5.2 used Read five times, covering both texts. The checkout ended clean. We matched all four invitations and responses to the native record and Berman’s sitting receipts. No denials or limitations were reported. Closed Berman episode `episodes/dovetail-seven-qbilckri` verified with SHA-256 `a2577cddfc29bb428ba1d66d7918e5fc4abbfd3f696092eba99a7cec66edb184`.
