# Can you tell which way I went?

A clock has ten positions. A second clock has fourteen. Both start at zero. I choose one secret integer $k$ and add it to both clocks at each visit. You see my departure and every arrival. The hands both point halfway round after one move.

Can you tell whether I went forwards? What if you only owe me the square of the instruction?

Try the two clocks on paper. To use actual points, run these from the repository root. The first argument tells the traveller what to do. The decoder gets only the stated offer and the labelled points at the first observed arrival.

~~~sh
python3 -B experiments/three_visits.py 35
python3 -B experiments/three_visits.py 36 --offer -34 36
python3 -B experiments/three_visits.py 7 --stride 10
~~~

The clock positions count moves from the departure at each prime. At 19 the departure itself is $(8,7)$. Check the [additions](../experiments/which_ten.py) or [first records](../reports/sol-20/first.txt). Try the arrival before reading the calculation.

## replay

[Statement and proof in Rocq](Connections.v#L138) · [integer calculation in Lean](Connections.lean) · [try two steps](../experiments/three_visits.py)

Call the starting point $S$, one ordinary step $D$, and visit $n$ the point $S+nkD$. The observer gets the complete reduction at each of 5, 11, 13 and 17. No intermediate moves or instruction labels reach the observer.

For a concrete walk on $y^2+xy=x^3-x^2-79x+289$ take $P_1=(-10,7)$, $P_2=(-9,19)$ and $P_3=(-8,23)$. Set $S=-5P_1-10P_3$ and $D=2(P_3-3P_2)$. The [first column at 13](../paper/which-ten.md) has period ten. The three other replies stay fixed. Thus the report about position $i$ equals the report about $j$ exactly when $10\mid i-j$. This is the hypothesis `Exact`.

Compare $k$ to $11k$. Their positions differ by $10nk$ at visit $n$. Try an independent measurement on the same walk. For a ruler $q(t)=a+bt+ct^2$ the readings at 0, 10 and 20 give
$$
q(0)-2q(10k)+q(20k)=200ck^2.
$$
Change $k$ to $11k$ and the result is multiplied by 121. This statement includes $c=0$ and $k=0$.

For $c>0$, even someone given **every** local reply cannot always recover this measurement. For any positive joint period $m$, try steps $1$ and $1+m$. Rocq's `no_rule` allows any rule respecting pointwise equality of streams, including a rule with no finite reading bound. For any fixed finite set of good primes, take the least common multiple of the orders of $D$ there. This construction chooses the rival **after** receiving the list. The extra prime 19 separates 1 from 11, and leaves 1 and 71 together.

## sampling

[Statement and proof in Rocq](Connections.v#L49) · [change the sampling times](../experiments/three_visits.py) · [two clocks on the curve](../paper/which-ten.md#which-fourteen)

Jo asked to see the clocks only when the ruler is used. If the common period is $m$, two instructions $i,j$ agree at visit $h$ just when $m\mid h(i-j)$. They will then agree at $2h$ and every subsequent multiple of $h$. Divide $m,h$ by their gcd. The new factors are coprime, so agreement is equivalent to $i\equiv j\bmod (m/\gcd(m,h))$.

At 13 and 19 the orders of $D$ are 10 and 14. Keeping every tenth visit changes the effective period from 70 to 7. Try $-3$ and $4$. They agree at visits 0, 10 and 20 but their squares differ. To use the new period directly with the interval test, apply `sampled_square`.

## boundary

[Statement and proof in Rocq](Connections.v#L79) · [clients](../clients/ThreeVisits.v) · [the signed walk](../paper/how-deep.md#17-which-way-did-i-go)

For the nonempty integer interval $[a,b]$, list the instructions consistent with the observed record. A single remaining value of $k^2$ is enough. A single remaining **instruction** asks more. The test `determined` compares every pair of legal instructions in the same residue class.

* Below width $m$ each list has at most one instruction.
* At width $m$ only the endpoints collide. Their squares agree exactly when $a=-b$.
* Beyond width $m$, the two pairs $(a,a+m)$ and $(a+1,a+1+m)$ both collide. Their sums differ by two. At least one pair fails the square test.

For $m=70$ the offer $[-35,35]$ lets us report every square. Both signs of 35 are possible when both hands point halfway round. Kit moved the offer one place to the right. Now $-34$ and $36$ collide. The number of choices stayed the same.

## bend

[Statement and proof in Rocq](Connections.v#L121) · [the two separate sums in Lean](Meeting.lean) · [a moving signal](../paper/start-at-the-other-end.md#10-before-you-show-me-anything-move-one-place)

Take a triple at $x-h,x,x+h$. The weights $1,-2,1$ kill the constant and the linear term. In the three squares the terms in $x^2$ and $xh$ also cancel. Exactly $2h^2$ remains. Multiply by the quadratic coefficient.

* An additive reading of $S+tD$ gives zero. So does any function of the original four replies at visits 0, 10 and 20, because all three replies coincide.
* A full canonical height gives $2h^2H(D)$ on the integer positions $S+(x-h)D,S+xD,S+(x+h)D$. Use $x=h=10k$ for the three visits. In the Lean Gram matrix the off-diagonal entry is **half** the linear coefficient.

## fifth

[Statement and proof in Rocq](Connections.v#L161) · [gap on the fifth pass](../paper/start-at-the-other-end.md#10-before-you-show-me-anything-move-one-place) · [the leading coefficient](../paper/how-deep.md#11-two-mistakes-that-fit)

Given the fifth gap $K+Mt+C_2t^2/2$, the observers may apply the weights separately. Subtract their results to obtain $h^2 C_2$ by `fifth`. The factor of two has cancelled. At $h=1$ this recovers the missing third gap, even when $M$ is unknown. On the two rank-two examples with analytic order two this is the coefficient $L''(E,1)/2$. Relating the signal to the derivative uses the Mellin identity and the two lower zeros.

The gap formula requires the two earlier agreements. A single impulse of weight one at zero gives fifth gap $t^4/24$, for which the conclusion already fails at $0,1,2$. Apply the weights to get $7/12$. Its third gap at zero vanishes.

## A single height

[Proof of the gap and the interval test](Connections.v) · [six heights](../paper/how-deep.md#18-how-much-of-one-reading) · [experiment](../experiments/one_height.py)

Keep $S$ and the actual ruler fixed. For $-203<b<-197$ and $125<c<128$, `closest` bounds the gap between $q(i)$ and $q(j)$ for **all** integers $i<j$. Try dividing the difference by $j-i$. What extra restriction does $i+j=2$ put on $j-i$?

An interval of width 64 contains at most one such reading. Try these without giving the decoder any possible steps.

~~~sh
python3 -B experiments/one_height.py --between 256 320
python3 -B experiments/one_height.py --between 281 281 --last 5
python3 -B experiments/one_height.py --between 281 281 --last 6
~~~

A certified containment supplies an instruction. A partial overlap leaves a candidate. An empty list contradicts the promise. The two students [changed the constant](../reports/sol-20/README.md) to show why the bounds on $b,c$ and an interval alone cannot identify the instruction across rulers.

Use `--promised` only to ask what follows **if** the interval contains a true reading. The program then stops when at most one candidate is left. Compare the same data without the promise.

~~~sh
python3 -B experiments/one_height.py --between 161900 161964 --promised
python3 -B experiments/one_height.py --between 161900 161964 --last 6
python3 -B experiments/one_height.py --between 162200 162264 --last 8
~~~

For the first interval the conditional answer is $-35$, yet no reading lies there. The last command certifies a different interval for $-35$.

## A change of departure

[Two departures](../paper/how-deep.md#19-where-did-i-start) · [the four enclosures](../reports/sol-20/departure.txt) · [Rocq examples](../clients/ThreeVisits.v)

Choose the departure $U=84S$. The reply there is $O$ at every one of the five primes. The same holds at $-U$. On the walk starting at $U$, the coefficient of $t$ in $H(U+tD)$ is $84b$ and the quadratic coefficient is still $c$. Apply `between_integers` with $s=132$ and margin 10. The two adjacent integers bound all the differences because the factor $84b+c(i+j)$ increases with the sum.

Now negate the departure and reverse the step of 35. Locally the step equals its negative. The coefficient of $t$ changes sign when the departure is negated. With both changes together, the readings agree at **all** visits. Try `reflection` or `same_public_data`. For a control, reverse only the step at the known departure $U$.

## Choose before moving

[A choice that works for every instruction](../paper/how-deep.md#20-may-i-choose-my-departure) · [Rocq proof](Connections.v#L262) · [program](../experiments/prepare_walk.py)

Take an actual rational point $P$ as input. We can start from $P$ or $P+84S$ without changing the replies at the five primes. Can we arrange that a height will distinguish the steps before anyone tells us which step they will use?

~~~sh
python3 -B experiments/prepare_walk.py -9 19
python3 -B experiments/prepare_walk.py O --last 7
python3 -B experiments/prepare_walk.py O
~~~

The program prints the chosen point, the doubling stage and two consecutive integers. For each integer $z$ it encloses the factor $B+cz$ in millionths, where $B$ is the linear coefficient at the chosen point. If the first upper bound is below $-5$ and the second lower bound above 5, every integer sum is covered. The same choice will work for every pair of distinct signed steps. With a cutoff it can instead report that the choice remains unresolved.

Try giving the chooser only the five replies about $P$. At $P=O$ it must move, and at $P=-84S$ it must stay. The input looks identical. A recipe with access to the actual point can do something that a rule on these five replies cannot do.

## paired_exchange

[Statement and proof in Rocq](Paired.v#L29) · [eight marks](../paper/which-ten.md#16-can-eight-marks-replace-forty-rows) · [exact replay](../experiments/paired.py)

At 13 take the coordinate $a$ modulo twenty along $R$. At 53 take the two coordinates $(b,c)$ modulo sixteen and four, with $R=(2,0)$. On the curve $J=84S$ has paired coordinate $(0,4,0)$. The additive label $b-2a$ modulo eight is unchanged by adding $R$. Move by $J$ only for label zero. The theorem proves that every final label is nonzero. The accompanying lemmas certify cyclic wrap and additivity and handle the common clock.

The resulting label avoids the paired clock table for every local pair. It avoids all height ties for every rational departure exactly when every rational point perpendicular to $D=2R$ has label zero. This condition remains open.

## eight_distinct

[Statement and proof in Rocq](Paired.v#L43) · [minimum on rational arrivals](../paper/which-ten.md#can-you-make-the-marks-add)

An eight-periodic orbit in the quotient of any additive reader's image by the subgroup generated by the mark of $R$ must contain eight distinct labels if its fourth step differs from its initial label. The local identities $8P_1=12R$ and $J=4P_1+24R$ supply that period and distinction for any successful additive rule on rational arrivals. The finite arithmetic provides the coordinates and these identities. Retaining the label modulo four merges the rational departures $O$ and $-J$, for which opposite choices are necessary.

## four_marks

[Statement and proof in Rocq](Four.v#L170) · [four labels on paired arrivals](../paper/which-ten.md#which-of-four-readings-shall-i-keep) · [finite controls](../experiments/four_marks.py)

The group of paired records modulo the forty entries generated by $R$ is $C_8\times C_4$, with coordinates $(l,w)=(L,c)$. Its shift is $(4,0)$. In the application the subgroup consists of the records of rational points perpendicular to $D$. We do not know which subgroup occurs on the curve. The proof takes a membership test as input.

The subgroup is represented by a decidable predicate on integer pairs, containing the periods $(8,0),(0,4)$ and closed under integral linear combinations. If it avoids $(4,0)$, its column at second coordinate zero has first coordinate zero modulo eight. The projection to the second coordinate is injective on the subgroup and has order one, two or four. Its graph extends to one of the four homomorphisms $w\mapsto 2kw\pmod 8$. Conversely each such graph avoids $(4,0)$. Formal controls exhibit the full graph requiring $k=3$ and the horizontal subgroup containing $(4,0)$.

## read_four_marks

[Statement and proof in Rocq](Four.v#L322) · [two adaptive calls](../paper/which-ten.md#may-i-use-your-working-rule-twice) · [finite controls](../experiments/four_marks.py)

Given a rule promised to move on the subgroup and stay on its shift, the theorem selects a label with two adaptive calls. Its first input is $(0,2)$ and its second input is either $(0,1)$ or $(2,1)$. The curve supplies full records at these readings by putting $M_0=P_1+P_2+5P_4$ and using the rational departures $2M_0$, $M_0$ and $2P_1+M_0$ respectively. The proof makes no assumption of decidability of subgroup membership. The promise that the supplied rule works for every rational arrival remains an arithmetic hypothesis.

A common rule for a nonempty family of the feasible groups exists precisely when they form an inclusion chain. Two different graph values at one second coordinate can be multiplied by a common integer to make their difference $(4,0)$, forcing opposite choices at the same class. Thus the union of the compatible groups must be a graph, and their domains must be nested subgroups of the second clock. Conversely use a label for the largest member of a chain. Equivalently one of the four labels suffices for the entire family. There are 21 chains among 127 nonempty feasible families, comprising seven singletons, ten pairs and four triples.

The two-query procedure first takes a move bit at $(0,2)$, then a move bit at $(0,1)$ if the first answer was move, or $(2,1)$ otherwise. The first bit chooses a parity and the second chooses the appropriate one of the two remaining labels. Two fixed queries cannot suffice for all four maximal graphs. Four possible transcripts would need to be disjoint, so every model would have to force both answers. A point whose response is forced by all four graphs can reveal at most parity, whereas an odd second coordinate leaves two models free to answer either way. Three fixed queries at the three displayed classes suffice. The tests cover all 32 single-query sites, 528 unordered fixed site pairs including repeated classes with arbitrary free replies, and all permitted adaptive responses for seven feasible groups. Run `python3 -B -m unittest discover -s experiments -p test_four_marks.py -v`. These are abstract subgroup models.

## grid_tie

[Statement and proof in Rocq](Reflection.v#L28) · [fifth gaps](../paper/start-at-the-other-end.md#14-which-two-visits-could-have-the-same-gap) · [exact controls](../experiments/reflection.py)

After two everywhere agreements the fifth gap is quadratic. Keep $F=g(x+h)-g(x-h)$ and $B=g(x-h)-2g(x)+g(x+h)$ in a common signed scale. At grid indices $i\ne j$, the equality of readings is equivalent to $F+(i+j)B=0$. If $B=0$ the signed first difference distinguishes constant gaps from a linear injection. Otherwise $-F/B$ specifies the reflection, and must be integral for a pair at distinct integer visits. The theorem `reflection_sum` proves existence on the full grid. The theorem `reflection_forward` requires a positive sum for the grid restricted to nonnegative indices. The theorem `reflection_subgrid` characterizes the existence of a tie at a retained pair with indices in $r+m\mathbb Z$ by requiring a sum congruent to $2r$ modulo $m>0$.

Translate the central position by half a step. The theorem `reflection_half_step` gives the new signed differences $F+B,B$. For nonzero bend the required sum decreases by one. A half-integer required sum permits a cross-grid tie on the union even if neither half separately admits a tie.

Run `python3 -B experiments/reflection.py` to replay the signals, or supply two exact signed differences.

~~~sh
python3 -B experiments/reflection.py -12 12 --origin 2 --stride 3
python3 -B experiments/reflection.py --stride 1/2 -- -1/3 2/3
~~~

The origin and positive stride are expressed in the original grid's index units, and may be rational. The two examples report the required sum on the new integer indices and exhibit a pair at original sites. Use `--` before negative fractions. With zero bend the command reports the constant or linear case. The exact controls run with `python3 -B -m unittest discover -s experiments -p test_reflection.py -v`. The single impulse control keeps neither earlier agreement, and its quartic gap defeats the quadratic criterion.

## reflection_half_step

[Statement and proof in Rocq](Reflection.v#L102) · [half-step control](../paper/start-at-the-other-end.md#15-keep-half-the-visits)

For the same quadratic gap keep the spacing $h$ and translate the common centre from $x$ to $x+h/2$. The two exact differences become $F+B,B$. When $B$ is nonzero, the sum required for equal gaps on each integer grid consequently decreases by one. With nonzero bend, joining the grids permits a tie between the two half-step classes exactly when the original required sum belongs to $\mathbb Z+1/2$. The quarter-shifted finite signal tests this case.

## three_gaps

[Statement and proof in Rocq](Gaps.v#L34) · [three readings on the curve](../paper/how-deep.md#21-which-three-readings-must-i-keep) · [exact controls](../experiments/test_gaps.py)

For a common quadratic ruler with positive quadratic coefficient, locate an integer $m$ whose reading is at most that of each adjacent integer. Translating by $m$ leaves a quadratic with linear coefficient $L=B+2cm$ satisfying $-c\le L\le c$. The three gaps from the neighbouring readings are $c-L,c+L,2|L|$. Every other gap is at least one of these, and they are attained. `three_gaps` uses a strict threshold and proves both directions, including ties among the three readings.

At departure $P=-3P_1$ on the curve of §17 the nearest sum to $-B/c$ is zero and the distance to the nearest multiple of $c$ is between 3 and 4. The least gap is twice this distance. Adding $R=D/2$ shifts $B$ by exactly $c$ and changes the least gap to that distance itself. The finite calculation uses the external height law and the six stage-five bounds. No test needs to decide real equality.

## paired_gaps

[Statement and proof in Rocq](Gaps.v#L68) · [two departures](../paper/how-deep.md#22-may-i-keep-the-half-step-secret) · [choose before moving](#choose-before-moving) · [fifth gap as a quadratic](#fifth)

A half-step shift exchanges the two parities of the sum in the factored gap equation. For a nonnegative threshold, requiring both rulers to separate every pair of integers gives precisely the unweighted distance test. The original test is sufficient for either ruler individually, and necessary for the pair. An odd sum gives a consecutive pair on the first grid. For an even sum subtract one and use a consecutive pair on the second grid.

~~~sh
python3 -B experiments/test_gaps.py
~~~

### Use one choice twice

The combined example [HalfStep.v](../clients/HalfStep.v) proves `half_step_choice`. The label $b-2a\pmod 8$ from [paired_exchange](#paired_exchange) gives the same stay or move answer at the two half-step partners. Compute the two signed differences $F,B$ as in [grid_tie](#grid_tie) at the chosen first centre. At the chosen partner they are $F+B,B$. For positive curvature and threshold $d\ge0$, the two grids both have every within-grid gap greater than $d$ exactly when $|F+zB|>2d$ for every integer $z$. The factor of two comes from the signed filter.

The papers write $J$ and $U$ for the same movement $84S$. The client's real argument displacement $v$ is $u/(2c)$ when adding $U$ changes the height ruler's linear coefficient by $u=2\langle U,D\rangle$. Adding $U$ can also change the constant term by a different amount. Every height difference and both signed filters cancel the constant. This use of the ruler identity requires no assumption that $U$ is parallel to $D$.

The [coupled calculation](../experiments/test_gaps.py) uses $-3P_1$ and $-3P_1+R$. Both labels equal one, so the additive rule stays. The filters satisfy $-8<F<-6$, $250<B<256$, and $z=0$ fails the threshold $2d=10$. At the partner the consecutive gap lies strictly between three and four.

Can I repair the rule by moving on one? If those are my only two possible departures, moving works at both. A rule on marks for all rational arrivals also owes an answer at zero. In the [six-prime example](../reports/fable-08/README.md#try-the-stronger-promise) the departures $-30D$ and $-72S$ both have mark zero and agree even on the full replies. One requires a move and the other requires a stay. This obstruction concerns a margin of five. Avoiding exact ties alone is [still open on the curve](#four_marks).

### Try the three-reading instrument

~~~sh
python3 -B experiments/gaps.py 7 0 13
python3 -B experiments/gaps.py 15/2 0 25/2
~~~

Supply exact integer, decimal or fraction readings at the centred indices $-1,0,1$. The program checks positive curvature and a middle reading no higher than either neighbour. It returns a sharp minimum with an attaining pair for the first grid and for both within-grid promises simultaneously, including which grid attains the paired minimum. Its default threshold is five. The first command gives six and three, with the second grid supplying the latter. The second command gives exactly five on the first grid, a failed strict comparison. `python3 -B experiments/gaps.py 0 1 3` is rejected because the middle reading is above a neighbour. The unit tests also check very large integer readings, exact fractional arithmetic and witnesses.

## Use the proofs

Use Rocq 9.3.0 with its standard library. In a local file import the module and try a new interval.

~~~coq
From Stdlib Require Import ZArith Lia.
From Dovetail Require Import Connections.
Open Scope Z_scope.
Example shorter : determined 12 (-6) 6 (fun k => k*k).
Proof. apply boundary; lia. Qed.
Print Assumptions sampled_square.
~~~

To use both the choice of a mark and the test of a common movement, add these lines. Changing the graph's index from 3 to 0, 1 or 2 changes the answer computed by the two calls.

~~~coq
From Dovetail Require Import Paired Four Reflection Gaps.
Require Import HalfStep.
Check half_step_choice.
Eval compute in (choose_k (graph_rule 3)).
~~~

Run `./scripts/connections --use myfile.v` from the root. The script compiles in a temporary directory. Both [ThreeVisits](../clients/ThreeVisits.v) and [HalfStep](../clients/HalfStep.v) are checked even without your file. The integer results are closed under the global context. The real results use the standard library's classical Dedekind reals. The audit reports dependent functional extensionality and `sig_forall_dec`. No experiment uses a decision procedure for equality of real numbers.

For Lean run `lake build Client.Connections`. [Import the operations](Connections.lean) or change [the offer and the requested measurement](../clients/Client/Connections.lean). Lean uses exact integer units. The two systems check separate proofs. We compare the operations by hand and on common examples. Neither kernel verifies the translation into the other or the English. The source of the local periods, the height law, the numerical bounds and the analytic gap equation remains visible in the [ledger](../CLAIMS.md).
