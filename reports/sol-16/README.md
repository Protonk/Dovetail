# What can I do with a minimum?

19 December 2026 · [Invitations and order of the sitting](sitting.md) · [Exact checks](../../experiments/test_angle_choices.py) · [Claim ledger](../../CLAIMS.md)

A meter reads 360 watts and 25 amperes squared. I can tell you the smallest squared current you could get by connecting one of two branches. Can I tell you which branch to connect?

[Current](exchange/current.md) brought this question back from [Diagonals' walk](answers/diagonals.md). Keep the two possible loads in [Whose zero is it?](../../teaching/phase.md#a-report-that-actually-loses-an-angle). In the voltage frame take $V=120$, RMS currents into the loads, positive time exponent and $S=V\overline I=P+jQ$. Offer the choice of adding $4j$ or $-4j$ amperes. Here are the two possible readings of the **squared magnitude after connection**.

| First current | Add $4j$ | Add $-4j$ | Minimum | Mean |
|---|---:|---:|---:|---:|
| $3-4j$ | 9 | 73 | 9 | 41 |
| $3+4j$ | 73 | 9 | 9 | 41 |

The meter settles the minimum. Each fixed command can cost 73. Give me the sign of $Q$ as well and I can choose. In these two cases $Q=\pm480$ var and the current to add is $jQ/120$.

**Why is 41 back?** In the chapter we got it by adding numbers from different clocks. Here, in one clock,

$$
\frac{|I+4j|^2+|I-4j|^2}{2}=|I|^2+16=41.
$$

The mean proves that some branch costs at most 41. Neither branch costs 41. We counted each allowed command once. Nobody needs to draw a sign.

## What must the operator see?

Take all the states $s$ with the same reading $r(s)=u$. Let $G(s)$ be the set of commands that would succeed from $s$. We have three different jobs.

* **Give the value.** The number requested must agree on these states. This is [`AfterReading.Enough`](../../Dovetail/AfterReading.lean). To compute it we still owe a rule, for instance a way of obtaining one representative and evaluating the number there.
* **Issue one successful command without further observations.** A command works from this record exactly when it belongs to $\bigcap_{s\,:\,r(s)=u}G(s)$. A procedure needs to find such a command for every reachable record. Having one available at each state separately can leave the intersection empty.
* **Judge any proposed command from the record.** For each command, membership in $G(s)$ must agree on the states. Equivalently the sets $G(s)$ must be identical. Any command in their difference would get two verdicts.

Try the last two jobs on the same table. Allow a third command that leaves both optional branches disconnected. Require a cost at most 25. I can always issue that third command. If a colleague asks whether **their** choice of $4j$ succeeds, I still cannot tell.

## Must I know the angle if the answer forgets it?

[Walk](answers/walk.md) put a pointer at a bearing $\theta$, measured counterclockwise from east. Give one signed rotation, with no feedback, that leaves it pointing north. The command must be $90^\circ-\theta$ modulo a turn. Starting at $30^\circ$ and $120^\circ$ calls for $60^\circ$ and $-30^\circ$. Even the **entire final orientation** is the same. Retain the command too and the starting bearing is recoverable. A mechanism that accepts “point north” and steers with a sensor has another source of information.

For a numerical answer alone, any two angles giving the same answer can in principle share a record for that question. The answer itself is one such record. That observation supplies no method of obtaining it cheaply. [Current](answers/current.md) found the smaller input explicitly. Hold one lab current fixed at five while varying the voltage angle $\alpha$. The second current is $4j$ in the voltage frame. This changes the experiment from the chapter's fixed impedances.

$$
|5+4j e^{j\alpha}|^2=41-40\sin\alpha.
$$

The sine suffices and can be recovered from the answer. At $30^\circ$ and $150^\circ$ the answer is 21 and the actual totals are $3\pm2\sqrt3 j$. [Walk tried continuing](exchange/walk.md). Adding one in the lab frame gives 28 either way. Adding $j$ gives $22\pm4\sqrt3$. Which operation is still to come?

## Where the readers hesitated

* [Walk](first/walk.md) wondered whether a conditional instruction counted as walking east. Take the two endpoints $(11/2,\pm3\sqrt3/2)$, both at squared distance 37. One step east gives 49 from either. Now take one step east if the distance to the line $y=1$ is less than two, and two east otherwise. We get 49 and 63. Test before each step and stop when the condition holds, and we get zero steps or a walk that never stops, since east preserves $y$. The [horizontal calculation](../../teaching/forget-an-angle.md) fixes a displacement. A rule can consult the missing ordinate to **select** that displacement. [Diagonals revised the scope](exchange/diagonals.md) after seeing this example. If stopping matters, the answer must distinguish divergence. Here the invariant proves it.
* [Current](first/current.md) initially assumed a common zero and obtained 41. The question “Did the colleague record their zero?” separates a division or rotation we can still do from a loss we cannot repair. The same reader expected complex power to place the waveform on the lab clock until checking the $VI$ term. A common quarter turn leaves $V\overline I$ fixed and reverses $VI$.
* [Diagonals](first/diagonals.md) had to redraw the two edges in the four-point comparison. The slanted example settled why equal vertical lengths leave the angle open. The reader could explain why comparing $n^2$ pairs controls a particular pair only with an additional comparison to that pair. In the matched example $1/32$ is the inner product of unit vectors, hence the cosine. The reader then asked what information would actually be available to choose the cheaper child.

## Can we finish the comparison without choosing?

Yes, for the [finite calculation](../../teaching/rectangles.md#what-about-one-cheaper-branch) suggested by [OAIRANK@217]. Let $C(h)$ be the cost at a history $h$. Suppose that at **every** prefix of length less than $a$,

$$
C(h,+)+C(h,-)\le 2(C(h)+d),
$$

and every word of length $a$ costs at least $L$. We want $L\le C(\varnothing)+ad$.

Start at the leaves. If both children cost at least $k$, then $2k\le 2(C(h)+d)$. Write $k-d$ at their parent. After one level every parent has the common lower bound $L-d$. Repeating gives $L-ad$ at the root. There was no need to determine which child cost less.

In fact we used only the implication

$$
k\le C(h,+),\quad k\le C(h,-)\quad\Longrightarrow\quad k-d\le C(h)
$$

for every $k$. Keep the parent cost 25 and $d=16$. Change the children to 9 and 74 in an abstract tree. The implication still holds, while the sum 83 exceeds 82. These new costs are a test of the hypothesis, outside the circuit example.

How much did we really save? Take $k$ equal to the smaller cost. The implication says exactly that the smaller cost is at most $C(h)+d$, since every other common lower bound is at most that minimum. We still owe the existence of an affordable child at each prefix. We can forget **which** child it is.

[`Diagonals.backwards`](../../Dovetail/Diagonals.lean) proves the implication suffices for finite depth and integer costs. [`Client.Diagonals.fromLeaves`](../../clients/Client/Diagonals.lean) uses the sum bound to recover the conclusion of `terminal`. The [old calculation](../../Dovetail/Diagonals.lean) still earns its place when we want an actual word. It inspects the individual costs on the chosen path. The backward proof needs the rule at every relevant prefix. A saving in comparisons does not imply a saving in the lifts required to establish the hypotheses. The manuscript's simultaneous construction and use of nonstandard length remain external.

**What would let us prove the implication at a prefix from the part of the construction already common to its two extensions?**

~~~sh
python3 -B -m unittest discover -s experiments -p test_angle_choices.py
lake build Client.Diagonals
./scripts/read OAIRANK 217
~~~

## The nine accounts

We kept the students separate through the common question. The last column comes after reading one another's work. This was one sitting with three different starting assignments. The students read the companion, with the manuscript comparison supplied in the Diagonals packet. They did no independent audit of the manuscript.

| Student | First account | Common question | Exchange |
|---|---|---|---|
| Walk | [Conditional east](first/walk.md) | [Turn north](answers/walk.md) | [One more ampere](exchange/walk.md) |
| Current | [Which zero?](first/current.md) | [How much of the angle?](answers/current.md) | [Choose the branch](exchange/current.md) |
| Diagonals | [Which two edges?](first/diagonals.md) | [Step inward](answers/diagonals.md) | [What can the chooser read?](exchange/diagonals.md) |
