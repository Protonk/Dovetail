# Has Bob kept the distinction between the two tens?

18 December 2026 · [Which ten?](last-prime.md) · [First plan](euler-input.md) · [First run](euler-run.txt) · [Extension](euler-more-input.md) · [Forty trials](euler-more-run.txt)

**19 December.** [Which Ten?, §§5–7](../paper/which-ten.md) locates the missing sign at new bad primes. The paper writes $d_0$ for the integer $b$ below and reserves $b$ for the cubic root.

On [Stein's equation](four.md#try-to-spend-it-again)
$$
E\colon y^2+xy=x^3-x^2-79x+289
$$
ask for **one** rational point reducing to $O$ at 5 and 11. Fix its reduction at 17. Which reductions at 13 can accompany it?

At 17 | On $E$ at 13 | Is $(5,10)$ among them?
---|---|---
$(7,7)$ | The ten doubles | No
$(8,2)$ | The ten non-doubles | Yes

In the original problem both workers have the equation. The [four points and rank bound](last-prime.md#why-there-are-no-more) already answer this question. What if we give a reader only parts of Bob's input? Throughout, replies are genuine data of a single elliptic curve over $\mathbb Q$. We compare to the displayed model, with no marked rational point supplied.

## With the conductor

Suppose the reader knows **the exact conductor** $N=2\cdot117223=234446$. Give it $a_p$ for all primes through 14653 and also $a_{117223}$. Agreement with $E$ at these 1717 primes suffices to recover the table. We make no minimality claim.

1. By modularity we compare normalized weight-two newforms at the same squarefree level with integer coefficients and trivial character [ISOGENY@19] [ISOGENY@23]. We have exact equality at both primes of the level, including $a_2=-1$ and $a_{117223}=1$. Take $I=\{2,117223\}$ in [Sturm's theorem, Stein p.174](https://wstein.org/books/modform/stein-modform.pdf#page=188) [MODFORM@188]. The prime bound is
$$
\frac{2[\mathrm{SL}_2(\mathbb Z):\Gamma_0(N)]}{12\cdot 2^{\#I}}
=\frac{2\cdot3\cdot117224}{48}=14653.
$$
Apply the congruence for every rational prime ideal. Each difference of coefficients is divisible by every prime, hence zero.
2. [Faltings–Tate](https://math.mit.edu/classes/18.783/2021/LectureSlides24.pdf#page=22) [ISOGENY@22] gives a rational isogeny. This step alone also applies given equality at all but finitely many primes, or equality of the entire $L$-function.
3. For this semistable $E$ there is no Galois-stable line in $E[\ell]$ for any prime $\ell$. For $\ell\ge11$ use [Mazur, Theorem 4](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=3) [MAZUR@3]. For $\ell=2,5$ the good Frobenius polynomial at 3 is $t^2+3t+3$ and has no root modulo $\ell$. For $\ell=3,7$ use $t^2+4t+5$ at 5. A stable line would supply a root. Now take a rational isogeny out of $E$ of least degree to the other curve. For any prime dividing its degree the kernel meets $E[\ell]$ nontrivially, hence contains it all. The isogeny then factors over $\mathbb Q$ through multiplication by $\ell$, contradicting minimality. Its degree is one.

Thus we can use the displayed model and the previous proof. The possible identifications differ by sign since $j=3801^3/468892$ is neither 0 nor 1728. Negation preserves every class modulo doubles. The test identifies the curve and the rule. To select a row of the table we still need the proposed entry at 17.

## Without the conductor

For **every finite set** $S$ of queried primes, for **each** row of the table and **each** of the twenty targets at 13 there is a curve with the same reduced equations and local isomorphism classes as $E$ at $S$ and a rational point giving that combination. The curve may depend on both $S$ and the target.

Enlarge $S$ by $2,3,5,11,13,17,117223$. In coordinates $U=4x,V=4(2y+x)$ put
$$
f(U)=U^3-3U^2-1264U+18496,\qquad V^2=f(U).
$$
Let $T$ contain the primes among 13 and 17 with affine targets $(U_p,V_p)$. Put
$$
m=8\prod_{p\in S\setminus(\{2\}\cup T)}p,\quad
c=\prod_{p\in T,\ V_p=0}p,\quad u=k+1/m^2,\quad F=m^6f(u).
$$

* Take the least $k\ge40$ with $u\equiv U_p\bmod p$ at each affine target. When $V_p=0$ impose also $f(u)\equiv c^2\bmod p^3$. This extra condition lifts a simple root by good reduction. The Chinese remainder theorem applies since $m$ is a unit there. Then $F$ is a positive integer, $F\equiv1\bmod m$ and $c^2\mid F$.
* Take $b=c+jm$ with the least $j\ge0$ satisfying $bm^3V_p\equiv c\bmod p$ when $V_p\ne0$ and $bm^3\equiv1\bmod p$ otherwise. Put $D=b^2F/c^2$. At an ordinary target $F\equiv m^6 V_p^2\bmod p$. At a zero of $V_p$ the lift gives $F/c^2\equiv m^6\bmod p$ since here $c=13$. Thus $D\equiv1$ modulo $m\prod_{p\in T}p$.

In particular $D$ is a local square everywhere queried, including at 2 since $D\equiv1\bmod8$. On the twist
$$
Y^2=D^3f(X/D),\qquad (X,Y)=(Du,DbF/(cm^3))
$$
the indicated point satisfies the equation by substitution. It reduces to $(U_p,V_p)$ at the affine targets. The poles of $X$ give $O$ at 5 and 11 and at 13 when requested. Returning by $x=X/4,\ y=(Y-X)/8$ gives integral model coefficients
$$
(1,(-3D-1)/4,0,-79D^2,289D^3).
$$
These agree with the original coefficients modulo every queried prime, even at 2.

For a forbidden combination $D$ must be nonsquare. A rational square would carry the point back to $E$ up to signs on the four fibres, preserving all the doubling classes. If $d>1$ is the squarefree part, then $d\equiv1\bmod8$ is a positive fundamental discriminant and is locally square at both bad primes. The conductor becomes $Nd^2$ and the root number stays $+1$ [TWISTS@2]. There is no rational 2-torsion by the count of seven at 3. The point is a non-double at 17, so it has infinite order since every point of odd order is a double. The low-order theorem [WILES@4] therefore forces central vanishing. We have no comparison of the second derivatives.

## Which claim can a reader sign?

Suppose a deterministic reader using only prime replies, even with sign and central vanishing supplied, certifies the exclusion of $(5,10)$ in the first row on Stein. Use the finite set queried up to that date. The construction gives a curve answering every one of these queries identically. Inductively the reader makes the same choices and certifies a false exclusion. This argument allows adaptive queries. It gives no single rival for an infinite list. Knowing that the list of bad primes is complete would change the input.

The conductor test instead gets us back to the rational points. It gives no inequality for the [signed area](area.md). Can we use global information in Bob's calculation to deduce a restriction on the point image **from** $L''(E,1)>0$?

Replay `python3 -B experiments/euler_file.py`, `python3 -B experiments/euler_more.py` and `python3 -B -m unittest discover -s experiments -p test_euler_file.py`. All arithmetic is exact. [Controls](../experiments/test_euler_file.py) vary the conductor, omit a bad prime, change a trace and try an invalid target. The forty trials check the original coordinates after clearing denominators. All forty $D$ were nonsquares.
