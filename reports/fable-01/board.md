# Twelve integers for Adam

[Fable's visit](README.md) · [Where the integers came from](../../notes/charles.md)

Charles has handed Alice a slip saying **rank at most four**. Here is a page he kept. Can you change it so that the same sum checks pass and he would sign a different slip?

At level 5 the entries for 1 and 2 are $16,-16$. At level 25 the ten entries below come in six classes. Reflect both rows by $z_m(m-a)=z_m(a)$.

Class | Indices at 25 | Entry
---|---|---:
$u$ | 1, 6 | −10
$v$ | 2, 3 | 16
$s$ | 4, 11 | −14
$t$ | 7, 8 | 12
$p$ | 9 | −16
$q$ | 12 | 8

Here $p,q$ label entries. The prime stays 5. Bob has already supplied the sign and the central zero. The pairing in the table uses that sign. Grant the table only the following checks for now.

## Fable's six lines

1. Check the lifts of 1 and 2. They give $2u+2s+p=-64$ and $2v+2t+q=64$.
2. Set $A=2u+2t$, $B=2s+2v$, $C=2p+2q$. The five sums divided by four are $(A,A,B,C,B)/4$.
3. Expand $P(T)=(A+A(1+T)+B(1+T)^2+C(1+T)^3+B(1+T)^4)/4$. The constant vanishes because $2A+2B+C=0$.
4. The linear coefficient is $-5A/4$, zero modulo 5.
5. The quadratic and cubic coefficients modulo 5 are $(B-A)/4$ and $2(B-A)/4$.
6. The fourth coefficient is $B/4$. A nonzero residue at degree $k$ would give a rank cap of $k$ **if the data were genuine**, by [the rank inequality](../../notes/charles.md#why-a-nonzero-coefficient-caps-rank).

For the given entries $(A,B,C)=(4,4,-16)$. The sums are $1,1,1,-4,1$. The polynomial on the board matches the actual 5-adic series **modulo 5 through degree four**. The level-5 entries sum to zero and the unit root is 1 modulo 5. Four independent points force the first four coefficients of the actual series to vanish, so $A\equiv B\bmod 5$. The fourth coefficient is a unit. Now try changing the table.

<details>
<summary>Open Fable's two alterations</summary>

Changes | Five sums divided by four | What survives the limited checks?
---|---|---
$t=14,\ q=4$ | $2,2,1,-6,1$ | Both lift sums and the central zero survive. The quadratic residue becomes $-1$. The resulting cap of two contradicts four independent points.
$t=10,\ v=14,\ q=16$ | $0,0,0,0,0$ | The same checks and the four forced zeros survive. This level gives no cap.

These are invented tables. The original enclosures exclude **both**. The first shows what the four points can detect if we retain only the displayed tests. The second shows what the points cannot force. Changing only $q$ to 10 already fails the second lift sum.

</details>

## Fable's question

> Alice's points force A ≡ B through a theorem, so what would play that theorem's part for u₂?

Here $u_2=\widetilde\Lambda''(1)/4$ in the [complex file](../../notes/four.md#try-to-spend-it-again). The board tests arguments based on this limited information. A proof using other properties of the modular form need never apply to an invented table.
