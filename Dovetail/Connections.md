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

## exclusion_multiples

[Statement and proof in Rocq](Exclusions.v#L131) · [two forced reports](../paper/which-ten.md#must-a-false-answer-come-along-when-i-double)

For two subgroup models omitting $s=(4,0)$, if $x$ belongs to the first and $x+s$ to the second, then multiplication by every integer $n$ preserves membership of $nx$ in the first and of $nx+(n\bmod2)s$ in the second. Their translates by $s$ are outside the respective subgroups. Hence the forced first action is move at every multiple. The forced second action is move on even multiples and stay on odd multiples. Arbitrary answers at free classes need not satisfy this parity relation. The trivial subgroup supplies the control.

## exclusion_certificate

[Statement and proof in Rocq](Exclusions.v#L71) · [two claimed exclusions](../paper/which-ten.md#what-must-the-two-answers-carry-together) · [finite controls](../experiments/exclusions.py)

The two adaptive answers, even if given arbitrarily, produce a label index $k$ and classes $a,b$ claimed safe, with $a=2b+s$ and $b=(2k+4,1)$. The chosen label vanishes on the forbidden subgroup exactly when all three classes $s,b,a$ are outside it. The theorem is valid for any integer $k$ and does not assume membership decidability. The proof subtracts $2kw$ from the first coordinate, then uses closure under multiples to turn a nonzero first residue into four. This yields one of the three obstructions. If the shift itself lies in the subgroup, both reported exclusions can hold for a failed label.

~~~sh
python3 -B experiments/exclusions.py move move
python3 -B experiments/exclusions.py move move --model 1
python3 -B experiments/exclusions.py move move --model shift
~~~

The no-model command prints the exact obligations without deciding them. A model option tests a finite abstract subgroup, with 0 through 3 selecting the corresponding maximal graphs, or zero and shift for the two additional controls. The tests replay all 22 subgroups and all four transcripts. No query reads actual height data.

## exclusion_at_most_one

[Statement and proof in Rocq](Exclusions.v#L111) · [unknown answer convention](../paper/which-ten.md#have-you-changed-the-meaning-of-move) · [finite controls](../experiments/test_exclusions.py)

Assume the subgroup omits $s$. It cannot contain both $b$ and $2b+s$, since subtraction would give $s$. In the classical finite model, for 28 possible subgroup/transcript pairs the counts for both exclusions true, first false only, second false only are 12, 12 and 4. The Rocq proposition rules out two failures without supplying a procedure for selecting a true exclusion. The result also does not identify the actual forbidden subgroup on the curve.

Suppose the speaker uses one successful rule and either reverses all its words or keeps them all. Ask at the origin to learn the convention, then decode the two adaptive answers. Three adaptive calls are necessary and sufficient in the four maximal models. Four fixed calls are necessary and sufficient. The exact controls test 32 single sites, 528 unordered pairs and 5,984 unordered triples of fixed quotient readings, including repeated classes with independent free replies at distinct full records. Repeating the identical record supplies just one bit and cannot improve the lower bound. An entirely counterfeit complementary rule from a different maximal subgroup still passes internal consistency checks. On a particular run the [certificate](#exclusion_certificate) uses only the visited classes. Assume the subgroup omits the shift. Interpret the word heard at the origin as move. The label succeeds precisely when that convention is respected on the forced questions we reach. Free choices and answers off that path impose no further conditions on the selected label. The transcript alone cannot establish that promise.

## two_anchors

[Statement and proof in Rocq](Anchors.v#L7) · [authenticated readings](../paper/start-at-the-other-end.md#16-how-many-places-must-i-change) · [the two signed differences](#grid_tie)

Two real quadratics agreeing at distinct sites $r,s$ differ at every site $t$ by $(c'-c)(t-r)(t-s)$. The corollary `anchored_site` says a changed quadratic coefficient obliges every report away from the anchors to be false. `anchored_difference` gives the error in the signed change from $x$ to $y$ as $(c'-c)(y-x)(x+y-r-s)$. A pair with the original midpoint preserves the signed change, even if both individual readings are false. A third authenticated site determines the quadratic. These results require no sign or positivity of the quadratic coefficients.

~~~sh
python3 -B experiments/anchors.py
~~~

The exact impulse example uses $12p$, its unit translate and $p*p$. These signals have zero moments of orders zero and one, so the first two agreements hold. Their fifth gaps span the space of quadratics. The original and counterfeit show how the signed change between $-1$ and 2 survives a false curvature anchored at 0 and 1.

## even_anchor

[Statement and proof in Rocq](Anchors.v#L58) · [one radius](../paper/start-at-the-other-end.md#17-keep-just-one-radius) · [five reports](../paper/start-at-the-other-end.md#18-the-witness-brings-five-readings)

If both quadratics are even, a single authenticated radius suffices for their possible difference to be $(c'-c)(t^2-r^2)$. If the coefficient differs, they agree precisely on the authenticated radius. They give the same signed difference between two sites exactly when their squares agree. The even analytic signal on Stein is an application assuming the quadratic formula for the fifth gap. The independent interval for the third gap still contains zero. Two authenticated radii would determine it. Synthetic impulses demonstrate the instrument's information limits.

~~~sh
python3 -B experiments/anchors.py --samples 1 7 26 55 97
python3 -B experiments/anchors.py --samples 1 1 1 1 1
python3 -B experiments/test_anchors.py
~~~

Two consecutive third differences of five readings give a consistency check. A nonzero pair in one of the five single-error directions identifies a candidate repair. This is a unique correction only with a promise of at most one false report. With no such promise, a nonzero check establishes at least one error (at least two when the direction is outside the five lines). A zero check establishes compatibility with a quadratic. No synthetic rival is a new analytic signal for the actual curve.

## outside_anchored

[Statement and proof in Rocq](Anchors.v#L91) · [unordered shifted pair](../paper/start-at-the-other-end.md#19-can-every-reading-be-false) · [linked client](../clients/Carry.v)

The pair of readings at $-r,r$, $r\ne0$, may be exchanged and have an arbitrary common additive offset. For two quadratic rulers satisfying this joint hypothesis, every signed outside change at $-h,h$ has the same magnitude. The proof applies `anchored_difference` after translating the free constant and reversing the linear coefficient if necessary. It places no bound on the common offset, curvature, or individual reading errors. A changed midpoint and separate offsets have exact negative controls.

## transport_separation

[Statement and proof in Rocq](Transport.v#L44) · [transported gaps](../paper/how-deep.md#23-may-i-hide-the-distance-between-the-two-departures) · [reader and calibration](../experiments/transport.py)

For genuine outside signed gaps divided by two, $g(A)=2\langle A,D\rangle$. If original rational arrivals satisfy $g(B-2A)=nc$, the diagnostic after movements by $\epsilon U,\eta U$ is $nc+(\eta-2\epsilon)u$. The movement codes range from minus two to one. If $0\le d<u+pc<c/6$ for some integer $p$, the theorem separates distinct codes by more than $d$ for every pair of integers $n,m$. On the original curve take $p=133$ and $d=10$ using the eight-stage bounds. The rational transport hypothesis is supplied, for example by constructing $B=2A+nR$.

## transport_absolute

[Statement and proof in Rocq](Transport.v#L93) · [magnitude mystery](../paper/how-deep.md#24-tell-me-only-the-magnitude) · [reader](../experiments/transport.py)

For any set $N$ of allowed integers, with the bounds in [transport_separation](#transport_separation), magnitudes of the diagnostic for different movement codes are separated by more than $d$ exactly when $N$ contains no integer together with its negative. For the reverse direction the codes $1,-1$ give exactly opposite diagnostics at $n,-n$. A class modulo three can already suffice. Try the interval below. The reader is promised that it contains the true magnitude and has width at most ten.

~~~sh
python3 -B experiments/transport.py --between 18606 18610 --absolute --residue 280 420
~~~

The two author commands on [the following page](../paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose) construct the actual departures. The reader refines the curvature and shift bounds without knowing $n$ and can use a stage cutoff to report unresolved. The control at $A=-U/2$ distinguishes loss of one common orientation from independently losing the sign of each gap.

## transport_error_bound

[Statement and proof in Rocq](Transport.v#L118) · [equally wrong measurements](../paper/how-deep.md#26-can-both-of-your-measurements-be-wrong) · [joined controls](../experiments/carry.py)

If the pair of exact measurements at opposite sites $-r,r$ has genuine difference $2rT$, and errors $e_-,e_+$ before possible exchange, the reported magnitude divided by $2r$ differs from $|T|$ by at most $|e_+-e_-|/(2r)$. The proof uses the reverse triangle inequality. At radius $r>0$, an independent error-difference bound $\delta\le10r$ yields an enclosure of width at most ten when the reported pair is exact. A preexisting diagnostic interval of width $w$ after division and absolute value needs $w+\delta/r\le10$ for the same uniform width guarantee. Equal errors give an exact magnitude even if both reports are false. For a single reported quadratic obeying the common shift and exchange condition, dividing the magnitude of the outside change by twice the radius gives the same answer at every positive radius. Independent false reports have no such extension.

Run `python3 -B experiments/carry.py` and `python3 -B -m unittest discover -s experiments -p test_carry.py -v`. The exact synthetic reports and the two stage-eight arithmetic bands are distinct inputs. The arithmetic bands distinguish the two modeled movements at hidden transport 280 and coincide at zero. The synthetic control adds $1+t^2$ at all sites and permits exchange. A shift in the midpoint or unequal errors can change the result. The [radius-two control](../experiments/test_carry.py) adds a common error of $10^{12}$. A further 20 on just one side gives width ten. A further 21 exceeds this width and still leaves the two particular choices distinct. The genuine arithmetic transport, residue and difference-of-errors bounds remain supplied promises. None is certified by a compatible counterfeit record.

## What survives at every radius?

[Opposite instructions](#exclusion_multiples) · [An unordered pair](#outside_anchored) · [A measurement with its sign erased](#transport_absolute) · [Replay](../experiments/carry.py)

Use [Carry.v](../clients/Carry.v) to compare the two instructions at a paired local element $x$ and its double. The subgroups in `invited_actions` omit $(4,0)$, and they contain $x$ and $x+(4,0)$ respectively. A valid rule must move on the subgroup and stay on its translate. The resulting actions are move/move and stay/move, as certified using `exclusion_multiples`. With move recorded as 1 they have codes $k=-1$ and $k'=1$ for twice the first reading subtracted from the second.

For final departures $A',B'$ form the single quadratic
$$
Q(t)=H(B'+tD)-2H(A'+tD).
$$
Its constant disappears when we subtract, its linear coefficient is $T=g(B')-2g(A')$, and its quadratic coefficient is $-c$. The client assumes the arithmetic height law supplies actual quadratic rulers $Q(t)=a+(nc+ku)t-ct^2$ and the corresponding rival.

If reported quadratics retain each unordered anchor pair at nonzero radius up to a common additive shift, `outside_slope` recovers the magnitude of its linear coefficient as half the magnitude of the reported change between $-1$ and 1. The hypotheses $d\ge0$ and $d<u+pc<c/6$ then give separation greater than $d$ for the two action codes whenever the allowed integer set contains no opposite pair, by `carry_separation`. The class $280\pmod{420}$ satisfies this condition. At $n=0$ the two action codes yield equal magnitudes, proved in `carry_collision`. The client allows the reported curvature and constant to be arbitrary, even if every individual reading is false. The joint anchor hypothesis and the external arithmetic inputs are essential to the guarantee.

In [§24](../paper/how-deep.md#24-tell-me-only-the-magnitude) the two possible subgroups use the same initial element $x$, yielding the two codes by `invited_actions`. In [§25](../paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose) two distinct histories with initial elements $x,x+(4,0)$ use a single specified rule. They have $n=280,700$ and codes $1,-1$, respectively. Both integers belong to the class $280\pmod{420}$. The separation follows from `transport_absolute` once these actions have been computed. This leaves the actual forbidden subgroup open.

Count the [local observations](../experiments/test_transport.py). There are two departures, each read at six primes before and after acting. Of the 24 entries, 23 coincide. At 53 the first departure is $(0,17)$ in one history and $(4,3)$ in the other. After acting, both give $(0,17)$. If you keep just this last point, can you tell which instruction was given?

Replace every reading by $Q(t)+1+t^2$. Can you keep the outside magnitude?

At a single radius, knowing that the unordered pair is correct up to a common shift amounts to knowing its absolute difference. The quadratic law lets you carry that information to other radii. A rival quadratic with an added linear term can pass every internal consistency test and change the absolute difference.

~~~sh
python3 -B experiments/carry.py
~~~

The [exercise](../paper/how-deep.md#26-can-both-of-your-measurements-be-wrong) uses exact synthetic rulers to let you see both individual errors. It also computes interval bounds from the curve. The artificial values $c=126$ and $u=-133c+14$ serve only the first calculation. Moving the midpoint to one spoils the cancellation.

## What can a listener recover?

[Move the marks](../paper/start-at-the-other-end.md#22-move-the-marks-by-half-a-step) · [Count digits](../paper/how-deep.md#28-can-the-bottom-survive-the-rounding) · [Keep a beat](../paper/which-ten.md#can-you-hear-where-the-count-turned) · [Listen.v](../clients/Listen.v) · [Public comparison strips](../experiments/README.md#listen-to-the-turn)

Take a list of real reports $r_j$. At each edge put $r_{j+1}$ on the diagonal and $r_j$ off it. Add whatever row and column offsets you please, even new ones at each edge. The contrast is twice the change in the reports. This operation can be performed on two measured counts without access to an exact height.

The client applies that identity to a list whose differences approximate the height differences for $8X-jR$. The theorem `heard_turn` identifies a negative contrast followed by a positive one with the unique turn. Under the supplied curvature, transport and difference-error hypotheses it recovers both movement bits and the code from the phase. In `phase_from_clip`, add the number of down steps to the phase of the first site. The replay can substitute the signs of certified count changes directly. A listener never has to reconstruct the quadratic or any entry of a table.

Try one clip starting at site 4 and another at $-2$. Both read down, down, up, up. Keep the start modulo six. Then keep it modulo four. The code in `six_beats_collide` uses $n=-265,k=-2$ and $n=0,k=0$. An absolute label discloses more still. Which part of the answer would you lose by cutting both clips at the turn?

## Two turns on a shared count

[Seven Beats](https://protonk.github.io/Dovetail/) · [Album.v](../clients/Album.v) · [Reproduce the score](../experiments/README.md#seven-beats)

What if the drummer forgot where zero was? Give the two turns $m$ and $8m+k$ the same unknown offset $a$. Keep both labels modulo $d>0$. Their difference is $7m+k$ modulo $d$. If seven divides $d$, reducing once more modulo seven identifies $k$ among $-2,-1,0,1$. Otherwise choose $m$ with $7m+1$ divisible by $d$. Offset the count by $-m$. Both labels are zero, just as for $m=k=a=0$. This is `unmarked_duet`. At period four the collision already occurs with $m=1$.

At seven, $m=n-133k$ has the same residue as $n$. Record the first turn before choosing the moves. Only the sum of the transport and the offset must carry over modulo seven (`before_the_moves`). A recording starts two sites before its turn. Advancing that cut brings the bass earlier. For bass positions $A,B$ numbered from one and known delay $t$ in B, `recover_bass` gives $k$ as the least nonnegative residue of $A-B+t+2$ modulo seven, less two. With $A=6,B=1$, try $t=0$ and $t=1$.

## diagonal_contrast_invariant

[Statement and proof in Rocq](Exchange.v#L8) · [two tables](../paper/start-at-the-other-end.md#20-keep-the-instrument-and-change-the-walk)

Sum the diagonal entries and subtract the other two. Every row and column enters once with either sign. The tables $25,1,1,25$ and $35,2,3,18$ both give 48.

## diagonal_residual_sharp

[Statement and proof in Rocq](Exchange.v#L14)

If the largest remaining magnitude is $e$, the contrast has magnitude at most $4e$. The proof gives four actual adjustments attaining the lower bound. With all readings centred in this way the remaining table still has entries of magnitude 12 in the example.

## shifted_quadratic_contrast

[Statement and proof in Rocq](Exchange.v#L54)

At the four choices of signs the sites are $x+r,x-r,x-r,x+r$. For a quadratic the contrast measures $4r$ times the slope at $x$. Move the midpoint on the even quadratic $1+6t^2$. With radius one the contrasts at 0, 1 and 2 are 0, 48 and 96.

## matched_contrast_drift

[Statement and proof in Rocq](Exchange.v#L62) · [two radii](../paper/start-at-the-other-end.md#21-will-the-error-follow-us)

Subtract the contrasts at two distinct radii about the same midpoint. A constant additive contrast error disappears. A difference in those errors remains divided by four times the radius difference. In the [replay](../experiments/tuning.py), 56 and 104 return 12, while 56 and 112 return 14.

## site_threshold

[Statement and proof in Rocq](Tuning.v#L18)

Visit each site twice and reuse its reported reading. The diagonal contrast has the correct strict sign for every pair of site errors of magnitude at most $e$ precisely for a gap larger than $2e$ in magnitude. At equality opposite errors can tie the sites. This budget is per site. The decimal experiment below bounds the error in a difference directly.

## digit_adjacent

[Statement and proof in Rocq](DigitOrder.v#L57) · [counting](../paper/how-deep.md#27-keep-the-ruler-move-the-walk)

In coordinates centred at the predicted turn, two distinct integer indices $i<j$ with $i+j\ne0$ have ideal gap $(j-i)(c(i+j)/4-p/2)$. If $|p|/2+e<c/4$, its sign survives every allowed difference error. Adjacent indices always qualify.

## digit_order

[Statement and proof in Rocq](DigitOrder.v#L87) · [neighbours](../paper/how-deep.md#29-both-neighbours-are-higher)

At $i+j=0$ the smaller index is at most $-1$, so $j-i\ge2$. The additional bound $e<|p|$ decides the remaining comparisons. For $p=0$ the same error budget can support either order, as in `zero_symmetric_control`. The lemma `tune_residue` uses the additional transport promise $n\equiv1\pmod3$ to separate the codes at a known turn with the sign test.

## both_scaled_order

[Statement and proof in Rocq](Both.v#L7) · [two kinds of multiplication](../paper/which-ten.md#which-part-did-you-multiply-by-eight)

For $X=-W,-2W$ the two walks $X-jR$ have identical order on all integer sites, even for widely spaced comparisons. Multiplying every point by eight multiplies each ideal height difference by 64. The same absolute difference allowance still works. The theorem allows any real scale of the two quadratics at least one.

## tuned_minimum

[Statement and proof in Rocq](Tuning.v#L77) · [the error allowance](../paper/which-ten.md#will-a-digit-go-the-wrong-way)

Starting at $8X$ **with the old step** gives the ideal height $a+cj^2/4-4Tj$. Translate by $8(n-133k)+k$. The new linear parameter in [digit_adjacent](#digit_adjacent) is $p=k(8v-c)$. Its absolute half is less than nine. The standard error budget of 14 here covers the [calculated bound](../CLAIMS.md#tuning-the-walk--21-december-2026) of 13.105. The theorem assumes the quadratic law and inequalities. The rational calibration supplies them separately.

## retune_recover

[Statement and proof in Rocq](Retune.v#L10) · [the changed departure](../paper/which-ten.md#can-you-change-the-journey-before-you-count)

For an absolute turn $M$, subtract two from the least nonnegative remainder of $M+2$ modulo eight. The result must be one of $-2,-1,0,1$. The other four residues allow rejection. The lemma `retune_unique` also recovers the hidden transport.

## retune_movements_recover

[Statement and proof in Rocq](Retune.v#L40)

The first bit equals one when the recovered code is negative. The second is its residue modulo two. Try $M=-2$ and $M=-1$.

## retune_general_residue

[Statement and proof in Rocq](Retune.v#L51)

A code from $-2$ through 1 can be read from $qm+k$ with any integer $q\ge4$. At three the codes 1 and $-2$ can coincide. This is an implication about integers. A different number of copies requires a fresh proof of the location of the turn.

## turn_phase

[Statement and proof in Rocq](Retune.v#L82) · [the clip](../paper/which-ten.md#can-you-hear-where-the-count-turned)

For a repeating label of period $d>0$, all possible turns with a given label have the same code exactly when $4$ divides $d$, with the condition required for every label. Otherwise some multiple of $d$ is two modulo four. The proof constructs a collision of codes zero and $-2$. With period four every phase is used, so the absolute label's spare residues can no longer detect a bad report.

## One review for three papers

[Two pages to try](../paper/which-ten.md#what-if-one-critic-reads-all-three-papers) · [Joint client](../clients/Printing.v) · [Exact controls](../experiments/test_printing.py)

Give one editor the three files. In the first the printed pair is $(s,r)$ modulo two. In the second it is $(x,y)$ modulo seven. In the third it is a single signed change $d$. The later readings are
$$
 (s+e,r+f),\qquad (x+k,y+j),\qquad (t,d+Ct).
$$
The first mysteries are $e$, $k$ and whether $C$ vanishes. The later reader owes $f,j$ and the same vanishing verdict. All letters and all four moves are free. The site $t$ can be any nonzero element of the field of the coefficients.

**Can the editor gain by mixing the files?** Inside a single review, `fits` records every possible first page with its letter, move and curvature. It can contain arbitrary correlations. Only the first reader's right to all sixteen combinations lets us first match the two new openings and then prescribe either curvature verdict. For a fixed pair of first pages we use [the seven-beat intersection](SevenReview.v) twice. At the binary visits set both later marks to zero. Use [the change of slope](ReviewSlope.v) to force one last collision.

[`printing_criterion`](../clients/Printing.v) says that success is equivalent to $r,y,d$ being constant within this review. Here $y$ is read modulo seven. Publishing those three entries is possible. [`printing_label`](../clients/Printing.v) constructs the binary label, [§30](../paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again) constructs the integer transport and [§24](../paper/start-at-the-other-end.md#24-cross-out-just-one-request) supplies the signal. For an attained finite review from a total computable method on these rational inputs, enumerate the inputs until the method prints it. This recovers the entries, provided review equality is decidable. An unattained string can send this search on forever. The Rocq client works with real sheets and real sites and asserts a relation between observations, with no real search procedure assumed.

**Keep any two answers open.** Try $s=x=r=y=d=0$. Suppose the extra bit in [the new edition](../paper/which-ten.md#may-i-promise-you-any-two-answers) is zero. With $e=0,k=0$, the sheet must be straight. With $e=0,k=1$, it must be curved. Each verdict and letter can still be paired with one another. The same is true for the other two choices of answers. [`printing_pairs` and `printing_read_ink`](../clients/Printing.v) check the three projections and the later recovery. The two later openings do all the work of recovering the verdict. Neither editor nor reader needs to predict a later move.

[`printing_separates`](../clients/Printing.v) gives the lower bound. Fix the two first openings and first moves to zero, and use $d=C$ equal to zero or one. The later site $-1$ masks this change. Any two such histories that share a successful review must have the same bit, residue and verdict. That gives $2\cdot7\cdot2=28$ distinct reviews even without a promise to the first reader. The [replay](../experiments/printing.py) checks all 378 pairs individually. There is no single seven-beat close shared by all these histories.

The independence of these three files is an input. The synthetic impulse attached to a movement has no obligation to agree with the analytic signal of the curve. Making that identification would spend a new mathematical hypothesis.

## reprint_close_necessary

[Statement and proof in Rocq](Reprint.v#L69) · [paper](../paper/which-ten.md#17-a-critic-and-the-next-opening)

Kit uses the first reader’s right to exchange the first letter. This makes either second opening attainable with the very same review. To read the first close, give the promised second reader the invented pair $(0,0)$.

## reprint_third_impossible

[Statement and proof in Rocq](Reprint.v#L89) · [paper](../paper/which-ten.md#17-a-critic-and-the-next-opening)

Try three copies of the first letter. After two copies we start again where we began. Even the original reader can submit the first marks to the promised third reader.

## reprint_fourth_impossible

[Statement and proof in Rocq](Reprint.v#L121) · [paper](../paper/which-ten.md#17-a-critic-and-the-next-opening)

Insert a stay before the last two letters of the reprint. The second closing mark is then the first one again. The proof uses an arbitrary rival guaranteed by the first contract.

## review_slope_all_sites

[Statement and proof in Rocq](ReviewSlope.v#L23) · [paper](../paper/start-at-the-other-end.md#23-the-editor-has-both-sheets)

At the collision site two different first changes produce the same later change on a straight and a curved sheet. The site must be permitted. The paper works over the rationals and the formal version over the reals, each with queries from the same field.

## review_slope_missing_site

[Statement and proof in Rocq](ReviewSlope.v#L87) · [paper](../paper/start-at-the-other-end.md#23-the-editor-has-both-sheets)

Mira’s exceptional review uses two straight and two curved possibilities. The two curved changes exchange the straight ones at the omitted site. The real construction uses classical equality. The rational replay decides all its comparisons exactly.

## review_slope_reflection

[Statement and proof in Rocq](ReviewSlope.v#L147) · [paper](../paper/start-at-the-other-end.md#23-the-editor-has-both-sheets)

With reflection the first change already decides whether curvature vanishes. At the centred strip even the new measurement is blind. On Stein’s curve the available interval for the first change still contains zero.

## seven_review_close

[Statement and proof in Rocq](SevenReview.v#L37) · [paper](../paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

Choose a common second opening in two translates of four beats. Then choose a common second close in two other translates. This makes any difference in the first closes visible to a reader who can always recover the second move.

## seven_review_gap

[Statement and proof in Rocq](SevenReview.v#L56) · [paper](../paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

Compare first moves $-1,0$. Insert a zero and exchange the first and third moves between histories. The second closes match, yet the fourth pair cannot separate the fourth moves.

## seven_review_recover

[Statement and proof in Rocq](SevenReview.v#L68) · [paper](../paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

A difference of consecutive closes gives one movement. A close followed by the next opening gives the difference of the two instrument origins. It works for every later pair.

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
From Dovetail Require Import Exclusions Anchors Transport.
Require Import Carry.
Check carry_collision.
Check carry_separation.
From Dovetail Require Import Exchange DigitOrder Both Retune Tuning.
Require Import Listen.
Check heard_turn.
Eval compute in (retune_movements (-2)%Z).
Eval compute in (phase_decode (1+2)%Z).
Require Import Album.
Check unmarked_duet.
Check before_the_moves.
Check recover_bass.
Eval compute in ((6-1+1+2) mod 7 - 2)%Z.
Require Import Printing.
Check printing_criterion.
Check printing_pairs.
Check printing_separates.
~~~

Run `./scripts/connections --use myfile.v` from the root. The script compiles in a temporary directory. The clients [ThreeVisits](../clients/ThreeVisits.v), [HalfStep](../clients/HalfStep.v), [Carry](../clients/Carry.v), [Listen](../clients/Listen.v), [Album](../clients/Album.v) and [Printing](../clients/Printing.v) are checked even without your file. The integer results are closed under the global context. The real results use the standard library's classical Dedekind reals. The audit reports dependent functional extensionality and `sig_forall_dec`. No experiment uses a decision procedure for equality of real numbers.

For Lean run `lake build Client.Connections`. [Import the operations](Connections.lean) or change [the offer and the requested measurement](../clients/Client/Connections.lean). Lean uses exact integer units. The two systems check separate proofs. We compare the operations by hand and on common examples. Neither kernel verifies the translation into the other or the English. The source of the local periods, the height law, the numerical bounds and the analytic gap equation remains visible in the [ledger](../CLAIMS.md).
