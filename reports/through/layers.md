# What can we pin down without the first size?

22 December 2026 · [Sol's first account](first/layers.md) · [Arithmetic and its dependencies](../../notes/layers.md) · [Finite checks](finite.txt)

Use the curve of conductor 53771 at 5. Write $K_n$ for the degree $5^n$ layer in the cyclotomic tower and $A_n=\mathrm{Sha}(E/K_n)[5^\infty]$. Take the following inputs from [the layer calculation](../../notes/layers.md#the-lattice-before-imposing-local-conditions).

* At all layers the rank is two and there is no 5-power torsion. The divisible point groups have common image $M$ in the direct limit of the Selmer groups.
* Restriction embeds the $A_n$ compatibly into $Y^\vee=S/M\simeq(\mathbb Q_5/\mathbb Z_5)^2$, with $Y$ free of rank two and $T^2Y\subset 5Y$ for $T=\gamma-1$.
* There is **one** $m\in\{0,1,2\}$ with $A_n\simeq(\mathbb Z/5^{m+n})^2$. The point obstruction to the full local kernel and the alternating pairing are both used [to get this far](../../notes/layers.md#how-much-can-the-local-test-remove). Merely having an upper bound of 25 on that kernel would lose the argument.

## Keep the map

The group $A_n$ is killed by $5^{m+n}$. The entire subgroup of $Y^\vee$ killed by that power has its very same cardinality. Therefore, for every $n,r\ge0$,
$$
 A_n=Y^\vee[5^{m+n}],\qquad
 \operatorname{res}_{n,n+r} A_n=5^r A_{n+r}.
$$
The second answer no longer needs $m$. The old calculation gives the index $5^{2r}$. We can now name its subgroup without choosing generators. Independently guessing the smallest $m$ at each end would lose the common embedding and the fixed offset.

We can also read corestriction using the usual restriction–corestriction identity on Galois cohomology. Explicitly the additional input is that restricting a corestriction is the sum over the finite Galois quotient, with both maps respecting the locally trivial subgroups. On $Y$, put $D=\gamma^{5^i}-1$. Then $D^2Y\subset 5Y$ since $D$ is a multiple of $T$. The one-step norm divided by 5 is
$$
 1+2D+2D^2+D^3+D^4/5.
$$
This is integral and reduces to identity plus a square-zero operator. Hence the norm over $r$ steps acts as $5^r$ times an automorphism. The same holds on the dual, where reversing powers in the sum changes it by an invertible power of $\gamma$. Automorphisms preserve each full torsion subgroup. Injectivity of restriction now gives
$$
 \operatorname{cor}_{n+r,n} A_{n+r}=A_n,\qquad
 \ker(\operatorname{cor}_{n+r,n})=A_{n+r}[5^r].
$$
The prime matters. For the order-three action with polynomial $\Phi_3$ the first norm at 3 can vanish [as the earlier calculation notes](../../notes/layers.md#the-lattice-before-imposing-local-conditions).

## What the two points settle

For $P=(-5,11),Q=(1,3)$ use the [cubic coordinates](../../notes/row.md#checks-on-the-equation) $(4x,4(2y+x))$. Multiply each reduction by $\#E(\mathbb F_p)/5$.

| $p$ | Order | Image of $P$ | Image of $Q$ | Kernel on the two coefficients modulo 5 |
|---:|---:|---|---|---|
| 5 | 10 | $(4,2)$ | $(2,4)$ | $i+3j=0$ |
| 29 | 30 | $(24,20)$ | $(24,9)$ | $i-j=0$ |

Each map kills rational multiples of 5. The lines meet only at zero. Since the rank is two and there is no rational 5-torsion, the points form a basis modulo 5. If a rational point acquires a 5-division point over $K_n$, that preimage is unique there by absence of 5-torsion. All its conjugates agree, so it was rational already. The two classes remain independent at every layer, hence a basis there. Lifting a basis modulo 5 on the free part gives a basis modulo every $5^k$ because the determinant is a unit. No assertion about index at other primes follows.

## Where a small precision loses the answer

Use finite Kummer exactness and injectivity of restriction as in [the finite test](../../notes/layers.md#parity-and-the-finite-test). The two known points account for the whole point quotient. For $k\ge1$, the 5-adic valuation of the restriction index on $5^k$-Selmer groups is
$$
2\big(\min(k,m+n+r)-\min(k,m+n)\big).
$$
For $r>0$ the first $k$ giving $2r$ for every permitted $m$ is $n+r+2$. One step earlier $m=2$ gives $2(r-1)$. The original $n=0,r=1$ example shows how a guessed $m=0$ can quietly be wrong.

| $m$ | Index exponents at $k=1,2,3$ from base to first layer | Dimensions of images in base 5-Selmer at $k=1,2$ |
|---:|---|---|
| 0 | 2, 2, 2 | 2, 2 |
| 1 | 0, 2, 2 | 4, 2 |
| 2 | 0, 0, 2 | 4, 4 |

For the last column reduce $5^k$-Selmer to 5-Selmer by multiplication by $5^{k-1}$ on torsion. On the point term the map reduces the same point modulo 5 and is onto. On $A_n[5^k]$ it is multiplication by $5^{k-1}$, with image of dimension two exactly when $k\le m+n$. Thus at **any** layer the image dimensions at $k=n+1,n+2$ give the same last column. These would separate the three possibilities if measured. No such two image calculations are supplied here. In particular $m$ remains open.

Replay `python3 -B experiments/through.py`. The reduction checks are actual computations on this equation. The cyclic groups in the second part test the formulas on models for the three offsets and small $n,r$. They do not constitute a new descent.
