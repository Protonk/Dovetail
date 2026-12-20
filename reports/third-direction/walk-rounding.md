# What can a worse approximation remember?

Take the [three-unit step](../../teaching/forget-an-angle.md#is-it-safe-to-overwrite-the-answer) with horizontal component $x$. Our first leg east now has length $b=2^{55}$. The squared distance is

$$
D_b(x)=b^2+9+2bx.
$$

Try $x=2-2^{-52}$ and $x=2$. For each walk we owe the nearest binary64 number to the exact square. Break ties toward the even last digit.

~~~sh
python3 -B experiments/walk_rounding.py
~~~

## Which side?

Put $A=b^2=2^{110}$. With 53 significant binary digits the places starting at $A$ are spaced by $2^{110-52}=8b$. The next number is $A+8b$ and their midpoint is $M=A+4b$. Subtract first.

$$
D_b(x)-M=9+2b(x-2).
$$

The two differences are $-7$ and $9$. We owe $A$ and $A+8b$, respectively.

At 106 significant digits the spacing is 32. Both squares round to $M$. At 53 digits $M$ rounds to $A$ because $A$ has even last digit. We have lost the second answer. Try 107 digits. The second square now rounds to $M+16$.

What happens if we keep just 55 digits and [round to odd](../../teaching/rounding.md#what-should-we-write-in-quarters)? Measure from $A$ in units of the full gap $8b$. A step at 55 digits is a quarter. An exact quarter stays put. Between quarters take the one whose numerator over four is odd.

| Exact square | Nearest at 106 | Odd at 55 | Nearest at 53 after odd |
|---|---:|---:|---:|
| $M-7$ | $M$ | $M-2b$ | $A$ |
| $M$ | $M$ | $M$ | $A$ |
| $M+9$ | $M$ | $M+2b$ | $A+8b$ |

The middle row tests an exact tie. In these units a square $M+e$ has coordinate $1/2+e/2^{58}$. [`Client.RoundOdd.walk`](../../clients/Client/RoundOdd.lean) applies the same [midpoint lemma](../../Dovetail/RoundOdd.lean) used at 31.50. At **54** digits we would be writing halves. The midpoint itself has odd numerator and both inexact squares go there.

These first roundings act on the exact square. Given only the 106-digit answer $M$, we cannot manufacture the missing comparison.

## Can we answer before squaring?

Allow any **binary64** horizontal component in $[-3,3]$. Immediately below $A$ the spacing is $4b$, half the spacing above. Compare the neighbors of one in [Muller, §1](https://dci.dci-gitlab.cines.fr/webextranet/_downloads/3dcece7eb6f5e034991e8d171c994c5b/muller.ulp.pdf#page=6) [ULP@6].

The squares range from $A-6b+9$ to $A+6b+9$. Only two midpoints lie in that interval, $A-2b$ and $A+4b$. Solve for the two inputs giving those squares.

$$
-1-\frac9{2^{56}},\qquad 2-\frac9{2^{56}}.
$$

At both $-1$ and $2$ the preceding input is $16/2^{56}$ away. Both cuts therefore fall strictly between consecutive inputs. The exact tie in the table is unreachable on this input grid.

$$
\operatorname{nearest}_{53}(D_b(x))=
\begin{cases}
A-4b & x<-1,\\
A & -1\le x<2,\\
A+8b & 2\le x .
\end{cases}
$$

Admit just one extra input, $2-2^{-56}$. It is below 2 but its square is $M+8$. The shortcut fails.

## May we move the baseline?

For $x=1$ and $x=3/2$ the 55-digit odd reading is the same, $A+2b$. Move both endpoints $b-1$ units west. Their new squares are 12 and 13. The permission to round again did not include permission to move.

[Inputs](quarter-inputs.md) · [First output](walk-rounding-first.txt) · [Exact arithmetic](../../experiments/walk_rounding.py) · [Controls](../../experiments/test_quarters.py)
