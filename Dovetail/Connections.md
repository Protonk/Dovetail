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

[Two pages to try](../paper/which-ten.md#what-if-one-critic-gets-all-three-files) · [Joint client](../clients/Printing.v) · [Exact controls](../experiments/test_printing.py)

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

## Seven more receipts

[Read the counts](../paper/which-ten.md#18-which-count-can-i-rub-out) · [Price an interval](../paper/start-at-the-other-end.md#28-what-can-one-interval-pay-for) · [Take over a desk](../paper/how-deep.md#34-can-i-leave-you-my-answer) · [First accounts and controls](../reports/zero-editor/seven.md)

All three readings fix the first 37 lines, conductor 234446, and the traces at 13, 17 and 19. At the desk the editor can keep any of the next seven lines. The seven Booleans in [SevenSlips](../clients/SevenSlips.v) mean presence in order from 38 through 44. Try keeping only 39. Then add 44.

~~~coq
From Stdlib Require Import List ZArith.
From Dovetail Require Import Receipts Observations.
Require Import SevenSlips.
Import ListNotations.
Open Scope Z_scope.
Eval compute in (count_reply (b_out false true false false false false false)).
Eval compute in (count_reply (b_out false true false false false false true)).
Check two_tests_needed.
Check hand_on_at_39.
Check no_two_at_39.
Check read_two_counts.
~~~

**What crosses the page?** [The two counts](../clients/SevenSlips.v#L226) have fixed difference three on either row. Learning either true count gives the singleton. If the new reader takes over just after 39, [the three slips](../clients/SevenSlips.v#L195) return exactly the same decision as all 98 inequalities for every choice of later receipts. [Two slips cannot do it](../clients/SevenSlips.v#L205). An answer at one cut and the ability to continue after it have different prices.

**Inputs to the proofs.** The [client](../clients/SevenSlips.v#L137) receives the two candidates from enumeration and the two allowances and seven charges for each of 98 inequalities. The [replay](../experiments/test_zero_seven.py) compares every entry with the computed integer. The analytic implication uses modularity and GRH. The [derivation and error bounds](../reports/zero-editor/arithmetic.md), actual point counts, synthesis of intervals and initial pruning remain outside Rocq. The ledger separates the two-curve example, where the count on the line itself is certified without GRH.

## population_shift

[Statement and proof in Rocq](Receipts.v#L8) · [Use on p.97](../paper/which-ten.md#18-which-count-can-i-rub-out)

For fixed primes, shifting two traces by the same amount preserves the difference of their point counts, and this is the only way to preserve it.

## population_pair

[Statement and proof in Rocq](Receipts.v#L14) · [Use on p.98](../paper/which-ten.md#how-much-did-the-thirty-seventh-line-say)

The trace pairs $(-4,-5)$ and $(-3,-4)$ at 5 and 7 give different counts at both primes. Both give three more points at 7.

## trade_entry

[Statement and proof in Rocq](Receipts.v#L22) · [Use on p.99](../paper/which-ten.md#will-you-give-me-the-factor-or-the-interval)

If two observations differ between the only two rows, retaining either value of the first determines the second. A test accepting just the first row selects the same row as its first value.

## split_count

[Statement and proof in Rocq](Receipts.v#L29) · [Use on p.100](../paper/which-ten.md#could-both-answers-belong-to-curves)

Equal total counts in two bins joined together and unequal counts in the first bin force unequal counts in the second.

## complementary_cost

[Statement and proof in Rocq](Receipts.v#L37) · [Use on p.27](../paper/start-at-the-other-end.md#26-can-i-make-the-signal-run-backwards)

At a real ordinate, multiplying a nonnegative weight by one plus or minus a number in $[-1,1]$ gives two nonnegative contributions. Their sum is twice the weight.

## omitted_masses

[Statement and proof in Rocq](Receipts.v#L42) · [Use on p.28](../paper/start-at-the-other-end.md#27-where-did-the-prime-go)

For totals $C+D-J$ and $C-D+J$, lower sums $P,M$ put $J$ in $[M-C+D,C+D-P]$. The width is the sum of the two totals less $P+M$.

## isolate_integer

[Statement and proof in Rocq](Receipts.v#L49) · [Use on p.31](../paper/start-at-the-other-end.md#30-can-i-ask-for-any-prime)

An interval of width less than the absolute step cannot contain two different integer multiples of a nonzero real step.

## strict_charge

[Statement and proof in Rocq](Receipts.v#L67) · [Use on p.29](../paper/start-at-the-other-end.md#28-what-can-one-interval-pay-for)

A new charge selects the first of two rows in one inequality exactly when it exceeds the second allowance and does not exceed the first. Equality with the second still admits it.

## spend_once

[Statement and proof in Rocq](Receipts.v#L72) · [Use on p.30](../paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies)

Nonnegative charges can be added in either order. Exceeding the allowance on a subset rules out every extension.

## money_left

[Statement and proof in Rocq](Receipts.v#L77) · [Use on p.30](../paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies)

Two separately affordable charges defeat the same allowance together exactly when either one exceeds the balance left by the other.

## split_bill

[Statement and proof in Rocq](Receipts.v#L82) · [Use on p.35](../paper/how-deep.md#34-can-i-leave-you-my-answer)

At allowance $6396526521$, each of $3548124247$ and $5744627519$ fits alone. Together they leave $-2896225245$.

## same_allowances

[Statement and proof in Rocq](Receipts.v#L88) · [Use on p.38](../paper/how-deep.md#37-when-is-it-safe-to-forget)

Equal remaining allowances for each candidate and test give identical lists after any common further charges.

## future_decoder

[Statement and proof in Rocq](Receipts.v#L100) · [Use on p.38](../paper/how-deep.md#37-when-is-it-safe-to-forget)

A single answer function works for each attained message exactly when histories sharing that message agree on every allowed continuation.

## later_choice

[Statement and proof in Rocq](Receipts.v#L114) · [Use on p.99](../paper/which-ten.md#will-you-give-me-the-factor-or-the-interval)

Two histories with the same present answer need different messages if one common later choice gives different answers.

## present_table

[Statement and proof in Rocq](Receipts.v#L121) · [Use on p.38](../paper/how-deep.md#37-when-is-it-safe-to-forget)

If every future answer depends only on the present answer and the new input, reporting the present answer suffices. Each attained present answer then has one table of future answers.

## three_suffice

[Statement and proof in Rocq](Receipts.v#L143) · [Use on p.37](../paper/how-deep.md#36-three-messages-while-the-desk-is-open)

For the rule $u\lor w\lor(v\land z)$, sending whether $u$ holds and, only if it fails, whether $v$ holds, suffices for every later $w,z$.

## three_required

[Statement and proof in Rocq](Receipts.v#L148) · [Use on p.37](../paper/how-deep.md#36-three-messages-while-the-desk-is-open)

For $u\lor w\lor(v\land z)$, early pairs $(0,0),(0,1),(1,0)$ must receive distinct messages. The two possible later pairs $(0,0),(0,1)$ already force this.

## seven_rule

[Statement and proof in Rocq](Receipts.v#L162) · [Use on p.36](../paper/how-deep.md#35-were-the-receipts-really-that-expensive)

A rule triggered by any of 38, 40, 41, 42, 43 or by the pair 39 and 44 fails to trigger on exactly three selections of these seven places.

## count_invert

[Statement and proof in Rocq](Observations.v#L8) · [Use on p.3](../paper/which-ten.md#what-does-the-l-series-count)

At a fixed good prime the trace determines the group order and conversely. Equal traces at two primes give orders differing by the difference of the primes.

## count_keep

[Statement and proof in Rocq](Observations.v#L14) · [Use on p.15](../paper/which-ten.md#4-two-groups-of-order-492)

Keeping the group order fixed forces a change of trace equal to the change of prime.

## prime_square

[Statement and proof in Rocq](Observations.v#L19) · [Use on p.6](../paper/start-at-the-other-end.md#5-make-the-signal-from-the-curve)

With a common trace $a$, moving from prime $p$ to $q$ changes the square-index coefficient $a^2-p$ by $p-q$ and the power trace $a^2-2p$ by $2(p-q)$.

## two_sheets

[Statement and proof in Rocq](Observations.v#L24) · [Use on p.3](../paper/how-deep.md#2-what-went-with-the-paper)

The second grid preserves the squared length of every displacement on the first. Its horizontal stops have exactly the coordinates $25t$ for integer $t$.

## paired_residues

[Statement and proof in Rocq](Observations.v#L34) · [Use on p.71](../paper/which-ten.md#i-kept-the-point-i-lost-the-addition)

Knowing $2i+j$ and $j$ modulo eight determines $i$ modulo four. Adding four to $i$ preserves both readings.

## nested_promises

[Statement and proof in Rocq](Observations.v#L43) · [Use on p.73](../paper/which-ten.md#how-many-promises-must-i-remember)

In a list of integer requirements, one residue modulo a multiple of every modulus suffices if its representative meets every requirement.

## protected_entries

[Statement and proof in Rocq](Observations.v#L54) · [Use on p.24](../paper/which-ten.md#what-would-one-failed-lift-tell-us)

If eight protected entries must remain, an image promised to have size four or sixteen has size sixteen.

## endpoint_sign

[Statement and proof in Rocq](Observations.v#L58) · [Use on p.36](../paper/which-ten.md#what-did-the-discriminant-forget)

Two signs with product $+1$ determine each other even if neither sign is fixed in advance.

## move_pair

[Statement and proof in Rocq](Observations.v#L62) · [Use on p.33](../paper/which-ten.md#where-does-the-minus-sign-come-from)

If the secret labels are bits, changing both by the same bit preserves their sum modulo two and changing just one reverses it.

## doubled_residue

[Statement and proof in Rocq](Observations.v#L68) · [Use on p.56](../paper/which-ten.md#what-if-we-have-to-keep-47-fixed)

If twice each of two residues agrees modulo eight, the residues coincide or differ by four. Both cases occur.

## isolate_by_tests

[Statement and proof in Rocq](Observations.v#L86) · [Use on p.19](../paper/which-ten.md#can-a-finite-set-of-primes-see-the-whole-rank)

A list isolates a specified admissible candidate exactly when every rival fails some retained test, for a finite list with decidable tests and candidate equality.

## essential_test

[Statement and proof in Rocq](Observations.v#L109) · [Use on p.40](../paper/which-ten.md#can-we-strike-out-a-prime)

If a rival fails just one test, any selection isolating the target must retain that test.

## keep_candidates

[Statement and proof in Rocq](Observations.v#L123) · [Use on p.15](../paper/how-deep.md#14-keep-the-date)

For tests applied separately to each candidate, remembering the full surviving set preserves every later intersection.

## no_common_lift

[Statement and proof in Rocq](Observations.v#L130) · [Use on p.45](../paper/which-ten.md#which-difference-reaches-16)

A common reply cannot determine an entry if two different entries give it. Even a continuation of each entry cannot be chosen from that reply if the continuation must project back to it.

## sandwiched

[Statement and proof in Rocq](Observations.v#L137) · [Use on p.57](../paper/which-ten.md#what-permits-us-to-stop)

Once the witnessed and permitted sets agree, any intermediate set of answers agrees with both.

## equal_changes

[Statement and proof in Rocq](Observations.v#L147) · [Use on p.3](../paper/start-at-the-other-end.md#2-use-the-three-weights-again)

Adding the same amount to two readings preserves their difference. Every pair with the same difference arises this way.

## slope_site

[Statement and proof in Rocq](Observations.v#L152) · [Use on p.9](../paper/start-at-the-other-end.md#8-move-the-meeting-place)

For a gap $tx$ at site $x$, knowing it at one nonzero site determines $t$. At zero all slopes agree.

## meeting_site

[Statement and proof in Rocq](Observations.v#L157) · [Use on p.95](../paper/which-ten.md#what-if-one-critic-gets-all-three-files)

A straight and a curved change $d$ and $d'+Ct$ with $d\ne d'$ and $C\ne0$ meet at a nonzero request.

## scale_area

[Statement and proof in Rocq](Observations.v#L165) · [Use on p.13](../paper/how-deep.md#12-what-else-comes-in-pairs)

Multiplying a proposed generator by four multiplies the two-by-two Gram determinant by sixteen, which can exactly replace a missing factor of sixteen.

## period_rival

[Statement and proof in Rocq](Observations.v#L171) · [Use on p.1](../paper/start-at-the-other-end.md#start-at-the-other-end)

A common period permits two distinct steps with identical records at every visit. With steps 1 and $1+m$ for period $m>0$, even their squares differ.

## flip_two

[Statement and proof in Rocq](Observations.v#L177) · [Use on p.68](../paper/which-ten.md#which-movements-are-forbidden)

Knowing three bits whose sum modulo two is fixed, one can flip any two together and preserve the sum. Flipping all three reverses it.

## grid_marks

[Statement and proof in Rocq](Observations.v#L186) · [Use on p.5](../paper/how-deep.md#4-let-a-prime-tell-the-sheets-apart)

A displacement on the second grid determines both counts. Modulo five, mapping the east and north steps to 2 and 1 kills both arrows, while 3 and 1 returns 3 and 1.

## common_line

[Statement and proof in Rocq](Observations.v#L193) · [Use on p.11](../paper/how-deep.md#10-four-receipts)

For two marks $3i+j$ and $2i+j$ modulo five, vanishing of both forces each coefficient to vanish modulo five.

## shared_offset

[Statement and proof in Rocq](Observations.v#L198) · [Use on p.31](../paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

If the same number is added to two readings modulo seven, their difference still determines the signed move in $[-2,1]$. Independent changes need not preserve it.

## opposite_step

[Statement and proof in Rocq](Observations.v#L204) · [Use on p.49](../paper/which-ten.md#keep-one-ordinate)

If two residues are opposite both before and after the same step, twice the step is zero modulo the period.

## common_bit

[Statement and proof in Rocq](Observations.v#L209) · [Use on p.54](../paper/which-ten.md#who-moves-first)

A shared bit can be removed from a sum modulo two by adding it once more. If the changes are independent, the same sum allows either first bit.

## four_in_two

[Statement and proof in Rocq](Observations.v#L217) · [Use on p.64](../paper/which-ten.md#what-else-will-fit-in-one-bit)

If two possible authors can each give either answer with the same visible record, one further bit cannot identify both the author and the answer.

## masked_bit

[Statement and proof in Rocq](Observations.v#L229) · [Use on p.96](../paper/which-ten.md#may-i-promise-you-any-two-answers)

Given the sum modulo two of three bits, knowing the last two recovers the first. If either added bit is free, both original bits fit.

## clock_pair

[Statement and proof in Rocq](Observations.v#L239) · [Use on p.7](../paper/which-ten.md#from-signs-back-to-points)

Two positions modulo 18 and 20 can come from one integer exactly when their parities agree.

## pair_label

[Statement and proof in Rocq](Observations.v#L248) · [Use on p.29](../paper/which-ten.md#which-of-the-four-moves)

If the entries for a mark are exactly two specified choices, a bit that differs on them resolves the entry.

## two_coordinates

[Statement and proof in Rocq](Observations.v#L259) · [Use on p.34](../paper/which-ten.md#what-does-19-decide)

For a linear reading $x_2y_3+x_3y_2$ modulo two, agreement against both coordinate vectors is equivalent to agreement against every pair.

## unit_probe

[Statement and proof in Rocq](Observations.v#L270) · [Use on p.14](../paper/start-at-the-other-end.md#13-put-the-third-page-of-steins-curve-away)

For an even fifth gap $K+Cx^2/2$ the difference from the value at zero vanishes at $x=1$ exactly when $C=0$. At $x=0$ every $C$ gives the same value.

## coarse_enough

[Statement and proof in Rocq](Observations.v#L275) · [Use on p.17](../paper/how-deep.md#16-which-class-went-missing)

All pairs of bits and just those ending in zero give identical first coordinates. A request ending in one separates the two sets.

## force_both

[Statement and proof in Rocq](Receipts.v#L176) · [Use on p.30](../paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies) · [The two indispensable tests](../clients/SevenSlips.v)

If two trials are each rejected by just one test and those tests differ, every selection preserving both rejections must keep both tests. The client uses the single receipts 38 and 42. The indices of their only rejecting tests are 81 and 26, counting minus tests before plus tests. It also checks the choice of these two tests on all 128 continuations.

## clock_halves

[Statement and proof in Rocq](TwoReadings.v#L9) · [Use on p.101](../paper/which-ten.md#19-can-these-two-answers-come-from-one-pair)

The sum and difference of two integers are exactly the pairs of readings compatible on clocks of lengths 18 and 20. Each compatible pair has unique halves.

## minor_pair

[Statement and proof in Rocq](TwoReadings.v#L19) · [Use on p.101](../paper/which-ten.md#19-can-these-two-answers-come-from-one-pair)

A nonzero two-row minor rules out every nontrivial integer relation. Passing from two columns to their sum and difference multiplies that minor by $-2$.

## third_lattice

[Statement and proof in Rocq](TwoReadings.v#L34) · [Use on p.102](../paper/which-ten.md#was-the-point-in-my-list)

The four displayed old rows span precisely the integer vectors satisfying $3\mid(i-j-k+l)$.

## third_hidden

[Statement and proof in Rocq](TwoReadings.v#L46) · [Use on p.102](../paper/which-ten.md#was-the-point-in-my-list)

In the two cases $(1,\pm1,0,0)$ the second coordinates have the same parity. No function of that parity can tell which sign occurred.

## gap_three

[Statement and proof in Rocq](TwoReadings.v#L57) · [Use on p.32](../paper/start-at-the-other-end.md#31-which-difference-did-you-keep)

For $K+xt^2$ the readings at $-1,1$ agree. The second difference is twice the change from zero to one. That change vanishes exactly for $x=0$.

## twice_price

[Statement and proof in Rocq](TwoReadings.v#L74) · [Use on p.32](../paper/start-at-the-other-end.md#31-which-difference-did-you-keep)

If $b=2x$, the comparison $A\le C|x|$ holds exactly when $2A\le C|b|$, including equality and either sign.

## nearest_midpoint

[Statement and proof in Rocq](TwoReadings.v#L79) · [Use on p.34](../paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests)

For $a<b$ the left endpoint is at least as close to $u$ as the right exactly when $2u\le a+b$.

## ruler_change

[Statement and proof in Rocq](TwoReadings.v#L87) · [Use on p.39](../paper/how-deep.md#38-did-i-use-the-right-ruler)

Taking the sum and difference and doubling the form together have exactly the effect on the Gram determinant of multiplying one original generator by four.

## one_change

[Statement and proof in Rocq](TwoReadings.v#L92) · [Use on p.39](../paper/how-deep.md#38-did-i-use-the-right-ruler)

The old ruler on the new pair gives the very same squared area as the new ruler on the old pair.

## area_price

[Statement and proof in Rocq](TwoReadings.v#L97) · [Use on p.39](../paper/how-deep.md#38-did-i-use-the-right-ruler)

For nonnegative areas with $B^2=16A^2$, the test $2A\le y$ is equivalent to $B\le2y$.

## winner_size

[Statement and proof in Rocq](TwoReadings.v#L102) · [Use on p.42](../paper/how-deep.md#what-if-the-next-arrow-is-very-long)

If a different abscissa of denominator $v$ can tie or beat zero at distance $t$ from the origin, $1/v\le2t$. For $t<1/(2M)$ this forces $v>M$.

## shear_keeps

[Statement and proof in Rocq](TwoReadings.v#L118) · [Use on p.42](../paper/how-deep.md#what-if-the-next-arrow-is-very-long)

Adding any multiple of the first vector to the second leaves the Gram determinant unchanged.

## halves_mod

[Statement and proof in Rocq](TwoReadings.v#L125) · [Use on p.101](../paper/which-ten.md#19-can-these-two-answers-come-from-one-pair)

The two replies modulo eight determine both halves modulo four. Adding four to both halves preserves both replies modulo eight.

## same_comparison

[Statement and proof in Rocq](TwoReadings.v#L164) · [Use on p.32](../paper/start-at-the-other-end.md#31-which-difference-did-you-keep)

Doubling one reading and quadrupling another permits a change of coefficients multiplying the whole comparison by four. The sign and the equality case survive.

## any_difference

[Statement and proof in Rocq](TwoReadings.v#L173) · [Use on p.103](../paper/which-ten.md#which-marks-can-the-clerk-rub-out)

The reports $s=p+q$ and $t=p-(n-1)q$ come from integer slips exactly when $n$ divides $s-t$.

## cyclic_reading

[Statement and proof in Rocq](TwoReadings.v#L182) · [Use on p.103](../paper/which-ten.md#which-marks-can-the-clerk-rub-out)

There is an integer $k$ with $n\mid(s-r-mk)$ exactly when $\gcd(m,n)\mid(s-r)$.

## column_change

[Statement and proof in Rocq](TwoReadings.v#L195) · [Use on p.40](../paper/how-deep.md#what-bills-can-i-bring-back)

On two rows, replacing the second column $Q$ by $S-nQ$ multiplies the signed determinant by $-n$.

## fixed_first

[Statement and proof in Rocq](TwoReadings.v#L200) · [Use on p.40](../paper/how-deep.md#what-bills-can-i-bring-back)

Fix $S$ and $n\ne0$. If the bill for $S-nQ$ is a prescribed change of the bill for $Q$, a matching integer column passes any test exactly when some changed bill passes it.

## diagonal_bills

[Statement and proof in Rocq](TwoReadings.v#L219) · [Use on p.40](../paper/how-deep.md#what-bills-can-i-bring-back)

Given the diagonal area law, a matching pair of integer columns passes a test on its area exactly when some pair passes that test on twice its area.

## shared_stride

[Statement and proof in Rocq](TwoReadings.v#L242) · [Use on p.33](../paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips)

With nonzero strides of equal magnitude, comparing the two second differences at rate $C$ gives exactly the comparison of the leading coefficients $A$ and $C|x|$.

## stride_ratio

[Statement and proof in Rocq](TwoReadings.v#L257) · [Use on p.33](../paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips)

For nonzero strides $h,k$ the gap and bill differences $b,d$ give $A\le C|x|$ exactly when $h^2d\le Ck^2|b|$.

## reduced_receipt

[Statement and proof in Rocq](TwoReadings.v#L271) · [Use on p.41](../paper/how-deep.md#bring-the-receipt)

Suppose reduced squared lengths satisfy $0<L<a\le b$ and $2|c|\le a$. If $z<3LM$ and $z<4(ab-c^2)$ whenever $b<M$, then $z<4(ab-c^2)$ without the cut.

## same_diary

[Statement and proof in Rocq](Lantern.v#L14) · [Use on p.1](../paper/lift-the-string.md#may-i-lift-the-string)

If every permitted request has the same answer on two sheets, any rule choosing the next request from the diary gives identical diaries for any finite number of visits.

## unfolded_strip

[Statement and proof in Rocq](Lantern.v#L23) · [Use on p.2](../paper/lift-the-string.md#1-how-big-was-the-second-cylinder)

If the base has half-length $s$ and the rise and inset are $h,a$, the squared side $s^2+h^2+a^2$ leaves exactly $h^2+a^2$ for the squared altitude after unfolding.

## signed_steps

[Statement and proof in Rocq](Lantern.v#L30) · [Use on p.3](../paper/lift-the-string.md#2-the-courier-brings-two-arrows)

The signed sum $(0,8)$ and difference $(-6,0)$ force the two columns $(-3,4),(3,4)$. Two zero columns give the same reports modulo two.

## gram_remainder

[Statement and proof in Rocq](Lantern.v#L43) · [Use on p.4](../paper/lift-the-string.md#3-six-from-three-marks)

For Gram entries $p,c,q$ the excess of the proposed discrepancy over $t(p-2c+q)$ is $t(1+t)(p-q)$. At a positive fraction the proposed identity holds exactly when $p=q$.

## one_lift

[Statement and proof in Rocq](Lantern.v#L55) · [Use on p.4](../paper/lift-the-string.md#3-six-from-three-marks)

For equal squared lengths $p$ and squared final chord $D$, the squared chord at fraction $t$ is $(1-t)^2p+tD$.

## hinge_message

[Statement and proof in Rocq](Lantern.v#L60) · [Use on p.4](../paper/lift-the-string.md#3-six-from-three-marks)

For the mirrored steps the discrepancy at every fraction is $t$ times the square of the second difference of $r,r-a,r$.

## price_of_rise

[Statement and proof in Rocq](Lantern.v#L65) · [Use on p.5](../paper/lift-the-string.md#4-who-put-eight-on-the-bill)

When $a>0$, both $2ah\le Ca$ and $8ah\le 2C(2a)$ say precisely $2h\le C$.

## nine_units

[Statement and proof in Rocq](Lantern.v#L70) · [Use on p.6](../paper/lift-the-string.md#5-date-the-last-agreement)

For $0\le t\le1$ the two squared chords agree exactly at zero. The folded chord always reaches with nine units, the rolled one exactly through $5t=4$.

## no_first_mark

[Statement and proof in Rocq](Lantern.v#L76) · [Use on p.6](../paper/lift-the-string.md#5-date-the-last-agreement)

Whenever a mark is strictly after a cut, there is an earlier mark still strictly after that cut.

## string_window

[Statement and proof in Rocq](Lantern.v#L80) · [Use on p.7](../paper/lift-the-string.md#6-what-did-the-host-give-away)

For two distances $d\le D$ a slack string gives different answers exactly for lengths in $[d,D)$.

## semicircle_reading

[Statement and proof in Rocq](Lantern.v#L91) · [Use on p.8](../paper/lift-the-string.md#7-a-visitor-with-a-semicircle)

On a semicircle of unit diameter, $v>0$ and $(uv)^2=v(1-v)$ are equivalent to the positive solution of $(1+u^2)v=1$.

## retained_fraction

[Statement and proof in Rocq](Lantern.v#L104) · [Use on p.8](../paper/lift-the-string.md#7-a-visitor-with-a-semicircle)

With $a=uh$ and $(1+u^2)v=1$, multiplying $a^2+h^2$ by $v$ gives $h^2$. The same fraction works for any number of strips.

## slant_accumulates

[Statement and proof in Rocq](Lantern.v#L115) · [Use on p.9](../paper/lift-the-string.md#8-how-small-were-the-triangles)

The excess of the squared developed height over the squared axial height is $(ma)^2$ for $m$ identical strips of inset $a$.

## mesh_ticket

[Statement and proof in Rocq](Lantern.v#L120) · [Use on p.10](../paper/lift-the-string.md#9-which-limit-have-i-bought)

If $0\le e\le1$, $1-e\le p\le1$, $z\ge0$, $z^2=1+w^2$ and $w^2\le 2e+e^2$, both $z$ and $pz$ are within $e$ of one.

## two_schedules

[Statement and proof in Rocq](Lantern.v#L129) · [Use on p.11](../paper/lift-the-string.md#10-keep-every-old-pin)

A squared length of $64+w^2$ is at most $81$ for $0\le w\le10/3$ and exceeds $81$ for $w\ge6$.

## alternating_strips

[Statement and proof in Rocq](Lantern.v#L134) · [Use on p.14](../paper/lift-the-string.md#13-the-folded-letter)

For positive counts $n,m$, doubling both halves the ratio $m/n^2$. Doubling the first and multiplying the second by eight then restores that ratio.

## writing_clearance

[Statement and proof in Rocq](Lantern.v#L139) · [Use on p.12](../paper/lift-the-string.md#11-send-me-a-word)

For $0\le r\le1$ the rescaled clearance $16+r$ lies above every $u^2$ with $0\le3u\le10$ and below every $u^2$ with $u\ge6$.

## last_pulse

[Statement and proof in Rocq](Lantern.v#L151) · [Use on p.13](../paper/lift-the-string.md#12-i-promise-a-last-agreement)

Give agreement at visit one and at $k+2$ for each event at $k$. One is the last agreement exactly when no event occurs. A unique event at $k$ gives last agreement $k+2$.

## cantor_diagonal

[Statement and proof in Rocq](StringCuts.v#L138) · [Use on p.21](../paper/lift-the-string.md#how-close-can-i-get-to-the-last-date)

The diary made by reversing letter $i$ in entry $i$ of a list misses that entry in saved length by at least $14\,16^{-i}$, numbering from one.

## run_length

[Statement and proof in Rocq](StringCuts.v#L295) · [Use on p.15](../paper/lift-the-string.md#14-keep-the-pieces)

A run of ones from visit $a+1$ through $z$ saves exactly $s_a-s_z$, where $s_n=8+16^{-n}$.

## even_slip

[Statement and proof in Rocq](Commission.v#L23) · [Use on p.104](../paper/which-ten.md#20-bring-me-the-point)

Two bits $i,j$ have an even sum precisely when they agree.

## slip_band

[Statement and proof in Rocq](Commission.v#L28) · [Use on p.105](../paper/which-ten.md#where-can-i-put-the-pin)

With attained extremes $l,h$, a quotation $x$ meets error $c$ exactly when $h-c\le x\le l+c$.

## slip_distance

[Statement and proof in Rocq](Commission.v#L38) · [Use on p.105](../paper/which-ten.md#where-can-i-put-the-pin)

Twice the required allowance for $x$ is the span $h-l$ plus the displacement $|2x-l-h|$, when both extremes are attained.

## keep_slip

[Statement and proof in Rocq](Commission.v#L46) · [Use on p.106](../paper/which-ten.md#which-envelope-will-you-open-first)

If the quoted slip survives a restriction, its former allowance still suffices.

## site_receipt

[Statement and proof in Rocq](Commission.v#L51) · [Use on p.35](../paper/start-at-the-other-end.md#32-a-spare-ruler-in-the-drawer)

At centre one, the contrast of $1+(7-e)t^2+et^2$ is $56r$ for every radius $r$.

## unsigned_gauge

[Statement and proof in Rocq](Commission.v#L56) · [Use on p.36](../paper/start-at-the-other-end.md#how-far-from-the-half-mark)

For $x=14-2e$, the unsigned reading $|2e-1|=1$ permits exactly $x=12$ and $x=14$.

## lost_slip

[Statement and proof in Rocq](Commission.v#L61) · [Use on p.36](../paper/start-at-the-other-end.md#how-far-from-the-half-mark)

After an affordable opening, refusal with new attained extremes $l,h$ is equivalent to excluding every survivor from $[h-c,l+c]$.

## order_charge

[Statement and proof in Rocq](Commission.v#L75) · [Use on p.43](../paper/how-deep.md#39-the-clerk-brings-back-my-slip)

The three readings $16,144,400$ require $256$ with a slip. Removing $144$ raises the requirement to $384$.

## opening_charge

[Statement and proof in Rocq](Commission.v#L93) · [Use on p.45](../paper/how-deep.md#the-purse-must-last-all-week)

With orders $16$ and $900$ still possible, a slip at most $400$ or at least $484$ needs at least $468$.

## first_delivery

[Statement and proof in Rocq](Commission.v#L118) · [Use on p.45](../paper/how-deep.md#the-purse-must-last-all-week)

A nonempty file admits a funded order exactly when the opening is funded and some first receipt leaves a funded order for the rest.

## earliest_cut

[Statement and proof in Rocq](Commission.v#L151) · [Use on p.16](../paper/lift-the-string.md#which-piece-did-i-lose)

If the remaining totals have attained extremes $0,u$ and a piece $a\ge0$ can be included or omitted independently, allowance $a$ suffices exactly when $u\le a$.

## two_pile_price

[Statement and proof in Rocq](Commission.v#L163) · [Use on p.17](../paper/lift-the-string.md#did-the-run-end-here)

For a free piece $a$ at least as long as the remaining range $[0,u]$ with both ends available, the least allowance with a slip is $a$.

## two_estimates

[Statement and proof in Rocq](Commission.v#L177) · [Use on p.16](../paper/lift-the-string.md#which-piece-did-i-lose)

For every finite prefix with remaining length $W$, the optimal errors are $W/2$ for a number and $15W/16$ for a compatible diary.

## last_cut

[Statement and proof in Rocq](Commission.v#L191) · [Use on p.21](../paper/lift-the-string.md#how-close-can-i-get-to-the-last-date)

With a one at visit one, the total is $15/16$ exactly when every later reply is zero.

## gauge_window

[Statement and proof in Rocq](Commission.v#L214) · [Use on p.37](../paper/start-at-the-other-end.md#would-a-third-contrast-help)

For prices $1,2,1,0$ at opening, distance alone, side alone and both, an allowance of $2c$ pays for all stages except distance alone exactly when $1\le2c<2$.

## order_window

[Statement and proof in Rocq](Commission.v#L219) · [Use on p.44](../paper/how-deep.md#in-which-order-shall-i-send-them)

For prices $256,384,128,0$ at opening, A alone, B alone and both, the required two delivery patterns hold exactly for $2\le3c$ and $c<1$ at allowance $384c$.

## run_share

[Statement and proof in Rocq](Commission.v#L224) · [Use on p.18](../paper/lift-the-string.md#one-less-than-what)

If $W=nu$ with $u>0$, the block $W-u$ covers its tail $u$ exactly when $n\ge2$. Its share is then $(n-1)/n$.

## allowance_depth

[Statement and proof in Rocq](Commission.v#L232) · [Use on p.105](../paper/which-ten.md#where-can-i-put-the-pin)

For $l\le x\le h$, the distance to the nearer end plus the worst error against the two ends is exactly $h-l$.

## marked_separation

[Statement and proof in Rocq](RunMarks.v#L40) · [Use on p.19](../paper/lift-the-string.md#who-kept-the-ruler)

On a finite schedule with positive last reserve $u$ and each reserve at least twice the next, different pairs of marks give absolute lengths at least $u$ apart.

## marked_precision

[Statement and proof in Rocq](RunMarks.v#L58) · [Use on p.38](../paper/start-at-the-other-end.md#what-if-the-attendant-moves-the-zero)

On the same positive schedule through visit $N$, with each reserve at least twice the next, a reading within $e$ of two lengths identifies the same endpoints if $2e$ is below the last reserve.

## origin_factor

[Statement and proof in Rocq](RunMarks.v#L81) · [Use on p.107](../paper/which-ten.md#can-i-put-back-the-names)

For a block of $d$ visits the integers $9\cdot16^d$ at start zero and $16^d$ at positive starts are distinguished exactly by divisibility by three.

## first_row

[Statement and proof in Rocq](RunMarks.v#L94) · [Use on p.20](../paper/lift-the-string.md#one-change-on-the-first-visit)

In any file of blocks using these denominators, $9\cdot16^d$ occurs exactly when the file includes the block starting at zero of duration $d$.

## postmark_price

[Statement and proof in Rocq](RunMarks.v#L139) · [Use on p.46](../paper/how-deep.md#how-much-for-a-postmark)

The two lists of nine marks give equal bags of all 36 distances and equal sorted runs for each envelope. Their least errors using a mark are 10 and 9.

## matched_blocks

[Statement and proof in Rocq](RunMarks.v#L174) · [Use on p.47](../paper/how-deep.md#turn-over-one-factor)

For all positive integers $a,b$ the two lists of nine marks in the family have the same 36 distances, counting repetitions.

## priced_runs

[Statement and proof in Rocq](RunMarks.v#L232) · [Use on p.47](../paper/how-deep.md#turn-over-one-factor)

The separate run inventories agree precisely for $b=2a$. The two least marked errors for positive $a,b$ are $6a+2b$ and $5a+2b$.

## turnpike_file_exhaustive

[Statement and proof in Rocq](TurnpikeFile.v#L167) · [Use on p.109](../paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer)

Among seven strictly increasing interior marks from 1 through 16, the file of 36 distances with endpoints 0 and 17 admits precisely the four stated rulers, counting reflections.

## turnpike_file_prices

[Statement and proof in Rocq](TurnpikeFile.v#L183) · [Use on p.108](../paper/which-ten.md#21-shall-i-send-nine)

The four rulers have least marked costs 10, 9, 9 and 10 respectively.

## turnpike_label_addition

[Statement and proof in Rocq](TurnpikeNoise.v#L18) · [Use on p.40](../paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill)

If three true lengths add and each is within $e$ of an integer label, the labels also add whenever $3e<1$.

## turnpike_grid_price

[Statement and proof in Rocq](TurnpikeNoise.v#L90) · [Use on p.40](../paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill)

If every corresponding marked distance differs by at most $e$, the two attained optimal marked prices differ by at most $e$.

## turnpike_estimated_equality

[Statement and proof in Rocq](TurnpikeNoise.v#L116) · [Use on p.39](../paper/start-at-the-other-end.md#33-which-way-did-the-pencil-slip)

If three real estimates are each within $e$ of their respective integers, their signed addition residual has absolute value at most $3e$ exactly when those integers add, provided $6e<1$.

## turnpike_four_strips

[Statement and proof in Rocq](TurnpikeStrips.v#L48) · [Use on p.48](../paper/how-deep.md#40-how-long-a-strip-shall-i-buy)

All four specified nine-mark rulers have the same complete strip reports through length four, including overlapping strips and allowing each strip to reverse independently. Two have marked cost 10 and two have marked cost 9.

## turnpike_five_strips

[Statement and proof in Rocq](TurnpikeStrips.v#L55) · [Use on p.48](../paper/how-deep.md#40-how-long-a-strip-shall-i-buy)

On those same four rulers, the palindrome 11011 at length five occurs once for both cost-10 rulers and never for either cost-9 ruler. The palindrome 01010 occurs twice for the former and once for the latter. The full reports through five agree for each reflection pair.

## turnpike_bill

[Statement and proof in Rocq](TurnpikeStrips.v#L84) · [Use on p.50](../paper/how-deep.md#a-million-empty-places)

On a nonempty file, a bill agrees for every pair giving the same report exactly when every received report has one possible bill.

## turnpike_ends

[Statement and proof in Rocq](TurnpikeEnds.v#L42) · [Use on p.49](../paper/how-deep.md#what-else-could-be-in-the-drawer)

For two natural-valued symmetric strip profiles satisfying the extension identities with their respective inward-end profiles, given equal empty and singleton counts, equality through length $k$ is equivalent to equality on strips of length two through $k$ with both ends equal to one and on all inward-end counts of length below $k$.

## turnpike_cut

[Statement and proof in Rocq](TurnpikeJoin.v#L23) · [Use on p.49](../paper/how-deep.md#what-else-could-be-in-the-drawer)

For every increasing seven-mark interior realizing the 36 slips between 0 and 17, if an attained price is within $e$ of its grid price and $2e<1$, that price is below $19/2$ exactly when the grid has no 11011.

## turnpike_diaries

[Statement and proof in Rocq](TurnpikeDiary.v#L33) · [Use on p.22](../paper/lift-the-string.md#15-may-i-cut-up-the-diary)

On the four normalized distance-file realizations, keeping the separate sorted left and right run inventories leaves precisely A and B, whose words are 10010111110011000 and 10011111001101000.

## turnpike_permissions

[Statement and proof in Rocq](TurnpikeDiary.v#L76) · [Use on p.23](../paper/lift-the-string.md#what-was-on-the-back-of-my-hint)

For the two surviving diaries, the complete overlapping strip reports first distinguish at allowances 4 with neither permission, 5 with reversal only, 6 with exchange of envelope names only, and 6 with both permissions.

## turnpike_changes

[Statement and proof in Rocq](TurnpikeChanges.v#L106) · [Use on p.23](../paper/lift-the-string.md#what-was-on-the-back-of-my-hint)

For two binary strips of equal length, their adjacent-change words agree up to reversal exactly when the strips agree up to reversal and bitwise complementation.

## turnpike_stretch

[Statement and proof in Rocq](TurnpikeChanges.v#L118) · [Use on p.24](../paper/lift-the-string.md#one-more-letter-than-changes)

For $k$ consecutive blocks of $a$ letters with $k$ at least two and $a$ positive, a strip touching both outside blocks needs at least $(k-2)a+2$ letters. Equality forces the last letter of the first and the first of the last as endpoints.

## sr_zero

[Statement and proof in Rocq](StepResponse.v#L44) · [Use on p.41](../paper/start-at-the-other-end.md#34-read-the-weights-from-the-right)

For every finite signed row of total weight zero, the reading equals the sum of successive increments times suffix weights. Any starting level gives the same result.

## sr_sharp

[Statement and proof in Rocq](StepResponse.v#L85) · [Use on p.42](../paper/start-at-the-other-end.md#how-many-signals-must-i-try)

An absolute bound holds on every nondecreasing input between zero and one exactly when it holds on every unit step, for any fixed finite row of real weights.

## cut_receipts

[Statement and proof in Rocq](CutWager.v#L8) · [Use on p.111](../paper/which-ten.md#how-much-did-he-put-under-the-cover)

With first rise 58 and the other three from the bag 5, 25, 35, zero signed error leaves precisely the orders 35, 25, 5 and 25, 5, 35.

## cut_winners

[Statement and proof in Rocq](CutWager.v#L15) · [Use on p.111](../paper/which-ten.md#how-much-did-he-put-under-the-cover)

For the two surviving orders, the largest absolute charges in sixteenths are respectively 385 at the second cut and 290 at the first. The unit charges have their unique largest magnitude at the second.

## cut_late

[Statement and proof in Rocq](CutWager.v#L24) · [Use on p.111](../paper/which-ten.md#how-much-did-he-put-under-the-cover)

The two possible readings at one are 83 and 93. A common estimate with absolute error at most $e$ exists exactly for $e$ at least five.

## cut_three

[Statement and proof in Rocq](CutWager.v#L38) · [Use on p.42](../paper/start-at-the-other-end.md#how-many-signals-must-i-try)

With three nonzero charges summing to zero, if the first two have the same sign, the third has strictly greater magnitude than either.

## cut_one_site

[Statement and proof in Rocq](CutWager.v#L44) · [Use on p.112](../paper/which-ten.md#could-he-send-me-every-coefficient)

If a reading uses weight $w$ at a site which can change by one, with everything else fixed, the two outputs are separated by $|w|$. A common numerical estimate costs exactly $|w|/2$ in worst absolute error.

## cut_average

[Statement and proof in Rocq](CutWager.v#L54) · [Use on p.43](../paper/start-at-the-other-end.md#leave-the-jump-where-it-is)

A finite weighted average of readings between zero and one stays in that interval when its weights are nonnegative and sum to one.

## cut_cubic

[Statement and proof in Rocq](CutWager.v#L69) · [Use on p.110](../paper/which-ten.md#22-did-the-worst-cut-do-it)

On the sites 0, 1, 2, 3 the weights 5, 15, minus 5 and 1 reproduce sixteen times the value at one half of any polynomial of degree at most three.

## cut_fold

[Statement and proof in Rocq](CutScale.v#L7) · [Use on p.51](../paper/how-deep.md#41-how-far-apart-can-the-two-cuts-be)

With $s=1-2x^2$, the denominator $27-25s$ is twice $1+25x^2$. The folded function takes the same value as the original.

## cut_rates

[Statement and proof in Rocq](CutScale.v#L24) · [Use on p.52](../paper/how-deep.md#which-unit-costs-the-most)

For a positive strictly decreasing sequence $r$ starting at one, start $v$ at one and replace it at each step by twice the new $r$ minus the previous $v$. At every positive index, $2r-1$ bounds $v$ below and $|v|<1$.

## cut_away

[Statement and proof in Rocq](CutScale.v#L69) · [Use on p.53](../paper/how-deep.md#give-me-a-number-of-places)

For half-degree $m$ at least $64h^2$ with $h$ at least one, a normalized response at $2h$ of at least $7/8$ in magnitude gives a larger Runge charge there than at any index from zero through $h$ with response of magnitude at most one.

## cut_remainder

[Statement and proof in Rocq](CutScale.v#L117) · [Use on p.54](../paper/how-deep.md#how-much-did-the-fold-change-the-count)

In the recurrence $v_i=2p_i d_i-v_{i-1}$ with $2p_i=t_i+t_{i-1}$, each step adds at most $t_{i-1}(d_i-d_{i-1})$ to the absolute discrepancy from $t_i d_i$ when $t_{i-1}$ is nonnegative and $d$ increases.

## cut_peak

[Statement and proof in Rocq](CutScale.v#L127) · [Use on p.55](../paper/how-deep.md#farther-by-count-nearer-by-distance)

If two scores at every trial are within $e$ of their respective comparison values, a winner can trail the better comparison value by at most $2e$.

## cut_after

[Statement and proof in Rocq](CutScale.v#L132) · [Use on p.53](../paper/how-deep.md#give-me-a-number-of-places)

For $m$ at least nine, a normalized magnitude $b$ at the first neighbouring cut with $(m+1)b$ at least $m-1$ satisfies $3m^2 b>m^2+100$. Thus its charge beats the centre when their rises have ratio $3m^2/(m^2+100)$.

## cut_diaries

[Statement and proof in Rocq](CutString.v#L21) · [Use on p.26](../paper/lift-the-string.md#she-paid-me-back-to-the-penny)

On the two surviving diaries, the announced rule gives zero error in both cases. Its unique largest unit price is at cut four. The largest actual charges are at seven on A and four on B.

## cut_moments

[Statement and proof in Rocq](CutString.v#L35) · [Use on p.25](../paper/lift-the-string.md#16-which-piece-did-you-charge-me-for)

The public weights, including minus one at the covered boundary, annihilate constants, linear readings and quadratic readings in the boundary number.

## cut_attained

[Statement and proof in Rocq](CutString.v#L48) · [Use on p.27](../paper/lift-the-string.md#the-price-she-could-not-name)

The row with divisor 29 attains the ratio $8/11$ at five and makes five the sole largest charge on A. With quadratic reproduction dropped, the row with divisor 16 puts the largest unit price at five as well.

## cut_obstruction

[Statement and proof in Rocq](CutString.v#L60) · [Use on p.27](../paper/lift-the-string.md#the-price-she-could-not-name)

For any step row annihilating both run lists, the constant list and the list of indices, the fifth magnitude is at most eight elevenths of any common bound on magnitudes two, four, seven and eight.

## near_ruler

[Statement and proof in Rocq](Near.v#L89) · [Use on p.113](../paper/which-ten.md#23-would-one-more-coefficient-do-it)

If $mx=j$ and $s=1-2x^2$, then $m^2(1-s)=2j^2$. Measuring the folded distance in units of $1/m$ gives $2j^2/m$ for positive $m$.

## near_rank

[Statement and proof in Rocq](Near.v#L19) · [Use on p.114](../paper/which-ten.md#suppose-i-had-said-twelve)

The three displayed rows vanish together precisely when $61b=-1332a$, $61c=2400a$ and $61d=-1088a$.

## near_drop

[Statement and proof in Rocq](Near.v#L94) · [Use on p.115](../paper/which-ten.md#it-must-go-down-all-the-way)

If $z\ge0$, $e>0$, $eB\le1$ and $x\ge-Bz$, then $2z+e(1+x)\ge z+e$.

## near_local

[Statement and proof in Rocq](Near.v#L104) · [Use on p.116](../paper/which-ten.md#how-much-does-a-central-interval-cost)

For $w=(s+t)d-v$, the new discrepancy $w-t$ equals $(s+t)(d-1)-(v-s)$.

## near_tail

[Statement and proof in Rocq](Near.v#L109) · [Use on p.117](../paper/which-ten.md#could-the-last-gap-win)

If an alternating remainder lies between zero and the next magnitude $b$, subtracting it from a leading magnitude $a\ge b$ gives a result between zero and $a$.

## near_quote

[Statement and proof in Rocq](Near.v#L30) · [Use on p.118](../paper/which-ten.md#what-would-i-charge-for-my-answer)

For possible values one and three the least common absolute allowance is one. If the estimate must be one of those two values the least allowance is two.

## near_mask

[Statement and proof in Rocq](Near.v#L114) · [Use on p.119](../paper/which-ten.md#let-me-choose-the-questions)

For integers $0\le k\le d$ and $2L>N+d$, both $2L-k$ and $2L+k$ exceed $N$.

## near_lead

[Statement and proof in Rocq](Near.v#L119) · [Use on p.44](../paper/start-at-the-other-end.md#35-leave-the-coefficient-file-open)

When $h=b-a$, a revision $d$ leaves $a+d$ below $b$ exactly for $d<h$ and puts them level exactly for $d=h$.

## near_order

[Statement and proof in Rocq](Near.v#L124) · [Use on p.45](../paper/start-at-the-other-end.md#put-zero-on-the-account-first)

The difference $(m+i)(A-i^2)-(m-i+1)(A-(i-1)^2)$ factors as $(2i-1)(A-i^2-(m-i+1))$.

## near_rise

[Statement and proof in Rocq](Near.v#L64) · [Use on p.46](../paper/start-at-the-other-end.md#is-this-the-last-matching-report)

For $m>0$ and $0\le x\le y\le x+1$, the drop of $1/(1+25t^2)$ between $x/m$ and $y/m$ lies between zero and $5/m$.

## near_reverse

[Statement and proof in Rocq](Near.v#L129) · [Use on p.47](../paper/start-at-the-other-end.md#now-start-with-the-missing-weights)

If $h,b,c$ bound the magnitudes of $x,y,z$ respectively, the magnitude of $x-y-2z$ is at most $h+b+2c$.

## near_crest

[Statement and proof in Rocq](Near.v#L43) · [Use on p.48](../paper/start-at-the-other-end.md#who-moved-the-crest)

If $n>0$, $nu=1$ and $n^2s=1$, one interval of length $u$ is $n$ intervals of length $s$.

## near_errors

[Statement and proof in Rocq](Near.v#L135) · [Use on p.48](../paper/start-at-the-other-end.md#who-moved-the-crest)

Two successive changes of at most a twelfth each in the same units cost at most a sixth together.

## near_slope

[Statement and proof in Rocq](Near.v#L6) · [Use on p.56](../paper/how-deep.md#42-name-a-day-after-which-i-may-stop-counting)

If $(m+j)b=(m-j)a$, then $(m+j)((2j+1)b-(2j-1)a)=2(m-2j^2)a$.

## near_fourth

[Statement and proof in Rocq](Near.v#L140) · [Use on p.57](../paper/how-deep.md#a-price-good-at-every-cut)

For $j\ge1$ the increase $j^4-(j-1)^4$ is at most $4j^3$.

## near_clock

[Statement and proof in Rocq](Near.v#L144) · [Use on p.58](../paper/how-deep.md#give-me-the-timetable)

Given $(2j^2-m)^2\le C^2m$ and $m\ge(Cr)^2$ with $m,r>0$, one has $r|2j^2-m|\le m$.

## near_peak

[Statement and proof in Rocq](Near.v#L156) · [Use on p.59](../paper/how-deep.md#where-did-the-half-come-from)

At a positive root $2x^2=p-1$, the factor $p-1-2y^2$ equals $2(x-y)(x+y)$ and changes sign there for positive $y$.

## near_scale

[Statement and proof in Rocq](Near.v#L162) · [Use on p.60](../paper/how-deep.md#what-would-a-twelfth-cost)

If $m>0$, $mu=2j^2$ and $12|2j^2-m(p-1)|\le m$, then $12|u-(p-1)|\le1$.

## near_leads

[Statement and proof in Rocq](Near.v#L168) · [Use on p.61](../paper/how-deep.md#thirteen-steps-out-and-ten-steps-back)

If the lead over a rival exceeds 2521 millionths of a positive winning magnitude, errors of at most one thousandth of that magnitude in each estimate preserve the order.

## near_steps

[Statement and proof in Rocq](Near.v#L174) · [Use on p.28](../paper/lift-the-string.md#17-which-pins-did-we-agree-to-meet-at)

For squared lengths $S=n^2d$ and $L=n^4d$, the longer count gives $L=n^2S$.

## near_strip

[Statement and proof in Rocq](Near.v#L50) · [Use on p.29](../paper/lift-the-string.md#they-have-both-come-back-to-my-hand)

For $n\ge4$, $27\le b\le30$, $nh=8$ and $n^2 S=L=h^2+b^2$, we have $S<81$ and $729\le L\le904$.

## near_round

[Statement and proof in Rocq](Near.v#L178) · [Use on p.30](../paper/lift-the-string.md#send-me-the-number-before-you-name-the-pin)

With $n\ge8$, $n^2v=4q$ and $|4q-n^2u|\le4$, the error $|v-u|$ is at most a twelfth.

## near_bit

[Statement and proof in Rocq](Near.v#L186) · [Use on p.31](../paper/lift-the-string.md#ask-the-string-for-one-bit)

If $729\le L\le904$ and $16Y=v^2L$, then $5\le6v\le7$ implies $Y<81$ and $17\le6v\le19$ implies $Y>81$.

## near_rehearse

[Statement and proof in Rocq](Near.v#L197) · [Use on p.32](../paper/lift-the-string.md#a-rehearsal-without-the-receipt)

Throughout $729\le L\le904$ one has $18^2L<81\cdot256^2<162^2L$.

## again_path

[Statement and proof in Rocq](Again.v#L8) · [Use on p.120](../paper/which-ten.md#24-can-you-give-me-my-point-again)

If adjacent marks on $0,1,9,2,8,3,7,4,6,5$ sum to one, rows one through five carry the complement of row zero and all the rest carry its mark.

## again_side

[Statement and proof in Rocq](Again.v#L16) · [Use on p.121](../paper/which-ten.md#which-day-did-you-lose-it)

For integers $j,k$ and $t=0$ or $1$, equality of $|2j-t|$ and $|2k-t|$ together with agreement on positivity forces $j=k$.

## again_matches

[Statement and proof in Rocq](Again.v#L23) · [Use on p.122](../paper/which-ten.md#he-has-given-it-back-six-times)

With singleton mass $s$ and all other cells of size two, a uniform redraw in the cell has match rate $p=s+(1-s)/2$, so $s=2p-1$.

## again_twice

[Statement and proof in Rocq](Again.v#L27) · [Use on p.123](../paper/which-ten.md#would-two-visits-settle-it)

For masses $a,b,c$ on sizes one, two and ten summing to one, set $p=a+b/2+c/10$ and $q=a+b/4+c/100$. Then $9a=20q-12p+1$.

## again_outside

[Statement and proof in Rocq](Again.v#L32) · [Use on p.49](../paper/start-at-the-other-end.md#36-could-you-do-it-again)

If $a=6u$ and $b=6(u-v)$, then $2(a-b)=12v$, while $2a=12v$ exactly when $u=v$.

## again_touch

[Statement and proof in Rocq](Again.v#L37) · [Use on p.50](../paper/start-at-the-other-end.md#how-much-of-the-middle-do-you-need)

At $x=n/(n+1)$ for $n\ge1$, the two closed error intervals about $6u+6v(x^2-1)$ for $v=1,2$ meet exactly when their common radius is at least $3(1-x^2)$.

## again_fifth

[Statement and proof in Rocq](Again.v#L43) · [Use on p.51](../paper/start-at-the-other-end.md#the-better-instrument-arrives)

With radius $12/(n+8)$ at $n/(n+1)$ the two readings for a fixed $u$ cannot coincide for $1\le n\le4$. At five with $u=1$ both allow $13/4$.

## again_repair

[Statement and proof in Rocq](Again.v#L49) · [Use on p.52](../paper/start-at-the-other-end.md#may-i-see-the-terms-of-hire)

From five on the scheduled intervals share their midpoint. Shrinking both radii to $1-x^2$ separates them again at every such visit.

## again_last

[Statement and proof in Rocq](Again.v#L59) · [Use on p.62](../paper/how-deep.md#43-can-you-send-me-my-colour-again)

If equal records stay equal, recovery for every history on day $d$ and a pair with equal records but unequal targets the next day certify all days through $d$ and rule out every later day.

## again_receipts

[Statement and proof in Rocq](Again.v#L71) · [Use on p.63](../paper/how-deep.md#what-did-you-know-at-forty-five)

In the first-receipt rule for 40 through 43, last day 41 is equivalent to 40 and 41 absent and 42 present, whatever happened at 43.

## again_blind

[Statement and proof in Rocq](Again.v#L76) · [Use on p.64](../paper/how-deep.md#may-i-charge-for-looking-at-forty-four)

Checking a single output colour on both endings gives $2u+v=1$ and $u+2v=1$. These force $3u=3v=1$.

## again_pooled

[Statement and proof in Rocq](Again.v#L81) · [Use on p.65](../paper/how-deep.md#one-account-for-the-two-evenings)

If two nonnegative rows $(a,b,c)$ and $(x,y,z)$ have corresponding entries summing to $2/3$, then $2a+b+y+2z\le10/3$, with equality exactly at $x=c=0$.

## again_pins

[Statement and proof in Rocq](Again.v#L87) · [Use on p.33](../paper/lift-the-string.md#18-can-you-put-the-pin-back)

For $729\le L\le904$ the square price $81\cdot256^2$ lies strictly between $76^2 L$ and $88^2 L$.

## again_station

[Statement and proof in Rocq](Again.v#L95) · [Use on p.34](../paper/lift-the-string.md#six-strips-from-the-station)

The unsigned strip count from station $88-6t$ to pin $88-12j$ is $6|2j-t|$. Equal counts mean $j=k$ or $j+k=t$.

## again_pin_early

[Statement and proof in Rocq](Again.v#L104) · [Use on p.35](../paper/lift-the-string.md#the-attendant-gets-a-better-gauge)

At either station, an equal count and a shared allowed probe reading with the same outside value on days one through four force the same pin.

## again_pin_late

[Statement and proof in Rocq](Again.v#L118) · [Use on p.36](../paper/lift-the-string.md#who-kept-the-fourth-slip)

On every day from five onward the pins indexed by $1$ and $t-1$ are distinct, have equal counts at station $88-6t$ for $t=0,1$, and allow the same midpoint despite opposite labels.

## seam_basis

[Statement and proof in Rocq](Seam.v#L47) · [Use on p.124](../paper/which-ten.md#25-which-twenty-four)

If $ar-bp=1$, every integral pair $(h,l)$ is $u(a,p)+v(b,r)$ for integers $u,v$.

## seam_lattice

[Statement and proof in Rocq](Seam.v#L56) · [Use on p.125](../paper/which-ten.md#the-slip-already-in-the-drawer)

For $ar-bp=1$, positive denominators and $0<d=r-bz<e=az-p<1$, the only integer pairs with $-a-b<h<b$ and $-e\le hz-l<d$ are $(-a,-p)$ and $(0,0)$.

## seam_difference

[Statement and proof in Rocq](Seam.v#L219) · [Use on p.126](../paper/which-ten.md#the-two-dates-on-each-complaint)

Under these strip hypotheses, through $n$ observations the two verdicts differ exactly at starts $-iz$ modulo one with $a\le i<a+b$ and $i-a<n\le i+b$.

## seam_forward

[Statement and proof in Rocq](Seam.v#L260) · [Use on p.127](../paper/which-ten.md#did-eve-ever-join-the-queue)

For an irrational step and the stated strip, the two tests agree at every visit from every positive forward multiple of the step.

## seam_cost

[Statement and proof in Rocq](Seam.v#L384) · [Use on p.53](../paper/start-at-the-other-end.md#37-how-much-of-the-tower-got-wet)

If a count $t$ satisfies $qw\le v+t$, the strict budget $v<qw$ forces a positive count.

## seam_clock

[Statement and proof in Rocq](Seam.v#L377) · [Use on p.54](../paper/start-at-the-other-end.md#keep-the-little-interval-still)

For $z=2-\log 2/(\log 3-\log 2)$ the pairs $(7,2),(24,7)$ have determinant one in the stated order and $0<7-24z<7z-2<1$.

## seam_width

[Statement and proof in Rocq](Seam.v#L388) · [Use on p.55](../paper/start-at-the-other-end.md#start-with-the-dry-part)

A nonnegative missed length equal to the larger of zero and $g-e$ vanishes exactly for $g\le e$.

## seam_finite

[Statement and proof in Rocq](Seam.v#L400) · [Use on p.56](../paper/start-at-the-other-end.md#what-comes-with-the-measurement)

For a finite list of cells of widths at least $h>0$, total missed width strictly below $h$ rules out every missed cell.

## seam_cover

[Statement and proof in Rocq](Seam.v#L124) · [Use on p.66](../paper/how-deep.md#44-how-many-floors-shall-i-order)

For the stated neighbours, if no strict hit occurs in the first $a+b$ observations, the start is $-iz$ modulo one for some $a\le i<a+b$.

## seam_sharp

[Statement and proof in Rocq](Seam.v#L177) · [Use on p.67](../paper/how-deep.md#take-the-top-floor-off)

Under the same hypotheses, the start $-(a+b-1)z-d/2$ first meets the left-closed strip on observation $a+b$.

## seam_two_dates

[Statement and proof in Rocq](Seam.v#L149) · [Use on p.68](../paper/how-deep.md#buy-them-one-at-a-time)

At a start $-iz$ modulo one with $a\le i<a+b$, the first inclusive and strict hits are observations $i-a+1$ and $i+b+1$ respectively.

## seam_deadlines

[Statement and proof in Rocq](Seam.v#L192) · [Use on p.69](../paper/how-deep.md#the-floor-on-which-you-got-the-bill)

Under the stated hypotheses every start is caught within $n$ observations precisely for $n\ge a+b$ with the left end included and $n\ge a+2b$ with it excluded.

## seam_string

[Statement and proof in Rocq](Seam.v#L294) · [Use on p.37](../paper/lift-the-string.md#19-will-you-take-it-taut)

For $0<e<1$, the two strip tests at observation $j+1$ agree with testing the paper distance $10-e-\{x+jz\}$ against nine with the corresponding inequalities.

## seam_fold

[Statement and proof in Rocq](Seam.v#L420) · [Use on p.38](../paper/lift-the-string.md#would-a-lift-help)

If the radial and vertical displacements lie between zero and $30/256$, $96/512$ respectively, their squared lengths sum to less than one.

## seam_named

[Statement and proof in Rocq](Seam.v#L440) · [Use on p.39](../paper/lift-the-string.md#a-receipt-for-a-single-pin)

For the stated step, the pin started at $-30z$ first permits contact at 24 and first permits slack at 55.

## seam_calendar

[Statement and proof in Rocq](Seam.v#L504) · [Use on p.40](../paper/lift-the-string.md#lay-the-string-along-the-gap)

Counting the initial placement, the two deadlines over all starts are 31 and 55. Moving $-30z$ back or forward by $0<t<d$ gives both tests first dates 31 or 24 respectively.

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

Run `./scripts/connections --use myfile.v` from the root. The script compiles in a temporary directory. It registers your file as `Reader` for this run and includes it in the declaration audit and separate kernel replay. Use a trusted source file. As with the regular build, the compiler can execute commands supplied by the source. The typesetter's `--paper` option runs the same checks.

Run `./scripts/connections` for the project alone. The clients include [ThreeVisits](../clients/ThreeVisits.v), [HalfStep](../clients/HalfStep.v), [Carry](../clients/Carry.v), [Listen](../clients/Listen.v), [Album](../clients/Album.v), [Printing](../clients/Printing.v) and [SevenSlips](../clients/SevenSlips.v). Every Rocq file under `Dovetail/` and `clients/` needs a place in the compilation order at the top of the [script](../scripts/connections). The script compares that list with the files on disk.

The script takes qualified names from Rocq 9.3.0's compiler index, including definitions, proofs, inductive types, constructors, records, projections and indexed elimination schemes. It queries each such object with `Print Assumptions`. Section variables become arguments to the declarations that use them. The separate `rocq check -o` replay also checks the overall context, including dependencies of imported modules and objects with no individual index entry.

The integer examples can be checked in the empty context. The real results use the standard library's classical Dedekind reals. The ordinary allowance consists of dependent functional extensionality and `sig_forall_dec`. Only the [natural logarithm client](../clients/SeamLog.v) has an additional allowance for `sig_not_dec` and `Classical_Prop.classic`. All four occur in the context of the imported modules. The [rotation proofs](Seam.v) take the logarithm laws explicitly. The [finite experiment](../experiments/seam.py) resolves each comparison by integer arithmetic.

### Review a changed passage

The [review file](connection-pins.json) keeps the source theorem statement, the note, the paragraph with its reference in place and the guide entry. It also records a SHA-256 digest of the type printed by Rocq with implicit arguments shown, including hypotheses introduced in a section. After reviewing changes to those items, run `./scripts/connections --refresh-pins` and inspect the diff of the review file. Check any changed digest against the expanded type with `Set Printing All.`, `Set Printing Depth 1000000.` and e.g. `Check @Dovetail.Exact.exact_nine.` in a client requiring the relevant library. The update runs the full audit and replay before writing. Ordinary builds only read this file.

These comparisons detect drift from a reviewed passage. A reader still has to compare hypotheses, conclusions and mathematical meaning. Other paragraphs, the bodies of definitions mentioned by a theorem and the interpretation of the data need their own checks.

For Lean run `lake build Client.Connections`. [Import the operations](Connections.lean) or change [the offer and the requested measurement](../clients/Client/Connections.lean). Lean uses exact integer units. The two systems check separate proofs. We compare the operations by hand and on common examples. Neither kernel verifies the translation into the other or the English. The source of the local periods, the height law, the numerical bounds and the analytic gap equation remains visible in the [ledger](../CLAIMS.md).

## exact_nine

[Statement and proof in Rocq](Exact.v#L8) · [Use on p.128](../paper/which-ten.md#26-how-soon-could-you-have-told-me-ten)

With balances $a,b,c$ on B, the shortfall from $3l$ is exactly 404262504570 in the stated units.

## exact_pair

[Statement and proof in Rocq](Exact.v#L16) · [Use on p.129](../paper/which-ten.md#how-many-of-the-eight-did-you-need)

Opposite matrix errors of size at most $d$ cost at most $d(x^2+y^2)$ on coordinates $x,y$.

## exact_gap

[Statement and proof in Rocq](Exact.v#L22) · [Use on p.130](../paper/which-ten.md#how-much-of-the-winning-place-do-i-need)

Readings at most $8/7$ and at least $2$ can share a report of error at most $e$ only if $7e\ge3$.

## exact_errors

[Statement and proof in Rocq](Exact.v#L30) · [Use on p.131](../paper/which-ten.md#two-visits-without-drawing-lots)

For $a$ changes up and $b$ down the two excesses of ones recover the error count as $2t-3s$.

## exact_arrows

[Statement and proof in Rocq](Exact.v#L38) · [Use on p.57](../paper/start-at-the-other-end.md#38-can-the-unmeasured-part-do-that)

Two unit arrows and the unit translation give the three cosine terms by expanding a squared distance.

## exact_debit

[Statement and proof in Rocq](Exact.v#L44) · [Use on p.58](../paper/start-at-the-other-end.md#charge-the-square-before-rounding)

A lower mass and a nonnegative debit per unit bounded by the Taylor estimate cannot overcharge the true pair.

## exact_books

[Statement and proof in Rocq](Exact.v#L52) · [Use on p.59](../paper/start-at-the-other-end.md#keep-the-totals-and-lose-the-pairings)

On a trial with labels $x,y$, the two changes in weighted totals recover the squared error.

## exact_ray

[Statement and proof in Rocq](Exact.v#L59) · [Use on p.60](../paper/start-at-the-other-end.md#a-drawing-with-a-price-for-every-ray)

If each of $r$ pieces costs at most $3/m$ and the cell allowance is $4T/m$, the stated bound on $r$ gives the time budget.

## exact_desk

[Statement and proof in Rocq](Exact.v#L65) · [Use on p.70](../paper/how-deep.md#45-would-you-have-had-to-leave-a-message)

If the three integrals sum to $V$ with $3M\le2V$, rounding $M$ down and $V$ up preserves this test.

## exact_index

[Statement and proof in Rocq](Exact.v#L73) · [Use on p.71](../paper/how-deep.md#may-i-have-the-equation-back)

A positive integral index with $3\cdot45^2 I^2<64\cdot619$ is one or two.

## exact_turn

[Statement and proof in Rocq](Exact.v#L81) · [Use on p.72](../paper/how-deep.md#46-the-last-time-a-twelfth-failed)

If $0<x<d\le b$, the reversed recurrence gives $0<d-x<b$.

## exact_strict

[Statement and proof in Rocq](Exact.v#L87) · [Use on p.73](../paper/how-deep.md#watch-the-two-shortened-gaps)

A strict upper estimate on the first charge suffices even if it equals the lower estimate on the second.

## exact_clock

[Statement and proof in Rocq](Exact.v#L93) · [Use on p.74](../paper/how-deep.md#how-much-room-is-there-for-a-tie)

For nonnegative $r,e,m$, $256e^2\le6561m$ and $26r^2\le m$ give $re\le m$.

## exact_mixture

[Statement and proof in Rocq](Exact.v#L100) · [Use on p.75](../paper/how-deep.md#47-did-i-need-a-fair-coin)

Matching a colour count for two distinct grey fractions by the same two entries forces both entries to be one third.

## exact_root

[Statement and proof in Rocq](Exact.v#L106) · [Use on p.41](../paper/lift-the-string.md#20-how-much-calculation-does-the-string-need)

If $r^2=D$, multiplying the pair $(a,b)$ by $1-r$ gives $(a-bD,b-a)$.

## exact_pins

[Statement and proof in Rocq](Exact.v#L112) · [Use on p.42](../paper/lift-the-string.md#the-fifth-appointment)

A paper strip count at most 74 is within reach and one at least 128 is beyond it throughout $729\le L\le904$.

## exact_side

[Statement and proof in Rocq](Exact.v#L120) · [Use on p.43](../paper/lift-the-string.md#the-attendant-hands-back-ten-pins)

Equal unsigned distances and the same side of the station recover the same signed position.

## exact_diagonal

[Statement and proof in Rocq](Exact.v#L128) · [Use on p.44](../paper/lift-the-string.md#may-i-lift-the-string-off-a-joint)

If $d$ is the positive diagonal with $8d^2=1$ and $x\le d$ or $x\le1/4$, the wet fraction is at least $1-2d$.
