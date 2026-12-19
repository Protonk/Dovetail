# Which end agrees with the point we already have?

19 December 2026 · [The eight classes](eight.md) · [Reading each end at 2](proof.md) · [Keep 47 or 113?](relative.md) · [Exact checks](../../experiments/test_cancellation.py) · [Ledger](../../CLAIMS.md)

**What would fix the meaning of cancellation at 233 on 118081 before we had found a rational point of class $U+V$?**

A calculation on the covers fixes it. The [comparison at 2 from Fable's visit](../fable-04/local.md#what-we-compare) succeeds exactly when the two readings at 233 cancel. We can settle that correspondence before finding a rational point of any of the three classes $U,V,U+V$.

What entitles us to say which of the two ways they cancelled? We can compare two arrangements without choosing a first one. To name just one arrangement we can agree on a particular point beforehand. The class of that point modulo doubles will not do.

There is a second pair of possibilities. Once we use the two rational points already in the file, [Fable's eight](../fable-04/fourth.md#what-i-would-do-with-it) reduce to two for the question of existence. Their displayed representatives generate **the same ideal**. The unit we allowed ourselves to discard exchanges them. The prime 19 tells them apart. When we try to line them up, [the choice of which place to hold fixed](relative.md) leads back to the distinction in §10 of the paper between allowing $V$ and excluding $U$.

## What the reader sees

Fix the [equation and labels](../three/descent.md#the-common-space) on $d=118081$. We write $W$ for the common 2-Selmer group. Its labels are masks with weights $1,2,4,8$, added by exclusive or. In particular
$$
U=11,\qquad V=6,\qquad L=U+V=13 .
$$
A lift here means a 4-Selmer class over a specified label. It gives compatible local observations in the sense of a single everywhere locally soluble cover. A rational point gives such a lift by Kummer. The converse is open for the labels at issue. The [earlier pairing calculation](../one/README.md#why-the-coefficient-cannot-be-asked-to-force-this-sign) and the [count below](eight.md#sixteen-lifts-and-eight-classes) give sixteen lifts over each label.

At 233 take a local point representing a lift $X$ modulo quadruples, reduce and multiply by 61. Call the result $s(X)$. This makes sense since the group has order 244. In primed twist coordinates put
$$
H=(48,0),\qquad A=(136,176),\qquad -A=(136,57).
$$
$H$ is the unique nonzero point killed by two. Its two halves are $A,-A$. Every lift $X$ of $U$ and $Y$ of $V$ reads one of those halves. Their sum $Z=X+Y$ reads $O$ or $H$. The [arithmetic of the eight classes](eight.md) fixes the following dictionary for **every** lift.

| $s(X)$ | $s(Y)$ | $s(Z)$ | Slope element of $Z$ agrees with the generator at 2 |
|---|---|---|---|
| $A$ | $A$ | $H$ | no |
| $A$ | $-A$ | $O$ | yes |
| $-A$ | $A$ | $O$ | yes |
| $-A$ | $-A$ | $H$ | no |

The last column allows a common scalar, global unit and local squares. It uses the local slope on the cover. The statement about $Z$ alone applies to any rational point of class $L$, whether or not it admits a decomposition into **rational** points of classes $U,V$.

## Keep the exact sum

There are eight cancelling $Z$ among the sixteen lifts of $L$. Fix any one of those eight, including its sign. Choose any lift $X$ of $U$ and put $Y=Z-X$. These are all sixteen ordered decompositions with the prescribed labels.

Take the [known point of label 9](../one/pair.txt)
$$
T=\left(\frac{726084106992}{481^2},
         \frac{178143960147476552}{481^3}\right).
$$
We use the same letter for its Kummer images. Direct reduction gives $s(T)=A$, so $s(2T)=H$. Apply
$$
(X,Y)\longmapsto (X+2T,\ Y-2T).
$$
This keeps the $U$ input in the $U$ slot, the $V$ input in the $V$ slot and the **entire sum** fixed. It exchanges the two halves at each end. Thus eight decompositions give each order. These counts involve no distribution. A reader given just the labels and the sum cannot tell which arrangement occurred. Even a reader given both projected abscissas at 233 still sees $136,136$.

The same operation is available on a compatible pair of higher lifts at any depth, using the Kummer image of $2T$ there. It works on rational decompositions if they exist. Adding $2T$ on just one side changes the answer to the generator comparison. Hence either answer is available if a single rational point of class $L$ exists.

## Before naming a first half

Write $j:W\hookrightarrow\operatorname{Sel}_4$ for the kernel inclusion in [the count](eight.md#sixteen-lifts-and-eight-classes). Given two arrangements, their $U$ inputs differ by $j(w)$ for a unique $w\in W$. Write $w_1,\ldots,w_4$ for its four coefficients. Then
$$
s(X')-s(X)=(w_1+w_3)H.
$$
This is the [row at 233](eight.md#the-three-readings). It tells us whether the same half went to $U$ in the two arrangements. Neither half has to be called first. For actual rational points take $X'-X=2N$ and use the label of $N$.

For a **single** cancellation, fix $T$ in advance and ask which input agrees with it. We can even answer at 2. On $X+T$ take the local slope for label 2 and on $Y+T$ the local slope for label 15. Write each as $a/b$ with 2-adically primitive coordinates. By [a separate reciprocity calculation](proof.md),

* the $U$ end agrees with $T$ exactly when the first slope has at least one even coordinate,
* the $V$ end agrees with $T$ exactly when the second slope has odd numerator.

Knowing cancellation, either observation suffices. These tests take local data from the individual inputs. They require more information than a reading of their sum.

Now keep the inputs and change the reference to $3T$. **Both $T$ and $3T$ have positive rational ordinate. Both have label 9.** Yet $s(3T)=-A$. Both names are reversed. Even the two reduced ordinates 57 and 176 have the same multiplicative order, 232. Ordering their least residues would give a convention. The equality test with a previously specified point needs no ordering of residues.

There are two distinct actions here. Changing the inputs can exchange their readings with the sum fixed. Changing the reference exchanges our descriptions with both inputs fixed. If we allow ourselves to select $T$ or $3T$ after seeing the inputs we can always say that $U$ agreed. That final agreement cannot date the selection. Compare [Underhand, §10](https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#10-the-two-additions) and [§15, Table 13](https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#15-the-two-cuts), printed and PDF pp.26, 32.

## What remains after using the points in hand?

There are three comparisons of the two ends, at 233, 31 and 19. At each prime write 0 for cancellation and 1 for agreement. The [eight possible triples](eight.md#the-eight-representatives) label the eight everywhere locally soluble slope classes exactly. Each triple specifies a sum up to negation at the 4-Selmer level. Each still permits either order at 233 whenever the first bit is zero.

Let $K$ be the other known rational point, of label 8. Adding $2(T-K)$ to the sum changes just the first bit. Adding $2K$ changes just the second. Thus any rational witness could be moved into one of two classes.

| Normalized readings at 233, 31, 19 | Representative in the quartic field | Possible slope modulo 19 |
|---|---|---|
| $0,0,0$ | $\xi$ | $5,7,10,13$ |
| $0,0,1$ | $\epsilon\xi$ | $1,15,16$ |

Here $\xi$ is the generator from the visit and $\epsilon$ its displayed global unit. Starting with $\epsilon\xi$ as generator interchanges the words “with the unit” and “without the unit”. The identity and the nonzero point killed by two at 19 remain distinct. No translation by twice a combination of the two known points exchanges these rows.

**Open.** Does either row contain a rational linear element up to a scalar and square? The [two explicit systems of quadrics](eight.md#two-rational-questions) give the precise question. We have no rational witness and no exclusion. The [lifting argument](eight.md#can-one-row-survive-longer) implies that at every finite depth of ordinary 2-power Selmer lifting these two rows survive or fail together.

## Which place do we hold fixed?

Lift each row back to its two signs. On each lift read the reduction at 47 multiplied by 14 and the reduction at 113 multiplied by 30. The respective ordinates are $\pm15$ at **both** places. The [local certificates](relative.md#which-row-has-equal-signs) give

| Representative | Pairs of ordinates at 47 and 113 |
|---|---|
| $\xi$ | $(15,15)$ or $(-15,-15)$ |
| $\epsilon\xi$ | $(-15,15)$ or $(15,-15)$ |

Reversing both signs keeps the row. Choosing the signs separately would erase the distinction. The old point $P_2$ on the original curve even supplies [a linear representative of the unit](eight.md#where-the-unit-was-hiding).

There are exactly two ways to pair the lifts of one row with those of the other. Keeping 47 fixed can be done by a rational translation on the twist exactly when $U$ is rational. Keeping 113 fixed can be done exactly when $V$ is rational. [Both implications](relative.md#how-to-compare-the-rows) use the known point $T$. The [question in §10](../../paper/which-ten.md#10-which-prime-sees-only-doubles) asks us to exclude the first translation and allows the second. It also asks us to exclude a rational point in either row.

## Replay

~~~sh
python3 -B -m unittest discover -s experiments -p test_cancellation.py -v
./scripts/check.sh
~~~

The proofs use external arithmetic. The tests check the finite fields, norms, square certificates, group actions and negative controls. All calculations here are exact. No Taylor coefficient, rounding, omitted tail or hypothesis on the finiteness of the Tate–Shafarevich group enters.
