# Could a smaller interval ever settle this?

22 December 2026 · [Prediction after seeing the first survivors](scale-before.md) · [First run of the second pass](scale-first.txt) · [Arithmetic](arithmetic.md) · [Ledger](../../CLAIMS.md)

Take the nonzero branch. Let $m>0$ measure magnitude and $h$ be the scale so that $m/h$ represents the absolute reading when $h>0$. Freeze all the rows $M$ that have already been justified. The only new evidence we are allowed is a bound
$$
 d m\le h
$$
for a positive integer $d$. Whether the arithmetic will ever supply a particular $d$ is a separate question.

~~~sh
./scripts/certify demo --scale
./scripts/certify search @389-gap --scale | ./scripts/certify check @389-gap - --scale
./scripts/certify search @stein --scale | ./scripts/certify proof @stein - --scale
~~~

The first two columns must be `magnitude` and `scale`. The third command prints a Rocq proof. Replace `proof` by `check` and add `--rocq` for independent kernel replay. A search with `--budget` gives each pass that many pairings. An unfinished pass leaves the question open.

## One more visit to the same checker

First try the table itself. If it already excludes, stop with that proof. Otherwise keep its witness $v$. **Erase the first column** and ask the checker again. This amounts to asking whether a change with zero magnitude and positive scale can satisfy the rows. Keep the remaining columns in their original order.

* **Unbounded.** A second survivor $y$ has positive first entry. Put a zero back at the front to get $r=(0,y)$. Then $M r\le0$. For any $d$ add $k=\max(0,d v_0-v_1)$ copies of $r$ to $v$. The resulting integer vector has the same positive magnitude and enough scale because $r_1\ge1$. This one pair of finite witnesses covers **every** proposed precision. [Rocq construction](../../Dovetail/Scale.v#L15)
* **Bounded.** Apply the second pass's exclusion weights to the original rows. The sum has the form $a m+b h\le0$ with $b>0$. Thus $h/m\le-a/b$. Adding $b$ copies of a new row at $d=\max(1,\lfloor-a/b\rfloor+1)$ leaves $(a+bd)m\le0$ with $a+bd>0$. This $d$ suffices for those weights. Another combination might do better. [Rocq existence proof](../../Dovetail/Scale.v#L52)

The [criterion](../../Dovetail/Scale.v#L98) is exact. Write $C(M)$ for existence of an exclusion and $T(M)$ for the table after erasing the first column. Then
$$
 \exists d\ge1\ C(M\cup\{d m\le h\})\iff C(M)\lor C(T(M)).
$$
All three proofs use only integer arithmetic and finite lists. In `--scale` mode the proposal contains the `base` certificate and, when needed, the `direction` certificate for $T(M)$. The latter omits the initial zero. On replay, `unbounded` displays the full direction. For `bounded` the checker returns the coefficients $[a,b]$ and **conditional** weights for the proposed row placed first. It checks both that the current table has a survivor and that adding the new row would exclude. It never inserts the proposed row into the input.

## What changed on the four equations?

| Frozen information | Second pass | What a new measurement would have to do |
|---|---|---|
| `@389-early`, enclosure only | Unbounded | $[0,1]$ works forever. |
| `@389-gap`, period and denominator only | Bounded | Prove $145m\le h$. At 144 the vector $[1,144]$ survives. |
| `@389-period`, both | Excluded | The actual enclosure gives $100000m\le h$, already sufficient. |
| `@stein`, strip and fourth moment | Unbounded | $[0,1,0]$ works forever with the joined reading unchanged. |
| `@997`, same kind of rows | Bounded | $2m\le h$ would suffice. The known lower bound is above $0.87$, so the proposed $\lvert x\rvert\le1/2$ is false. |
| `@53771`, same kind of rows | Bounded | $m\le h$ would suffice. The known lower bound is above $2.99$, so the proposed $\lvert x\rvert\le1$ is false. |

For Stein, start for instance at $(m,h,j)=(1,10^{280},1)$. The full recorded inequalities hold. Replacing $h$ by any larger integer also works. The actual reading has one value. The compatible values used to answer successive requests for precision can change. This is why a single proof covering every precision is useful even though no fixed nonzero reading could be inside every shrinking interval.

The calculation points to a question about **new comparisons** on Stein. Which measurement could prevent adding $[0,1,0]$ or a replacement direction through new auxiliary columns? An identity that merely adds a copy of the magnitude leaves the scale untouched. Introduce a candidate comparison on the same equation, justify it on both signs, and run the two passes again.

[Three Sol investigators tried it.](../scale/README.md) One new measurement revealed a missing third in the point lattice. Another bought five more empty annuli. The [joint test](../scale/README.md#put-everything-on-the-same-table) asks what survives when both come back to the table.

## A precise place to put a conjecture

For each input $i$, let $M_{i,t}$ retain the non-precision rows released through time $t$, and let $d_{i,t}$ be the current measured precision. Let $G_i$ be the intended goal. Assume that a successful check on the combined table implies $G_i$, and that on every true input the measurements reach arbitrarily large $d$ after any finite time. Precision need never improve on a false input.

[The coverage theorem in Rocq](../../Dovetail/Scale.v#L128) proves the equivalence
$$
\begin{aligned}
&\forall i\ \exists t\ C(M_{i,t}\cup\{d_{i,t}m\le h\})\\
&\quad\iff (\forall i\ G_i)\ \land\
  (\forall i\ \exists t\ [C(M_{i,t})\lor C(T(M_{i,t}))]).
\end{aligned}
$$
For the reverse implication, obtain the finite comparison and its required precision first. Then wait for a measurement that pays for it. The old rows are still available. For the forward implication, the successful release itself witnesses the right-hand condition by the criterion. There is no common deadline.

This identifies a possible extra premise even while **granting all the goals**. Eventually, on each input, the other comparisons must either close outright or bound the scale. The new premise mentions neither precision nor a successful combined run. [What can be decided about such a premise?](universal.md)
