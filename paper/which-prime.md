# Which Prime Did You Use?

*The price of asking one question in advance*

Dovetail · 25 December 2026

## Abstract

A sender chooses a marked rational point on the unit circle and reports its coordinates modulo one of two primes, together with the prime. The receiver may also ask whether a polynomial is positive at the original point. We measure the cost of this bit by the total degree of the polynomial. On twelve points a line suffices if the prime is named before the question is chosen. A single question suitable for both primes costs four degrees. For every positive integer $k$ we construct $8k$ points for which the corresponding costs are one and $4k$, the largest finite cost possible on that many points.

---

I put twelve pins around a circle. I copy the drawing and send it to you. Both copies have the same numbers beside the pins.

I pick a pin. At the foot of my letter I write **7** and two small numbers. You consult your copy. My numbers fit two pins. I have room for one more mark.

What would you like me to tell you?

![Each thin chord joins the two pins that give the same report at the indicated prime.](prime-pairs.svg){width=96%}

On the left, try asking whether the pin is east of the centre. On the right, where I use **11** instead, try asking whether it is north.

Now the clerk who writes the extra mark goes home at noon. I choose the prime in the afternoon. You will still get the prime and both numbers. This morning the clerk sees the pin. What one question should the clerk answer, whichever prime I choose later?

**Can you do it with a straight line?**

<!-- page -->

## 1. The two letters

The pins lie on $x^2+y^2=1$. For the pin with parameter $t$ use
$$
x=\frac{1-t^2}{1+t^2},\qquad y=\frac{2t}{1+t^2}.
$$
To reduce a fraction at a prime, multiply its numerator by the inverse of its denominator modulo that prime. Both coordinates of every pin allow this at 7 and 11. For pin 0 at 7, the numerators reduce to 2 and 0, and the denominator to 2, giving $(1,0)$. The table proceeds counterclockwise from east.

| Pin | $t$ | $x$ | $y$ | At 7 | At 11 |
|---:|---:|---:|---:|:---:|:---:|
| 2 | $11/74$ | $5355/5597$ | $1628/5597$ | $(0,1)$ | $(1,0)$ |
| 5 | $13/45$ | $928/1097$ | $585/1097$ | $(5,5)$ | $(6,3)$ |
| 8 | $24/41$ | $1105/2257$ | $1968/2257$ | $(2,5)$ | $(8,5)$ |
| 11 | $31/37$ | $204/1165$ | $1147/1165$ | $(5,2)$ | $(5,8)$ |
| 4 | $29/18$ | $-517/1165$ | $1044/1165$ | $(5,5)$ | $(0,1)$ |
| 10 | $27/4$ | $-713/745$ | $216/745$ | $(5,2)$ | $(3,5)$ |
| 0 | $-35/4$ | $-1209/1241$ | $-280/1241$ | $(1,0)$ | $(5,8)$ |
| 3 | $-57/20$ | $-2849/3649$ | $-2280/3649$ | $(0,1)$ | $(0,1)$ |
| 6 | $-5/3$ | $-8/17$ | $-15/17$ | $(2,2)$ | $(6,3)$ |
| 9 | $-17/15$ | $-32/257$ | $-255/257$ | $(2,5)$ | $(3,5)$ |
| 1 | $-77/104$ | $4887/16745$ | $-16016/16745$ | $(1,0)$ | $(1,0)$ |
| 7 | $-5/24$ | $551/601$ | $-240/601$ | $(2,2)$ | $(8,5)$ |

Suppose the other numbers in my letter are $(1,0)$. With 7 they mean pin 0 or pin 1. With 11 they mean pin 1 or pin 2. If you were told the prime in time, a yes to the appropriate question on the first page would give you pin 1 in the first letter and pin 2 in the second.

### What changes at noon?

Both of us know the finite list, its coordinates and the possible primes. The person marking the pin answers $F(x,y)>0$ in the real plane. Zero counts as no. The **price** is the total degree of the real polynomial $F$. A constant answer costs zero. We charge neither for coefficient size nor for using the table.

