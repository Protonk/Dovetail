# When can I forget an angle?

## A turn you never need to learn

Make a parallelogram with sides 4 and 3. Draw a square on each diagonal. What is the **total** area of the two squares?

Try it with a rectangle. Then push the top sideways, keeping the four side lengths. One square grows. Does the other lose exactly what the first gained?

Put the side of length four along the floor. Write $(x,y)$ for the other side, so $x^2+y^2=9$. The two areas are

$$
(4+x)^2+y^2=25+8x,\qquad
(4-x)^2+y^2=25-8x.
$$

The answer is 50. We could have stopped before measuring $x$. Draw the perpendicular from the tip of the short side to the floor. The two rectangles of area $4|x|$ that one diagonal gains are precisely the two the other loses. Compare Euclid's [obtuse](https://mathcs.clarku.edu/~djoyce/java/elements/bookII/propII12.html) and [acute](https://mathcs.clarku.edu/~djoyce/java/elements/bookII/propII13.html) constructions [EUCLID12] [EUCLID13].

## A turn you use once

Walk four units east. Turn 60 degrees either way and walk three. Tell a friend only the squared distance $D$ from the start. Your friend knows the lengths and that the first step was east. You can now go home.

A unit equilateral triangle has half a unit of horizontal run along either sloping side. So $x=3/2$, and the two squared diagonals in the picture are 37 and 13. You send **37**.

Your friend will extend the walk by one unit. Can they find the new distance from the start?

![Both diagonals in a parallelogram, followed by two reflected walks extended east and the same walks extended north.](turns.svg)

* **East.** The new square is $5^2+3^2+2\cdot5\cdot(3/2)=49$. Your friend can report seven.
* **North.** The tip was at $(11/2,\pm3\sqrt3/2)$. The new square is $38\pm3\sqrt3$. Your friend would have to call you back.

Exactly what did we forget? Even if we had never told our friend 60 degrees, they could recover the unsigned angle from $D$. Its cosine is $(D-25)/24$. The **sense of the turn** really did disappear.

Here is the whole permission, including moves we did not anticipate. The endpoint $(X,Y)$ satisfies

$$
X^2+Y^2=D,\qquad (X-4)^2+Y^2=9.
$$

Subtract. We have $8X=D+7$. For any further displacement $(a,b)$ the new squared distance is

$$
D+a^2+b^2+a(D+7)/4+2bY.
$$

The two possible answers differ by $4bY$. **For a particular record**, we may forget the sense of the turn exactly when $bY=0$. If the record is to work for **every** turn, we need $b=0$. If the only question is where the walk finishes, a trip north and back south is allowed. Reporting the distance after every step is a different job.

~~~sh
python3 -B experiments/angle.py --step 1 0
python3 -B experiments/angle.py --step 0 1
~~~

The program retains both paths. It compares distances at each pair of visits, then asks the same extra question of both witnesses using [`after`](../experiments/crossings). The second run loses exactly the crossing at $(2,2)$.

## Use the angle, then lose it

This time you are standing at the tip of the walk. You must take one more unit step, either north or south, ending as close as possible to the origin. Then your friend will draw a circle centered at the origin through your final position.

Now the sense of the turn matters **during** the work. After a positive turn take the south step. After a negative turn take the north step. In either case send the squared radius $38-3\sqrt3$. Your friend can finish the circle. Even knowing the original lengths, the rule and that you followed it, they cannot recover your choice from that number.

Throw away the sign before taking the step and you can still quote the minimum. You might be standing at the wrong point. Throw it away after the step and you can no longer tell your friend where to put a mark on the circle to show where you stood.

## Is it safe to overwrite the answer?

Keep every step after the turn on the east–west line. Compare turns of **60 and 120 degrees**, both towards the north. Take four steps west, write the new squared distance over the old one, then take one step east.

| Turn | Before | Four west | One east |
|---:|---:|---:|---:|
| 60° | 37 | 9 | 13 |
| 120° | 13 | 9 | 7 |

We just proved that the first number on each line suffices for any horizontal extension. How can the last column be a surprise?

After four west the point is $(x,y)$ itself. Its squared length is nine **for every turn**. The subtraction that recovered the horizontal component has lost its baseline. If we keep $x$ instead, then with current baseline $u$ the answer is always $u^2+9+2ux$. Update $u$ with each move. This works through zero and out the other side.

~~~sh
python3 -B experiments/angle.py --overwrite
~~~

