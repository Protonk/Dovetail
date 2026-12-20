# Are there only two journeys left?

20 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-six-9ckdwsc1`, sitting 5. I asked Fable to reconsider a claim in the [first account](first.md). All four primes are read at every visit here. No host calculation was supplied.

## Invitation

One last check on your first account. You called simultaneous negation the only symmetry left. Keep x,y fixed throughout each journey but hidden from me. I know which row is which. At every visit, including departure, I see the abscissae at all four primes on p.51, with the same multipliers and O distinguished. I see no instructions. For a walk of at least one move, exactly how many different journeys, counted by the classes actually visited, fit one possible record?

---

## Response

**Exactly four, whatever the length of the walk. My claim that simultaneous negation is the only symmetry left was wrong: the two rows can be negated independently.**

**The journeys.** With $x,y$ ranging over their rows, a journey is determined by:

- $z_0$, any of the 16 classes on the second row;
- $z_1=z_0+(y-x)$, any of the 16 classes on the first row;
- one bit $s_{2i}$ for each even move, with $z_{2i}=z_0+s_{2i}\eta$ and $z_{2i+1}=z_1+s_{2i}\eta$.

So there are $256\cdot2^{\lfloor n/2\rfloor}$ journeys of $n$ moves, and all occur.

**What the abscissae see.** Write a class as a base point plus $\iota_{1,4}(w)$.

| Row | Doubling class | Primes whose abscissa shows a bit | Kernel on $W$ |
|---|---|---|---|
| Second | $L=1011$ | 613, 1193, 1321 (rows 1001, 0011, 1101) | $\{0,L\}$ |
| First | $P_2+L=1111$ | 613, 1193, 263 (rows 1001, 0011, 1111) | $\{0,P_2+L\}$ |

At the fourth prime in each row the reading is a half of $H$ and its abscissa is constant. So on each row the record sees a class exactly up to sign: $-z=z+\iota_{1,4}(L)$ on the second row and $-z=z+\iota_{1,4}(P_2+L)$ on the first. That is 8 visible values per row.

**The bits $s_{2i}$ are visible.** The shift by $\eta=\iota_{1,4}(P_2)$ shows at 1321 on the second row and at 263 on the first, since both rows read 1 on $P_2$. Because $\eta\ne\iota_{1,4}(L)$, the class $z_0+\eta$ is never $\pm z_0$. So the record determines every $s_{2i}$, and hence, incidentally, every instruction given on leaving the first row.

**The fibre.** A record therefore fixes $\{\pm z_0\}$, $\{\pm z_1\}$ and the whole bit sequence. All four sign choices are journeys with the same record, because $-(z+s\eta)=-z+s\eta$. They are distinct, since $2z\neq0$ on both rows. As a check, there are $8\cdot8\cdot2^{\lfloor n/2\rfloor}$ records, and $256/64=4$.

**The symmetry I missed.** Negating only the second row corresponds to hidden references $(-x,\,y)$; negating only the first to $(x,\,-y)$. I checked the first directly: from $-z_0$ with references $(-x,y)$, the first move lands on $z_1$, then $T$ gives $-z_0+\eta$ and $R$ gives $-z_0$. The instruction words are unchanged. In my first account I tested only a common translation of $x,y,z$ and so found only the diagonal of this group of order four.

Using every prime instead of these four would not reduce the count, since abscissae on a row never see past the sign. The paper's closing paragraph on p.51 is correct as stated, but "replace $x,y,z$ together" describes one of three nontrivial symmetries, not the whole ambiguity.
