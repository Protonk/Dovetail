# Eight classes and two rational questions

19 December 2026 · [What cancellation tells us](README.md) · [Another proof at 233](proof.md) · [Replay](../../experiments/test_cancellation.py)

Fix $d=118081$. Use the [original and primed equations](../three/descent.md#the-common-space)
$$
E:y^2+xy=x^3-x^2-79x+289,\qquad
E^d:Y'^2=d^3 h(X'/d),\qquad h(x)=x^3-3x^2-1264x+18496 .
$$
Write $U=11,V=6,L=13$ in the common 2-Selmer group $W$ as in the [question](README.md). Our quartic is
$$
F(t)=t^4+2t^3-3t^2-120t+256,\qquad C:d z^2=F(t).
$$
Use the smooth projective model. Write $M=\mathbb Q[\tau]$ with $F(\tau)=0$. The [irreducibility and discriminant](../fable-04/quartic.md) will matter. In this file a global class means a class in
$$
M^\times / \big(\mathbb Q^\times M^{\times2}\big).
$$
**Keep the global units** in this calculation. A class is admissible when its norm is $d$ times a square and it comes locally from a point of $C$ at every place, via the slope $t-\tau$ with the conventions at roots and poles of [Bruin–Stoll §2, p.3](https://arxiv.org/pdf/0803.2052#page=3) [TWOCOVER@3]. Their equation is $y^2=dF(t)$ with $y=dz$.

## Sixteen lifts and eight classes

Write $S=\operatorname{Sel}_4(E^d)$ and $\pi:S\to W$ for the map induced by doubling on torsion. By the [first pairing](../one/README.md#why-the-coefficient-cannot-be-asked-to-force-this-sign), $\pi$ is onto. The inclusion of 2-torsion induces an injection $j:W\to S$ with image $\ker\pi$. Indeed $E^d(\mathbb Q)[2]=0$ by the cubic, so the cohomology sequence gives injectivity and exactness. For elements in the image of the inclusion the local Selmer condition at either level is triviality of the same class in local $H^1(E^d)$. Also $j\pi$ is multiplication by two. Thus every fibre has sixteen elements, and $S$ is free of rank four over $\mathbb Z/4$ by lifting a basis of $W$.

The [slope construction](../one/quartic.md#the-curve-representing-a-class) gives the 2-cover $C\to E^d$ of class $L$. Over $\mathbb Q(\sqrt d)$ identify a point with the residual point $R$ on $E$ and send it to $D=2R-B$, where $B=(1,14)$. Subtracting a half of $B$ identifies this map geometrically with doubling. In these coordinates its translating cocycle is precisely the Kummer cocycle of $B$ on the original 2-torsion. Indeed conjugation exchanges $R$ with $B-\bar R$ on the cover and acts by negative conjugation on the twist.

A lift $Z$ of $L$ is an everywhere locally soluble 4-cover. Factor multiplication by four as two doublings. Twisting by a translating cocycle twists the intermediate curve by twice that cocycle. This gives a two-cover of $C$. The identification of the intermediate 2-cover with $C$ is unique because its rational automorphisms over $E^d$ are $E^d(\mathbb Q)[2]$. Conversely composing a two-cover of $C$ with $C\to E^d$ gives a 4-cover, since geometrically every such two-cover is doubling after identifying $C$ with $E^d$. The intermediate curve is recovered by quotienting by the subgroup killed by two in the deck group. These operations are inverse on isomorphism classes. Locally, the image on $E^d$ of a soluble 4-cover is the coset modulo quadruples specified by the local Kummer class. See [Cremona et al., Prop. 1.14 and Remark 1.15, pp.8–9](https://arxiv.org/pdf/math/0606580#page=8) [NCOVER@8] and [Bruin–Stoll §3](https://arxiv.org/pdf/0803.2052#page=4) [TWOCOVER@4].

The involution $z\mapsto-z$ on $C$ sends $R$ to $B-R$ and $D$ to $-D$. It acts on lifts by $Z\mapsto-Z$. There are no fixed lifts since $2Z=j(L)\ne0$. By [Bruin–Stoll, Theorem 3.4, pp.5–6](https://arxiv.org/pdf/0803.2052#page=5) [TWOCOVER@5], admissible classes correspond exactly to the locally soluble two-covers modulo this involution. There are therefore **eight**. They can be translated freely and transitively by $W/\langle L\rangle$, since changing $Z$ by $j(L)$ gives $-Z$.

A crucial detail of that theorem is the identity on the two-cover
$$
t-\tau=\delta\,\ell^2/q ,
$$
where $\delta$ is a single global representative, $\ell$ is a linear form over $M$ and $q$ a rational quadratic form. At each completion we may choose a local point of the same cover avoiding the finitely many exceptional points. A smooth locally soluble curve has infinitely many points there. This allows different local slopes while keeping one global class throughout.

## The three readings

For a lift $X$ let $s_p(X)$ be $[n_p]$ times the reduction of any local representative, where the twist group has order $4n_p$. This kills quadruples. The unique nonzero point killed by two is $H_p$. The row $\lambda_p$ reads the coefficients of $w\in W$ by taking the dot product modulo two with the mask shown. In particular
$$
s_p(j(w))=\lambda_p(w)H_p.
$$

| $p$ | $n_p$ | $H_p$ | Two halves of $H_p$ | Row mask | $s_p(K)$ | $s_p(T)$ |
|---:|---:|---|---|---:|---|---|
| 233 | 61 | $(48,0)$ | $(136,57),(136,176)$ | 5 | $O$ | $(136,176)$ |
| 31 | 9 | $(3,0)$ | $(25,5),(25,26)$ | 12 | $(25,26)$ | $(25,26)$ |
| 19 | 3 | $(14,0)$ | $(16,2),(16,17)$ | 2 | $O$ | $O$ |

$K,T$ are the [rational points of labels 8 and 9](../one/pair.txt). The checks enumerate the groups and evaluate the rows on the original four basis points. Indeed at each prime the two good local Kummer images modulo doubles are the same unramified line, including at 19 where $d$ is nonsquare. The nonzero element is detected by multiplication by half the respective group order, since the 2-primary part is cyclic. This explains how the row transfers. On a local Kummer representative of $w$ the inclusion $j$ is represented by its double.

All three rows read 1 on $U,V$ and 0 on $L$. Hence the two ends read halves and $s_p(Z)=c_p(Z)H_p$ for a lift of $L$. The three bits $c_p$ are unchanged by negating $Z$. The joint kernel of the rows is exactly $\{0,L\}$. Translating by $j(w)$ adds the three row values. Consequently the three bits label the eight admissible classes bijectively.

## The eight representatives

Take the [generator and global unit from the visit](../fable-04/local.md)
$$
\xi=36\tau^3+174\tau^2+384\tau-3241,\quad
\epsilon=732022\tau^3+3468336\tau^2+7273680\tau-68130577.
$$
Put $A_1=-2-\tau$, $A_2=-5-\tau$. For bits $a,b,c$ our representatives are
$$
\boxed{\delta_{abc}=\xi\, A_1^a A_2^b\epsilon^c,\qquad
(a,b,c)=(c_{233},c_{31},c_{19}).}
$$

### Local existence

The four factors $\xi,A_1,A_2,\epsilon$ have norms $d,22^2,34^2,1$. At infinity $M$ has only complex places. At any odd prime other than $d$ all valuations of the product are even. For each of the two linear factors this follows because only one prime, of degree one, can divide it over a given odd prime. The power order is maximal there since the odd discriminant is squarefree. The image of $\tau$ is specified in the residue field, so the whole norm valuation falls at that prime. The other two factors are units there.

For $dF$ at those odd primes the leading coefficient is a unit and the discriminant valuation is at most one, including at 117223. In genus one the inequality of [Bruin–Stoll, Lemma 4.3, pp.6–8](https://arxiv.org/pdf/0803.2052#page=6) [TWOCOVER@6] becomes $\sqrt p+1/\sqrt p>2$. Therefore each of these unramified classes of the right norm occurs locally.

At $p=d$ the quartic has a single simple linear root 24925 and an irreducible cubic factor. Take $t=24925+kd$ such that $F(t)/d$ is 1 modulo $d$, possible by the nonzero derivative. This gives a local point. Both $t-\tau$ and $\delta_{abc}$ have valuation one on the linear component and zero on the unramified cubic. Their quotient is a unit of square norm. Its two residue square characters agree, since the norm of a finite field element preserves the quadratic character. A common scalar unit can make both squares since both residue degrees are odd. Hensel lifting finishes the comparison.

At 2 the twist is split. Use the [integral basis and unit square test](../fable-04/local.md#all-places-over-2). Here $\sim$ allows just a local scalar and squares. Write
$$
S_0=2+\tau+(\tau^2+\tau)/2,\qquad J=-17-5\tau.
$$
The next table gives a unit and a square root modulo 8 in that basis.

| Unit | Root |
|---|---|
| $7\xi$ | $(7,7,7,6)$ |
| $3 A_2 S_0^2/4$ | $(7,5,7,6)$ |
| $\epsilon J S_0^2/4$ | $(7,6,6,4)$ |

Thus $\xi\sim A_2\sim 1$ and $\epsilon\sim J$. For the product use the exact identity
$$
A_1 J(322-25\tau)=
\left(142+\tau+(12-\tau)(\tau^2+\tau)/2\right)^2 .
$$
The four local possibilities $1,A_1,J,322-25\tau$ come from slopes $\infty,-2,-17/5,322/25$. The homogenized quartic values are $1,22^2,654^2,108266^2$. This proves local existence at every place.

### Which class cancels?

At each of the three primes $F$ has two linear roots and an irreducible quadratic $G$. For a unit representative let $\rho_p$ be the quadratic character of the ratio of its two linear components. Reordering the roots leaves $\rho_p$ unchanged. Common scalars and squares cancel. Direct substitution gives

| $p$ | Roots | $G(t)$ | $\rho_p(\xi)$ | $\rho_p(A_1)$ | $\rho_p(A_2)$ | $\rho_p(\epsilon)$ | $\rho_p$ when $s_p(Z)=O$ |
|---:|---|---|---|---|---|---|---|---|
| 233 | 121, 137 | $t^2+27t+172$ | $-$ | $-$ | $+$ | $+$ | $-$ |
| 31 | 7, 30 | $t^2+8t+21$ | $+$ | $+$ | $-$ | $+$ | $+$ |
| 19 | 5, 7 | $t^2+14t+16$ | $-$ | $+$ | $+$ | $-$ | $-$ |

Here is the check of the last column independently of the chosen generators. For a primitive slope $u/v$ the quadratic component of $u-v\tau$ is a unit of residue norm $G(u,v)$, the homogenization. Its full norm is $d$ times a square. Thus the ratio character of the linear components after removing even valuations is
$$
\rho_p=\left(\frac{d\,G(u,v)}p\right).
$$
This handles reductions onto a root, where the uncorrected product of linear factors is zero. Use generic local points as above, so the reduction can hit a root even though the actual slope avoids it.

Enumerate all projective slopes over $\mathbb F_p$ with $dF(u,v)$ square or zero. At an affine nonroot $t$ put $S=t^2+t-2$. The [residual equation](../one/quartic.md#the-curve-representing-a-class) gives the abscissa of $D$ by the chord from one residual point to the negative of the other,
$$
X'=d\left(\frac{((2t+1)S-58)^2}{F(t)}-5-4S\right).
$$
At a root the two residual points coincide so $D=O$. At infinity $X'=4d$ from $R=O,B$. These reductions are valid on the smooth quartic at the three good primes. The [replay](../../experiments/test_cancellation.py) checks both possible ordinates, whose readings agree. At 19 cancellation occurs for $5,7,10,13$ and agreement for $1,15,16$. At 31 the two lists are $\infty,2,4,7,8,9,15,27,29,30$ and $0,3,6,11,12,13,18,23,26$. At 233 they have sizes 62 and 61. This proves the last column, and the sign changes in the other columns prove the boxed formula.

### The generator comparison

Now allow a global unit at 2 as in the visit. The unit $\epsilon$ disappears and $A_2$ is already trivial. At the two linear roots $864,504\bmod1024$ the unit parts of $A_1$ after dividing by 2 are $7,3\bmod8$, of ratio 5. All global units and common scalars give ratio 1 by [the unit calculation](../fable-04/local.md#two-readings-and-the-unit-ambiguity). Thus the comparison succeeds exactly for $a=0$. It detects cancellation at 233 before we have a rational point of class $L$.

## Two rational questions

Translation by twice $T-K$ changes just $a$, and translation by twice $K$ changes just $b$. These translations are defined over $\mathbb Q$ and invertible. A rational point of class $L$ lifts to a rational point on $C$ by the [trace criterion](../three/descent.md#from-a-rational-class-to-a-line). Its slope determines the class of its 4-Kummer lift up to sign by the covering construction. Conversely a rational slope of square class $\delta$ supplies a point of $C$ by the norm condition, and hence a point of class $L$. Therefore existence reduces exactly to the two systems below, one each for $c=0,1$.

For $v=v_0+v_1\tau+v_2\tau^2+v_3\tau^3$ require
$$
\operatorname{coeff}_{\tau^2}(\xi\epsilon^c v^2)=
\operatorname{coeff}_{\tau^3}(\xi\epsilon^c v^2)=0,\qquad
(v_0:v_1:v_2:v_3)\in\mathbb P^3(\mathbb Q),
$$
reducing modulo $F$. A nonzero solution gives a linear element. Its $\tau$ coefficient cannot vanish, since a scalar has square norm and $d$ is nonsquare. Conversely absorb the rational scalar into the two coefficients of the linear element. This proves both directions. Enumerating primitive integer vectors finds a witness if one exists. This procedure can run forever on an empty system.

The two classes are distinct even though their representatives generate the same ideal. They are exchanged by multiplying by the global unit $\epsilon$. If either has a rational witness then all four classes with that last bit have witnesses. If both do, subtract the two rational points of class $L$ and write their difference as $2N$. Then $\lambda_{19}(N)=1$. The labels of $K,T,L$ span the kernel of that row, so the rational image is all of $W$. Conversely a full rational image gives both last bits by translation. Thus the number of rational slope classes is 0, 4 or 8. Which case occurs is open.

### Where the unit was hiding

The [old row at 19](../../paper/which-ten.md#which-fourteen) already reads the second coefficient alone. Take the original $P_2=(-9,19)$ and the line to $-B=(1,-15)$. Its slope is $-17/5$, giving the element $J$ used at 2. In fact we have an equality over the **global** field. In the integral basis from the visit put $q=(82329,-790,-10883,-6646)$. Then
$$
q^2=\epsilon(-17-5\tau).
$$
This was found by interpolating choices of complex square roots and verified by exact multiplication. It gives a smaller representative for the second system,
$$
\xi J=101177-11923\tau-5418\tau^2-1122\tau^3.
$$
Replacing $\epsilon$ by $J$ simply rescales the variable $v$ by an invertible field element. The two systems are exchanged on the eight classes by translation by $j(2)$, the inclusion of the **label** of $P_2$. Indeed the three rows on that label read $0,0,1$. We know this translation on the Selmer group. A rational point of that label on the twist would give a rational translation by its double. Our point $P_2$ lives on the original curve.

## Can one row survive longer?

Fix any $n\ge2$ and ask which classes lift through $\operatorname{Sel}_{2^n}$ with no further conditions. If even one lift of $L$ survives, the image in $W$ contains $L$ and the independent labels 8 and 9. By the [alternating pairing argument](../one/README.md#what-happens-if-we-keep-lifting) [PAIRING@2] [PAIRING@5], its dimension can only be four or two. Hence it is four. Projecting to $\operatorname{Sel}_4$ now gives a subgroup mapping onto $W$. Doubling within this subgroup gives every $j(w)$, so the subgroup is all of $\operatorname{Sel}_4$. **Either all eight survive or none survive** at that depth. This statement concerns unrestricted lifting. A rational point has to satisfy the displayed equations over $\mathbb Q$.

## How the primes were chosen

This was an exploratory search. On 341929 and 274481 a comparison with known points led to 233 by asking for one nonzero point killed by two, group order divisible by four and the parity test from the original abscissa. For 118081 the mask 5 at 233 kills $L$ but detects 9. We then looked for a good prime with one nonzero point killed by two, group order divisible by four and row vanishing on $8,9,L$. This gave 19. Asking instead for a row vanishing on $L$ and detecting 8 gave 31. The proof checks only the selected primes and the fixed equation. It uses no frequency or minimality claim.