In the late version you choose $F$ after learning the prime, before seeing either residue. In the early version you must choose one $F$ in advance. In both versions you receive the prime, the two residues and the bit. You must recover the exact pin in every case.

If you erase the prime and keep just the two least nonnegative residues, the three pins above can all send $(1,0)$. Even a freely chosen bit cannot distinguish three possibilities. That would be a different game.

<!-- page -->

## 2. Read the numbers in two orders

For a moment allow any assignment of yes and no to the pins. Keep the prime in the letter.

In the column for 7, the pairs with equal readings are
$$
(0,1),\ (2,3),\ (4,5),\ (6,7),\ (8,9),\ (10,11).
$$
In the column for 11, they are
$$
(1,2),\ (3,4),\ (5,6),\ (7,8),\ (9,10),\ (11,0).
$$

Either list gives six independent choices of which end to mark yes. This accounts for $2^6=64$ working assignments in each column. If the question must serve both columns, try giving pin 0 a yes. The first column forces a no at 1. The second forces a yes at 2. Continue in number order. The last pair closes the circuit.

Only two of the $2^{12}=4096$ assignments work for both columns. Either the even numbers get yes or the odd numbers do. To decode, open the reported column, find the matching pair and choose its member with the reported bit.

**Now read around the circle.** Give the even numbers a yes. Put the same marks in the order of the table on page 2.

![Number order forces the answers. The lower row puts those answers in counterclockwise order. Each short stroke marks a change after the pin, including the return to the first pin.](prime-orders.svg){width=98%}

Count the changes in the lower row. There are eight. Reversing every answer leaves those same eight places to cross.

A line can cross the circle only twice. Passing exactly through a pin might look like a way to save a crossing. We will deal with that on the next page. For now, try these four lines.
$$
(x-2y)(x-y)(3x-y)(x+y-1)>0.
$$
Substitute the entries in the table. The product is positive exactly at the even pins. The first three lines go through the centre. The fourth joins due east to due north.

<!-- page -->

## 3. How much does a marking cost?

Give any nonempty finite set of distinct points on the circle two colours. Let $s$ be the number of changes on a trip around the circle, counting the return to the starting point. Each change switches colour, so $s$ is even.

**Lemma.** The least degree of a polynomial positive precisely on the yes points of this set is $s/2$. For rational points we can take integer coefficients.

*Lower bound.* A constant marking is immediate. Otherwise suppose $F$ works and has degree $d$. If $F$ vanishes at a pin, subtract a positive constant smaller than its least positive value on the pins. The answers are unchanged and all the no values are now strictly negative. In each of the $s$ changing gaps the intermediate value theorem supplies a zero strictly inside the gap.

Write $z=e^{i\theta}$. On the unit circle we have
$$
x=(z+z^{-1})/2,\qquad y=(z-z^{-1})/(2i).
$$
After this substitution multiply the adjusted polynomial by $z^d$. Each monomial $x^a y^b$ contributes powers between $d-a-b$ and $d+a+b$. This is an ordinary polynomial in $z$ of degree at most $2d$. Its value at a yes pin is nonzero. The distinct gaps supply distinct roots. Thus $s\le 2d$.

*Construction.* Place a small tick strictly inside each changing gap. Pair the ticks in any way. Draw the line through each pair and multiply the linear equations of the lines. Each line meets the circle transversely at its two ticks and nowhere else. The product therefore switches sign at every tick, once each. Choose its overall sign at the first pin. If there are no ticks use $1$ or $-1$.

![The same answers on twelve pins. The four factors on page 3 are numbered in order. Filled pins give a positive product.](prime-cuts.svg){width=87%}

The parameter on page 2 gives rational points in every open arc. Rational ticks give rational line equations. Clear positive denominators to finish the proof. In particular, eight changes cost exactly four degrees.

<!-- page -->

## 4. What the reductions must accomplish

Fix a nonempty finite set $S$ of distinct rational pins on the unit circle and a finite nonempty set of primes at which all their coordinates admit affine reduction. Draw an edge between distinct pins if **some one prime** gives them the same pair of residues. A marking is proper when the ends of every edge have different colours.

