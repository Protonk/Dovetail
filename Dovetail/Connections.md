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

Run `./scripts/connections --use myfile.v` from the root. The script compiles in a temporary directory. The [worked examples](../clients/ThreeVisits.v) are checked even without your file. The integer results are closed under the global context. The real results use the standard library's classical Dedekind reals. The audit reports dependent functional extensionality and `sig_forall_dec`. No experiment uses a decision procedure for equality of real numbers.

For Lean run `lake build Client.Connections`. [Import the operations](Connections.lean) or change [the offer and the requested measurement](../clients/Client/Connections.lean). Lean uses exact integer units. The two systems check separate proofs. We compare the operations by hand and on common examples. Neither kernel verifies the translation into the other or the English. The source of the local periods, the height law, the numerical bounds and the analytic gap equation remains visible in the [ledger](../CLAIMS.md).