The [Lean example](../clients/Client/AfterReading.lean) proves the horizontal claim on integer coordinates for any fixed nonzero baseline, and gives counterexamples to both extensions. The real-coordinate argument above includes our two irrational ordinates.

With a nonzero baseline, how much of $D$ must we keep? [Try a long first leg and two almost equal turns](../reports/third-direction/walk-rounding.md).

## A construction that gets rid of the angle

![A diameter and a perpendicular chord meeting inside a circle. Beside it, a ray from A cuts a second circle at two possible vertices.](chords.svg)

In the left circle $OP=3$ and the radius is five. The diameter through $P$ cuts off lengths 8 and 2. The vertical chord gives 4 and 4. Their sums differ. Both products are 16.

**Rotate the chord through any angle about $P$.** Call the endpoints $A,B$ and its midpoint $M$. Following [Euclid III.35](https://mathcs.clarku.edu/~djoyce/java/elements/bookIII/propIII35.html) [CHORDS], drop the perpendicular from the center to the chord. It bisects the chord. Take the difference of two squares.

$$
\begin{aligned}
PA\cdot PB&=(AM-PM)(AM+PM)\\
&=AM^2-PM^2\\
&=(R^2-OM^2)-(OP^2-OM^2)\\
&=R^2-OP^2.
\end{aligned}
$$

The same identity holds on the diameter with $M=O$. The line's direction could have been lost completely. If someone later supplies the length of one piece, division recovers the other. If instead they ask for the sum from the product alone, the first two chords already refute the request.

There is a new right angle in this proof. The construction supplies it for every chord. Nobody has to measure it.

## Two reasons an angle may be missing

**Two honest answers.** On the right, start at $A$, aim a ray 30 degrees below $AC$ and seek a point $B$ on it with $AC=8$ and $BC=5$. Drop the perpendicular from $C$ to $H$ on the ray. Then $CH=4$, $AH=4\sqrt3$ and $BH=3$. Both $4\sqrt3-3$ and $4\sqrt3+3$ are positive. The law of sines gives $\sin B=4/5$ in both triangles. Taking only the principal inverse sine discards the obtuse solution. Asking which side of $H$ contains $B$ settles it. See [Kahan, §8](https://people.eecs.berkeley.edu/~wkahan/Triangle.pdf#page=6) [KTRIANGLE@6].

**One answer lost in computation.** [Kahan's Table 1](https://people.eecs.berkeley.edu/~wkahan/Triangle.pdf#page=4) [KTRIANGLE@4] records positive angles computed as zero by a cosine formula on an HP-15C. Here is a separate example for binary64. Give an isosceles triangle sides $1,1,c$ with $c=2^{-30}$. Its apex angle $\gamma$ has

$$
\cos\gamma=1-c^2/2=1-2^{-61}.
$$

The next binary64 number below one is $1-2^{-53}$. Even correctly rounding the exact cosine to nearest gives one. The inverse cosine now returns zero. Keep the half-chord $c/2$ instead. It is exactly representable, and $\gamma=2\arcsin(c/2)>0$. The check uses rational comparisons, with no assumption on the accuracy of a library inverse sine.

## A test for the next calculation

Call the complete state $s$, the part we keep $r(s)$, and the answer after instructions $w$ by the name $A(s,w)$. Fix the instructions we want to permit. Give an unavailable move a separate answer if availability matters.

$$
r(s)=r(t)\quad\Longrightarrow\quad A(s,w)=A(t,w)
\quad\text{for every permitted }w .
$$

One common continuation with two answers disproves permission. This is the idea of a distinguishing suffix in [Trevisan's account of Myhill–Nerode](https://theory.stanford.edu/~trevisan/cs103-14/lecture15.pdf#page=1) [TREVISAN@1]. Here answers may be numbers and there may be infinitely many states.

For a positive answer, give a rule on the saved record. Or provide a way to build **any** representative of that record and prove all representatives answer alike. Agreement proves uniqueness. Finding a representative can still cost work. To overwrite after each move, prove that updating the record gives the record of the updated state. Induction then covers every finite walk. These are separate statements in [`Dovetail.AfterReading`](../Dovetail/AfterReading.lean).

[Try the same question with two alternating currents](phase.md) · [What if we can choose the cheaper diagonal?](rectangles.md#what-about-one-cheaper-branch) · [First run](../reports/third-direction/turns-first.txt) · [Source](../experiments/angle.py)