**Proposition.** A question chosen in advance succeeds exactly when its marking is proper. If a proper marking exists, the price of the cheapest question is
$$
\frac12\min_{\text{proper markings }c} s(c).
$$

Indeed, an edge with equal answers gives two different pins and the very same letter, including its prime. Conversely, in the column named in the letter, at most one pin has the reported residues and answer. A genuine letter supplies at least one. The lemma gives the price in both directions.

This is the characteristic graph for zero-error coding with side information at the decoder. Here the side information is the tagged reduction and the message is a single bit. See [Koulgi, Tuncel, Regunathan and Rose, pp. 99–100](https://scl.ece.ucsb.edu/sites/default/files/publications/d03_3_0.pdf#page=2) for the graph formulation and its history. Our extra requirement concerns the degree needed to realize a colouring in a specified geometry. No probability distribution on pins or primes enters the price.

### Can two easy columns be incompatible?

If each column admits a bit, each reading occurs at most twice in it. The edges from one column form disjoint pairs. The union of two such lists consists of isolated pins, paths and even cycles. Indeed, a repeated edge forms a component by itself, and around any cycle the two columns have to alternate. Colour each component alternately. The lemma turns the result into one question.

Three columns can defeat us. Take just $t=0,7,18$. At 7 the first two agree, at 11 the last two agree, and at 3 the first and last agree. In each column only that pair agrees, as one can check using the inverse formula on the next page. A line separates either member of a pair from the other. No two colours suffice for the triangle.

### What is the most we can be charged?

On $2m$ pins, $m\ge1$, there are only $2m$ gaps. Whenever one question suffices at all, some question of degree at most $m$ suffices. Can the early price reach $m$ even though each late price is one?

On twelve pins we lost four changes going from number order to angular order. Can we make the two orders alternate all the way round?

**Theorem.** For every positive integer $k$ there are two odd primes and $8k$ distinct rational points of the unit circle for which $x>0$ works for the first prime and $y>0$ for the second. Each late price is one. The early price is $4k$.

We will construct the points. The primes may grow with $k$. We impose no bound on the heights of the pins.

<!-- page -->

## 5. Put a pin where it is needed

We have two quite different demands on the drawing. We want to choose who shares a reading with whom. We also want to say where every pin goes. A single rational parameter will do both jobs.

Number the pins from $0$ to $2m-1$. For $0\le j<m$ prescribe the pairs
$$
\begin{aligned}
p &: \quad (2j,\,2j+1),\\
q &: \quad (2j+1,\,(2j+2)\bmod 2m).
\end{aligned}
$$
In the last pair at $q$ the second pin is 0. Give both members of pair $j$ at $p$ parameter residue $j$ modulo $p$. Do the same independently at $q$.

Take distinct primes $p,q>m^2+1$. For $0\le j<m$, the number $1+j^2$ is a unit at each prime. Hence the formula on page 2 makes sense over both residue fields. Different parameter residues give different points, since
$$
1+x=\frac{2}{1+t^2},\qquad t=\frac{y}{1+x}.
$$
The prescribed pairs will therefore be the full lists of equal readings.

### Now choose the order

Use these open intervals for the parameter, going counterclockwise from east.

| Signs of $(x,y)$ | $++$ | $-+$ | $--$ | $+-$ |
|:---|:---:|:---:|:---:|:---:|
| Interval for $t$ | $(0,1)$ | $(1,2)$ | $(-2,-1)$ | $(-1,0)$ |

These are subarcs of the four quadrants. Within each, increasing $t$ moves counterclockwise, since the angle is $2\arctan t$ modulo $2\pi$. Give each quadrant an ordered list of pins. Subdivide its interval into as many equal open slots as there are entries, omitting the division points. Leave an empty quadrant alone.

Let $L$ be the largest number of entries in a quadrant. Set $D=1+Lpq$. For each pin, the Chinese remainder theorem gives a residue $r$ modulo $pq$ meeting its two prescriptions. The numbers
$$
t=\frac{r+hpq}{D},\qquad h\in\mathbb Z,
$$
have these same residues, since $D$ reduces to 1. Their spacing is $pq/D<1/L$. Take the first one strictly after the left end of the assigned slot. It lies strictly before the right end. Disjoint slots give distinct pins. This proves the two requirements simultaneously.

<!-- page -->

## 6. Six at a time

First reproduce the pattern of the twelve pins at any scale. Use $6k$ pins with $k\ge1$, so $m=3k$. In block $j$, give pin $6j+r$ the signs at offset $r$.

| Offset | 0 | 1 | 2 | 3 | 4 | 5 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| Signs of $(x,y)$ | $--$ | $+-$ | $++$ | $--$ | $-+$ | $++$ |

At $p$, read the pairs of offsets $(0,1),(2,3),(4,5)$. Every pair changes its first sign. At $q$, read $(1,2),(3,4)$ and then offset 5 with offset 0 of the next block, wrapping at the end. Every pair changes its second sign. Each column contains a pair, which rules out a constant.

In each quadrant put the points in increasing number order. The construction on page 6 realizes these signs and this order. For both columns together, every pin must disagree with the next in number order, including the last with the first. Thus the marking has to alternate by parity. Either choice of the first bit works.

| Quadrant | Offsets in successive blocks | Parities in angular order |
|:---:|:---:|:---|
| $++$ | $2,5$ | $k$ copies of even, odd |
| $-+$ | $4$ | $k$ evens |
| $--$ | $0,3$ | $k$ copies of even, odd |
| $+-$ | $1$ | $k$ odds |

The first and third quadrants contribute $2k-1$ changes apiece in their interiors. Of the four transitions between quadrants, the first and last change parity. The sum is $4k$. A question of degree $d$ has at most $2d$ changes. Thus the lower bound follows from
$$
\forall k,d\in\mathbb N,\quad 4k\le2d\Rightarrow 2k\le d
$$

Pairing the ticks realizes equality. The early price is exactly $2k$.

The table on page 2 realizes the same pairs and angular order for $k=2$ with different slots and smaller primes. At 7 and 11 the six prescribed residues are distinct and none has square $-1$.

The two constant stretches in the middle of this calculation suggest what to do next. Put an odd pin after every even pin in **each** quadrant.

<!-- page -->

## 7. Eight at a time

Use $8k$ pins, so $m=4k$. Give pin $8j+r$ the signs of $(x,y)$ at offset $r$.

| Offset | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Signs | $++$ | $--$ | $-+$ | $++$ | $+-$ | $-+$ | $--$ | $+-$ |

For the first prime compare the first sign at offsets 0 and 1, then 2 and 3, then 4 and 5, then 6 and 7. For the second prime compare the second sign at 1 and 2, 3 and 4, 5 and 6, and 7 and the next 0. The signs differ in every comparison. The two late questions still work and each still costs one.

Here is the entire change to the drawing. Visit the quadrants in the order shown. In each quadrant use the indicated two offsets from block zero, then those same offsets from block one, and so on. Add eight to the pin numbers for each advance of the block.

| Quadrant | $++$ | $-+$ | $--$ | $+-$ |
|:---|:---:|:---:|:---:|:---:|
| Order within each block | $0,3$ | $2,5$ | $6,1$ | $4,7$ |

![One block, drawn schematically. The first two drawings join equal readings. In the third, even pins are filled.](prime-eight.svg){width=100%}

In the southwest go to 6 **before** 1. Every quadrant now starts with even, ends with odd and alternates throughout. Page 6 supplies rational points in exactly this order. The two lists of pairs still force the marking by parity, hence all $8k$ gaps change. By the lemma the early price is $4k$. This proves the theorem.

### One more pin

Go back to the twelve actual pins. Add the point with $t=77$. Its reading at 7 is $(1,0)$, the same as the readings of pins 0 and 1. Even if I announce 7 at breakfast, there is no longer a yes-or-no question that will do.

[Draw on the circle](https://protonk.github.io/Dovetail/which-prime.html) · [Calculations, evidence and scope of the proofs](https://github.com/Protonk/Dovetail/tree/main/reports/which-prime)
