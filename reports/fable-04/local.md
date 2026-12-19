# Restore the generator at 2

19 December 2026 · [Visit](README.md) · [Fable's last request](fourth.md) · [Principal ideals](quartic.md) · [Residues](local.txt) · [Program](../../experiments/quartic_local.py)

Fable asked for the class of the generator at each place over 2. This **distinguishes 118081 from 341929**, even allowing for changes of generator and a common rational factor. But 274481 has the same answer as 118081 under precisely those allowances. It has the same five local twist types, the same two exhibited classes filling 17 and the same sixteen classes lifting through 4. It also has a point of class $U+V$.

## What we compare

Use $F,L,\tau,\mathfrak P_d$ from the [preceding calculation](quartic.md). Take a generator $\xi_d$ of $\mathfrak P_d$. Here are the [checked](quartic-both.txt) and [additional](extra.txt) generators used below. Each is integral with norm $d$.

| $d$ | $\xi_d$ |
|---:|---|
| 118081 | $36\tau^3+174\tau^2+384\tau-3241$ |
| 132697 | $3\tau^3+16\tau^2+43\tau-227$ |
| 341929 | $(-40\tau^3+985\tau^2-4601\tau+6058)/2$ |
| 274481 | $\tau^3+4\tau^2+5\tau-123$ |

In $M=L\otimes\mathbb Q_2$ call $x,y$ equivalent if
$$
xy\in \mathbb Q_2^\times\,\mathcal O_L^\times\, M^{\times2}.
$$
Using a quotient instead of the product makes no difference. The scalar is common to all components, as when one clears a rational denominator. The global unit accounts for every choice of generator of the same ideal. We keep the tuples of residues too. Allowing independent units of each local field would lose the test.

## Two readings and the unit ambiguity

The quartic has two roots in $\mathbb Q_2$, congruent to 864 and 504 modulo 1024 respectively. Enumerate the roots modulo $2^{14}$. They fall in those two classes, and the derivative has valuation 3 throughout. Hensel lifting gives one root in each class and no others. At either root a unit's square class is read modulo 8.

All the roots of $F$ over $\mathbb C$ are nonreal. For $x\le2$ use $(x^2+x-2)^2+252-116x$. For $x\ge2$ put $y=x-3$ and use
$$
F(x)=y^2((x+4)^2+20)+24y+4\ \ge\ 56y^2+24y+4>0.
$$
Dirichlet's theorem gives unit rank one. The unit group modulo squares has order four. We need no fundamental unit. Take
$$
\epsilon=732022\tau^3+3468336\tau^2+7273680\tau-68130577.
$$
Its [characteristic polynomial](unit.txt) gives norm 1. At the root 1 modulo 17, $\epsilon$ reduces to 7, a nonsquare, and $-1$ is a square. At the root 2 modulo 3, $-1$ is a nonsquare. These reductions prove independence of $-1,\epsilon$ modulo squares.

| Element | At 864 | At 504 | Ratio modulo 8 |
|---|---:|---:|---:|
| $\epsilon$ | 7 | 7 | 1 |
| $\xi_{118081}$ | 7 | 7 | 1 |
| $\xi_{341929}$ | 5 | 1 | 5 |
| $\xi_{274481}$ | 5 | 5 | 1 |

The ratio of the two square classes survives both the unit and scalar ambiguities. Thus 341929 separates from 118081. A ratio of one alone would leave the third place unchecked.

## All places over 2

Use integral coordinates on the basis
$$
\mathcal B=\left(1,\tau,\frac{\tau^2+\tau}2,
                       \frac{\tau^3-2\tau^2+\tau}8\right).
$$
The last two elements have characteristic polynomials $X^4-4X^3+161X^2-1996X+5952$ and $X^4-39X^3+917X^2-1951X+1156$. This lattice contains the power basis with index 16, giving discriminant $4\cdot117223$. A further index two would give field discriminant $117223\equiv3\bmod4$, impossible. Hence this is an integral basis.

For a unit at all places over 2 being a square in $M$ is equivalent to being a square modulo $8\mathcal O_L$. For sufficiency apply Hensel at a unit square root modulo 8 in each component. The precision $3v(2)$ exceeds $2v(2)$. For necessity reduce an integral local square root. To compare units, the rational scalar must have even valuation by either linear component. It suffices to try $1,3,5,7$ and the two global unit choices $1,\epsilon$ since $-1$ is already a scalar.

Taking $z$ of coordinates $(-1,1,-1,-2)$ in $\mathcal B$ gives
$$
5\epsilon\,\xi_{118081}\xi_{274481}\equiv z^2\pmod{8\mathcal O_L}.
$$
So the two generators agree under the stated equivalence at **every** place over 2. The [exhaustive computation](local.txt) tries $8^4$ squares. Only the pair $5,\epsilon$ works. The chosen generators have different raw residues.

## A rational point on the matching twist

The [existing point search](../one/nextbox.txt) had already found 274481, with $d=83\cdot3307$. Its signs at $17,5,47,113,227$ are $+,+,+,+,-$, the same as on 118081. The old labels 8 and 9 occur, as do 2 and 13. They span $W$. The first pairing vanishes. For label 13 use
$$
13^4 F(-10/13)=274481\cdot 6^2,\qquad
(X',Y')=(32223532/3^2,\ 236720960884/3^3).
$$
This is $U+V$. It is a double at 17 and a non-double at all four other primes. No complex order is asserted for 274481. A proposed obstruction using just the common data, without further analytic input, must allow this example.

## Give back the slope

We can now try Fable's requested check against an actual rational linear element $A$ in $L$. The following are local comparisons in $M$, with the equivalence above. They do not classify global lifts. Put $B=A\xi_d S^2/k$ to make the product a unit over 2. The correction uses only a square and a rational scalar.

| $d$ | $A$ | $S$ | $k$ | $B$ in $\mathcal B$ modulo 8 |
|---:|---|---|---:|---|
| 341929 | $-88-27\tau$ | $\tau(\tau-1)^3(\tau+1)^2$ | 8192 | $(5,2,4,0)$ |
| 274481 | $10+13\tau$ | $(\tau-1)(\tau^3+\tau^2-4\tau-116)$ | 32 | $(1,7,1,0)$ |

The first slope has $27^4 F(-88/27)=341929\cdot32^2$. In the [first row](linear.txt), $5B$ is a square locally. In the [second](control.txt), no allowed scalar and unit make $B$ a square locally. Both slopes are genuine. Thus even on a curve with the desired point, its linear element can require a further class beyond the principal generator. Fable allowed additional classes. We have neither constructed the proposed eight nor identified them with a full descent.

Run `python3 -B experiments/quartic_local.py` for the comparisons and `python3 -B -m unittest discover -s experiments -p test_quartic_ideal.py -v` for the independent norm, sign, point and residue checks.
