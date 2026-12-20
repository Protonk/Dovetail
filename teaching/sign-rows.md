# Can we keep just four rows?

Cover the last column.

| First | Second | Third | Fourth |
|:---:|:---:|:---:|:---:|
| $+$ | $+$ | $+$ | $+$ |
| $+$ | $+$ | $-$ | $-$ |
| $+$ | $-$ | $+$ | $-$ |
| $+$ | $-$ | $-$ | $+$ |

There are the [four instructions on Stein's curve](orthogonality.md#give-the-instruction-first). Now take a fourth point and uncover the column. After fixing the first sign we could have written eight rows. Will these four still include a signed sum whose height is at most the sum of the four heights?

Pick any two columns. They agree twice and disagree twice. Add the four heights. Each mixed term cancels and each individual height occurs four times. **Yes.**

## How much of that calculation needs the height?

Try two groups of instructions, $u$ on some slots and $v$ on other slots. Write $u+v$ for doing both and $u-v$ for reversing the signs in the second group. Call the cost $C$. Suppose we have only

$$
C(u+v)+C(u-v)\le 2C(u)+2C(v). \tag{1}
$$

Here is how a distance can supply (1). Make a quadrilateral with corners labelled $0,u,u+v,v$ in that order. Suppose the squared lengths of the sides are $C(u),C(v),C(u),C(v)$ and the squared lengths of the diagonals are $C(u+v),C(u-v)$. Then (1) is the quadrilateral inequality used on [page 217](reading.md) [OAIRANK@217].

The labels add. What do we need of the points? Measure distances along the edges of a four-cycle with unit sides. The two diagonals each cost $2^2$. Their total is eight and the four sides cost only four.

The manuscript has the CAT(0) midpoint inequality [OAIRANK@211]. Take the midpoint $M$ of the diagonal $XZ$. For each of the other two corners $Y,W$ we have

$$
2d(Y,M)^2\le d(Y,X)^2+d(Y,Z)^2-\tfrac12 d(X,Z)^2
$$

and the same with $W$ in place of $Y$. Add them and use $d(Y,W)^2\le 2d(Y,M)^2+2d(W,M)^2$. That pays for both diagonals.

Write a dot for an unused slot. Compare the first two rows of our table, then the last two.

$$
\begin{aligned}
C(++++)+C(++--)&\le 2C(++\cdot\cdot)+2C(\cdot\cdot++),\\
C(+-+-)+C(+--+)&\le 2C(+-\cdot\cdot)+2C(\cdot\cdot+-).
\end{aligned}
$$

Add. On the right, pair the two costs from the left half and pair the two from the right half. Apply (1) to each pair. We get at most four times the sum of the four individual costs. At least one row is affordable. We never decided which diagonal was shorter.

## Double the block

Start with the single row $+$. For each row $w$ write two rows, $(w,w)$ and $(w,-w)$. The [Sylvester construction](https://riccota2023.math.uniri.hr/wp-content/uploads/2023/07/Sole.pdf#page=11) [HADAMARD@11] gives these Hadamard matrices up to row order.

Take $a=2^k$ slots. Let $S$ be the sum of the costs of the $a$ rows and $B$ the sum of the costs of the $a$ individual slots. We claim

$$
S\le a B .
$$

For one slot the two costs agree. For $a=2m$, put each row of length $m$ on the left half and a copy on the right. Apply (1) once to that pair. Summing gives

$$
S\le 2(S_{\rm left}+S_{\rm right})
  \le 2m(B_{\rm left}+B_{\rm right})=a B.
$$

The two halves can have different costs. The row used as a diagonal in one comparison must carry the same cost when used as a side in the next.

If someone proves a lower bound $L$ for **each of these rows**, then $aL\le S\le aB$. We can give them $L\le B$ without giving them a word. If they want a word and have exact costs, they can search this list.

### What if the readings change between comparisons?

Give each of four slots cost one. Charge two for each row of length two. On joining the halves, read those same costs as three. Now we can charge six for every final row. Each comparison passes in isolation. Every final cost exceeds the budget of four.

Suppose instead that we keep one reading per shift and allow an extra $e\ge0$ on the right of each (1). If $E_m$ bounds the excess of a sum of $m$ rows over $mB$ on its block, take

$$
E_1=0,\qquad E_{2m}=4E_m+me,\qquad E_a=\frac{a(a-1)}{2}e.
$$

There are $m$ new comparisons. Each half already owes at most $E_m$ and its total enters with coefficient two. Thus

$$
L\le B+\frac{a-1}{2}e .
$$

[`SignRows.total`, `terminal` and `affordable`](../Dovetail/SignRows.lean) prove the estimates and existence for integer costs after clearing denominators. [`Checks`](../Dovetail/SignRows.lean) asks only for the comparisons used above.

## Can we drop a row?

Cross out any row $h$ of the four. Price a vector of instructions by

$$
C_h(x)=5\sum_i x_i^2-(h\cdot x)^2 .
$$

By Cauchy–Schwarz this is at least $\sum x_i^2$. It is a squared length, and (1) holds with equality. Each axis costs four. The bill for $h$ is $20-16=4$. Every remaining row is perpendicular to $h$ and costs **20**. We removed the only row in our table that met the budget of 16.

Could a cleverer list of three have worked? In $a$ slots, give me any fixed list of fewer than $a$ sign rows. Take a unit vector $z$ perpendicular to them all. Use

$$
C(x)=2\sum_i x_i^2+\sum_i z_i^2 x_i^2-(z\cdot x)^2 .
$$

Again $C(x)\ge\sum_i x_i^2$. Each axis costs two. Every listed row costs $2a+1$. Thus for powers of two we have the shortest **fixed** list that works for every positive definite quadratic form, even with equal axis costs. The [cheaper-child procedure](rectangles.md#what-about-one-cheaper-branch) can inspect costs as it goes. It has a different task.

## What if the copies are interchangeable?

After the first row, every row has equally many pluses and minuses. To see this, doubling with a reversal always balances a row. Doubling without reversal preserves a balance already present.

Suppose permuting whole slots preserves the cost. For $m$ copies call the all-plus price $P_m$ and the price of a balanced row $Q_m$ for even $m$. There are only **two** terminal prices to check. In fact only two comparisons are needed at each doubling after the first.

$$
P_{2m}+Q_{2m}\le4P_m,\qquad
2Q_{2m}\le4Q_m \quad(m\ge2\text{ for the second}).
$$

Double the all-plus row to get the first comparison. Double any balanced row to get the second. Add $m-1$ copies of the second to the first. This yields

$$
P_{2m}+(2m-1)Q_{2m}\le4\big(P_m+(m-1)Q_m\big).
$$

Start with $P_2+Q_2\le4P_1$. Then $P_a+(a-1)Q_a\le a^2 P_1$ for $a\ge2$. If both prices are at least $L$, this gives $aL\le a^2 P_1$. [`Client.SignRows.repeated`](../clients/Client/SignRows.lean) also allows a common error in the two comparisons.

Try to use just $++++$ and $++--$ in the example with $h={+}{-}{+}{-}$. Both cost 20. The two balanced rows $++--$ and $+-+-$ have prices 20 and 4. Equality of the four axis costs gave us no right to exchange the slots.

[Which of these comparisons can we make on page 217?](../reports/third-direction/shift-lifts.md)

~~~sh
python3 -B experiments/sign_rows.py --copies
python3 -B -m unittest discover -s experiments -p test_sign_rows.py
lake build Client.SignRows
~~~

[Inputs](../reports/third-direction/sign-inputs.md) · [Counts and omissions](../reports/third-direction/sign-first.txt) · [List of comparisons](../experiments/sign_rows.py)
