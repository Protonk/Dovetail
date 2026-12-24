# When May I Stop?

*Four experiments in mathematical observation*

Adam (<adam@adampunk.com>)

## Abstract

A conclusion is warranted if it holds in every history consistent with the observer's information. An event may occur long before the observer can establish that it occurred. Let $A_t$ be the largest lower bound obtained by time $t$ on an integer $a$, and $B_t$ the smallest upper bound obtained by then on an integer $b$. Assume the reports eventually attain $a$ and $b$, respectively. Once both reports are present, neither will change again if and only if $a-b\le A_t-B_t$. Knowing the signed difference $a-b$ thus allows an observer following both reports to recognize the final pair at its first appearance. For an elliptic curve $E$ over the rationals, take $a$ to be its rank and $b$ the order of vanishing of $L(E,s)$ at $s=1$. The Birch and Swinnerton-Dyer rank equality is equivalent to the guarantee that on every such curve the reports eventually agree and neither changes after their first agreement.

---

## Introduction

In the course of a calculation we make approximations, keep some of the intermediate results and discard others. We may take considerable trouble to establish the accuracy of the numbers we keep. Eventually we decide that we have enough information to proceed. Even if every entry in our table is correct, what entitles us to stop adding to it?

Suppose we want to know whether two quantities are equal. We have established that they differ by less than a millionth. They may in fact be equal. Someone given just this bound can draw every legitimate inference from it and still have no way of establishing the equality. Any smaller positive bound on the absolute difference, taken on its own, would leave the same difficulty. If a theorem tells us that the difference is an integer, the bound we already have suffices.

To specify what an observer knows, we must therefore say which mathematical results are available for interpreting the observations. We must also say what the observer receives, what can be retained and whether a discarded result can be obtained again. A table of values may be the entire evidence available to one person. Another may have the formula from which the table was calculated and be free to evaluate it elsewhere.

To test whether we know enough, we can ask what could vary while everything available to us remained the same. If two such possibilities require different answers, further work with the same information cannot decide between them. We can judge the value of a proposed measurement by asking which of these possibilities it would distinguish.

<!-- page -->

Time enters even when the answer we seek is a single number. Suppose we are finding the minimum of a function on a large finite set. Yesterday we found a point at which the value was 17. Today a separate calculation established that the function is everywhere at least 17. We have learned today that yesterday's search had already attained the minimum.

If we kept a dated record of each improvement, we can say when we first attained it. If we kept only a point giving the least value found so far, we may have lost that date. The proof that allows us to stop looking for a better point can leave us unable to say how long ago we found an optimal one.

The rank problem for elliptic curves gives us two searches that can be conducted independently. To an elliptic curve $E$ over the rational numbers we can attach two nonnegative integers. Its rank is the largest number of independent rational points on the curve. Counting solutions of the equation of the curve modulo primes gives rise to a function $L(E,s)$. The order of vanishing of this function at 1 counts the consecutive zero coefficients at the beginning of its expansion in powers of $s-1$, starting with the constant term.

Finding $k$ independent points gives a lower bound of $k$ on the rank. Establishing that the coefficient of $(s-1)^j$ is nonzero gives an upper bound of $j$ on the order of vanishing. Each search keeps the best bound it has obtained. Both can be arranged to reach the correct numbers in finite time. Neither search need recognize its own success.

The rank assertion of Birch and Swinnerton-Dyer says that the two integers are equal for every such curve. OpenAI presents a proof in [Theorem 1.1 of its 19 December 2026 preprint](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1). An observer who can use it may stop at the first agreement of the bounds. Each calculation then supplies the other with the evidence it lacks.

Even with equality granted, the time at which we can use it depends on what reaches us. Suppose that by Monday we have proved that two points are independent. On Tuesday a calculation places the coefficient of $(s-1)^2$ in an interval entirely above zero. We receive only the midpoint. On Wednesday the dated interval arrives. We can now establish that both searches had reached the answer 2 by Tuesday. The answer alone cannot tell us whether the searches had already agreed on Monday.

Sometimes the difficulty lies in the choice of what to measure. Suppose we undertake to serve every traveller, with one traveller starting at each point of a circle. We can measure exactly the fraction of the circumference occupied by the starting positions of those already served. A single starting position has length zero. The measured fraction can reach one while someone is still waiting.

<!-- page -->

## 1. Coverage and individual visits

Two observers measure how much of a circle has been served. Their measurements agree exactly after every visit. After 31 visits everyone has been served under one convention. Under the other, 24 travellers are still waiting, the last of them until visit 55. The difference comes from the treatment of a single endpoint.

Take a circle of circumference 55. Measure clockwise from zero and write each position as a number in $[0,55)$. A traveller starts at $x$. The first observation is made there. Between observations the traveller advances 16 units, subtracting 55 whenever necessary. The positions at observations $1,2,3,\ldots$ are therefore
$$
x,\quad x+16,\quad x+32,\quad x+48,\quad x+9,\quad\ldots
\qquad\text{modulo }55.
$$

The first observer accepts a visit to the strip $[53,55)$. The second accepts a visit to $(53,55)$. Under either rule a traveller has been served as soon as one visit has been accepted. Further visits are recorded.

**Coverage** means the total length of the set of starting positions served so far, divided by 55. At observation $j+1$ only the start $x=53-16j$ modulo 55 can give different readings. Through any finite number of observations the two sets of served starts therefore differ by at most finitely many points. Removing these points changes no length. This proves agreement of all the measurements, including those made long before coverage reaches one.

To decide whether anyone remains unserved we need the positions of the observations. Put a mark at $16j$ modulo 55 and label it $j$, starting at $j=0$. Subtracting $x$ from both the traveller's positions and the strip leaves the marks fixed and slides the strip back by $x$. Every placement of the strip occurs for exactly one start. A traveller is still waiting precisely when this placement misses every mark.

![Three placements of a strip of length two. A filled end belongs to the strip. The vertical strokes are marks.](stop-strip.svg){width=96%}

A gap longer than two can contain the strip with room to spare. In a gap of length exactly two the open strip can miss both marks in just one position. The strip that includes its left end must meet a mark. This one exceptional placement has length zero.

<!-- page -->

## The cost of an endpoint

The first 31 marks leave 24 gaps of length two and seven of length one. A short way to put them in circular order is to add seven to the **label**, reducing it modulo 31. This visits all 31 labels since seven and 31 are coprime. The change in position is given by
$$
7\cdot16=2\cdot55+2,\qquad -24\cdot16=-7\cdot55+1.
$$
From labels 0 through 23 the next mark is two units ahead. From labels 24 through 30 it is one unit ahead. The advances add to $24\cdot2+7=55$. We have made one circuit, so these really are consecutive marks.

The strip including its left endpoint now serves everyone. To check that 31 is necessary, remove mark 30. Its neighbours have labels 23 and 6. The two adjacent gaps merge into one of length three. A strip of length two can miss every remaining mark, even with one end included. The left end can slide through a distance $3-2=1$ inside this gap. All other gaps have length at most two, so the missed starts have total length one under either convention.

After 31 observations the open strip can still miss in exactly 24 positions. Each such strip extends from mark $k$ to mark $k+7$, with $0\le k<24$. The next 24 marks fill these gaps one at a time, since
$$
31\cdot16=9\cdot55+1.
$$
Mark $31+k$ lies one unit beyond mark $k$. It is the first new mark in that gap. For this particular start the first observer records service at visit $k+1$ and the second at visit $32+k$. Taking $k=23$ gives 24 and 55. The left mark is at 38 and the right at 40, so the starting position is $55-40=15$.

Thus the second convention costs 24 additional observations to serve everyone. Each of the 24 affected travellers waits 31 additional visits. During the entire extension the measured coverage stays at one.

The finite delay depends on the arrival of marks inside the gaps. To see what happens without them, take circumference 31, advance nine and strip length one. The first 31 marks are all the integers around the circle, since nine is coprime to 31. The marks then repeat. With the open strip $(30,31)$, every integer start remains unserved forever. Every other start has been served. The measured coverage is again one.

There is a simple condition under which the measurement would have sufficed. All the boundaries in both examples lie at integers. If each boundary belongs to the interval immediately following it, the verdict is constant on each unit interval $[i,i+1)$. One unserved start then costs at least one unit of length. Even a certified upper bound strictly below one unit on the missed length would prove that everyone had been served. The open strip breaks the argument at precisely the point where an isolated start is assigned to an interval.

<!-- page -->

## 2. Recovering an earlier observation

Suppose the instrument has retained the entire sequence of coverage measurements. We would like to recover the first service date of the traveller who started at 15. The dimensions and motion are known. The endpoint convention has been lost.

The record is compatible with two different answers, 24 and 55. Even an infinite sequence of exact coverage measurements leaves both answers possible. One additional entry suffices. Record whether this traveller had been served by visit 31. A yes determines the earlier date and a no the later one. Merely retaining the same entry for visit 55 would have been useless.

A conclusion is warranted by a record when it holds in every history compatible with that record. For the recovery of a lost observation this gives a particularly simple test. Let $h$ range over the possible histories of an experiment. Each history specifies a surviving record $R(h)$ and the earlier observation $T(h)$ we wish to recover. Include in the record everything available when the recovery is attempted. The rules of the experiment determine which histories are possible.

**Recovery criterion.** A rule taking the surviving record to the correct earlier observation on every possible history exists exactly when
$$
R(h)=R(k)\quad\Longrightarrow\quad T(h)=T(k)
\qquad\text{for all possible }h,k.
$$
Indeed, any rule must return the same answer on identical records. Conversely, for each record that occurs, take the common value of $T$ over the histories giving that record. The implication makes this value unique. The rule is defined on every record that can be presented.

There is an algorithm when we have a complete finite list of histories, can compute both entries for each history and can decide equality of records. Search the list for the first matching record and return the corresponding observation. Prior proof of agreement permits us to stop at the first match. Otherwise the answer may depend on the order of the list. If equality of observations is also decidable, compare each further match with the first. Two different values prove ambiguity. Exhaustion with one value certifies it, and exhaustion without a match establishes that the record is impossible. An effective enumeration of an infinite list still works on a promised possible record. On an impossible input that search may run forever.

For a particular record we only need agreement among the histories giving that record. For instance, if we keep the service date for one start and ask for the boundary convention, a start outside the 24 exceptional positions gives no information. The date for 15 suffices.

If tomorrow's record is computed entirely from today's, two histories agreeing today must still agree tomorrow. Once these two histories prevent recovery of a fixed observation, they prevent it thereafter. Access to an additional measurement changes that conclusion.

<!-- page -->

## Correct reproduction without recovery

A recorder can reproduce a lost observation correctly even when the surviving record does not determine it. Four possible starting positions suffice to measure how often this can happen.

Keep the circle of circumference 55 and use the convention including the left endpoint. Restrict the possible starts to the four integers $0,1,53,54$. Suppose a recorder originally wrote down the starting position. Later the recorder keeps only a yes or no for acceptance on the first visit.

| Surviving answer | Possible original positions |
|:---|:---|
| No | $0,1$ |
| Yes | $53,54$ |

The original position is ambiguous in both cases. Nevertheless, always returning the smaller position in the indicated row reproduces the original exactly on two of the four histories.

Suppose $N$ possible originals have been divided into $r$ nonempty groups by their records. Try each original once. A fixed rule using just the record is right on at most one original in each group. Choosing a representative of each group gives exactly $r$ correct returns. If several originals have the same target value, the best count in each group is the largest number having one value. Choosing that value attains the bound in every group at once.

The same count applies separately to each of a finite list of rules. For example, try both the smaller and the larger position in the indicated row, once each on every original. There are eight trials. Each starting position occurs twice among the answers, exactly as often as among the originals. Only four answers are correct.

A probability statement requires a choice of weights. If all $N$ originals are equally likely and a rule is selected independently of the original, its chance of reproducing the original is at most $r/N$. Condition on the rule and apply the count. Choosing uniformly within the indicated group attains this bound. Each original in a group of size $m$ then occurs as output with probability $(m/N)(1/m)=1/N$.

For the four positions a single additional bit, the parity of the position, separates both pairs. The parity must be recorded while the position is available. Computing a bit from the surviving yes or no alone leaves each pair together.

<!-- page -->

## What can be certified from the counts?

Suppose we want to check a completed set of returns. A supervisor can see the originals when the answers arrive, but will retain only totals. The ordinary counts alone would look the same if every answer were right. A second set of counts can determine the number of errors.

Require the returned position to belong to the indicated row. Within a row the two positions have opposite parity. Give an even position weight one and an odd position weight two. For the second count enter each trial as many times as the weight of its **original** position. Use the very same answer in every copy.

| | Even originals | Even returns | Odd originals | Odd returns |
|:---|---:|---:|---:|---:|
| Ordinary count | 4 | 4 | 4 | 4 |
| Weighted count | 4 | 6 | 8 | 6 |

Let $a$ count the changes from even to odd and $b$ those from odd to even. The excess of even returns over even originals is $b-a=0$ in the first count and $2b-a=2$ in the second. Thus $a=b=2$. We can certify four errors after discarding every individual pairing. The requirement on the row matters. Returning 54 for 0 would leave the parity unchanged.

For a general finite set of answers, assign distinct positive integer weights. In the column of weight $t$ write $e_t$ for returns less originals in the ordinary count and $f_t$ for the same difference in the weighted count. A trial with original weight $x$ and returned weight $y$ contributes $y^2-x^2$ to $\sum_t t^2e_t$ and $x(y-x)$ to $\sum_t tf_t$. Subtraction gives
$$
y^2-x^2-2x(y-x)=(x-y)^2.
$$
Consequently $\sum_t(t^2e_t-2tf_t)$ is zero exactly when every recorded answer is correct. With weights one and two it counts the errors.

The second count had to be made while the original and its return were still together. Repeating the calculation later could produce different returns. The certificate covers precisely the trials counted. To certify a finite table of possible replies by this means one must include every admissible input with every choice the table permits.

<!-- page -->

## 3. Accuracy and the maximizer

Consider two choices with scores $0$ and $s$. The purpose of the measurement is to identify the choice with larger score. In a tie we choose the first. With the scores numbered 0 and 1, the maximizing index is 1 precisely when $s>0$.

At stage $n$, starting with $n=0$, we receive an estimate $s_n$. Applying the same rule to $0$ and $s_n$ gives the current maximizing index. We can ask both which choice wins for the limiting scores and when the current choice will stop changing.

Convergence alone gives no general finite test of the first question. Every finite list of estimates can be continued by a constant positive sequence or a constant negative sequence. If $s\ne0$, convergence does ensure eventual agreement with the limiting choice, since eventually the error is smaller than $|s|$. At $s=0$, the estimates $(-1)^n2^{-n}$ converge with an explicit error bound while the current choice changes forever.

**A specified error bound.** Suppose we know in advance that
$$
|s_n-s|\le r_n,\qquad r_n=2^{-n}.
$$
Any sequence of estimates satisfying these inequalities for a single fixed $s$ is allowed. Retain all the estimates received so far. The possible values of $s$ at stage $n$ make up the interval
$$
I_n=[L_n,U_n]=\bigcap_{j=0}^n[s_j-r_j,s_j+r_j].
$$
We assume consistent data. Every point in the intersection is possible, since all future estimates can be set equal to that point. Thus $L_n>0$ certifies choice 1 for the limiting scores, and $U_n\le0$ certifies choice 0. Otherwise both choices are possible.

The same interval determines the best attainable accuracy. Reporting the midpoint of $I_n$ guarantees error at most $(U_n-L_n)/2$. Both endpoints are possible, so every report incurs at least this much error in one of the two endpoint histories. One more observation guarantees an interval of width at most $2r_{n+1}$ and may shorten it further by intersection.

The next estimate can be as small as $L_n-r_{n+1}$. This is attained by taking $s=L_n$, that smallest estimate next, and $s$ on every subsequent occasion. All later error allowances are smaller. Consequently, if the current choice is 1, it is guaranteed never to change exactly when $L_n>r_{n+1}$. For choice 0 the corresponding condition is $U_n+r_{n+1}\le0$.

<!-- page -->

## Three dates for the same estimates

The following estimates separate the last change of the current choice, the identification of the limiting choice and the certification of the last change. The actual limit is $1/4$ and all the estimates from stage 3 onward equal $1/4$. These facts describe the example. At each stage the observer receives only the estimates through that stage and the error rule.

| Stage $n$ | Estimate $s_n$ | Error allowance | Possible limits $I_n$ | Current choice |
|:---:|:---:|:---:|:---:|:---:|
| 0 | $-1/4$ | $1$ | $[-5/4,3/4]$ | 0 |
| 1 | $3/8$ | $1/2$ | $[-1/8,3/4]$ | 1 |
| 2 | $5/16$ | $1/4$ | $[1/16,9/16]$ | 1 |
| 3 | $1/4$ | $1/8$ | $[1/8,3/8]$ | 1 |

The actual last change is at stage 1. The estimate has become positive and stays positive.

![The two intervals available at each stage, in sixteenths. The possible next estimates extend beyond the possible limits by the next error allowance at each end.](stop-limits.svg){width=96%}

At stage 1 the possible limits still include numbers of both signs. At stage 2 every possible limit is positive. This is the first stage at which the maximizing index of the limit is determined.

The observer can still receive a negative estimate. The limit $1/16$ is compatible with all three estimates through stage 2. With this limit an estimate of $-1/16$ at stage 3 has error $1/8$, exactly the permitted amount. Setting every estimate thereafter to $1/16$ completes a history with the same limiting choice and a later last change.

At stage 3 of the actual history every possible limit is at least $1/8$. Every subsequent estimate is at least $1/8-1/16=1/16$. The observer can now certify that the last change occurred at stage 1. The alternative history just constructed rules out any earlier certification.

The extra observation from stage 2 to stage 3 reduced the best guaranteed error from $1/4$ to $1/8$. It also settled a question about the past. A demand for numerical error at most $1/32$ would keep the observer working until stage 5. From stage 3 on, the successive intervals are nested about $1/4$, so their radii are exactly the best guaranteed errors.

<!-- page -->

## 4. Two accumulating reports

Suppose two unknown nonnegative integers $a,b$ are being determined by different methods. One method supplies integer lower bounds on $a$, the other integer upper bounds on $b$. Round any fractional lower bound up and any fractional upper bound down. At date $t$ keep the largest lower bound $A_t$ and the smallest upper bound $B_t$ received so far. Take $A_t=0$ before any lower bound arrives. Leave $B_t$ blank until the first upper bound arrives.

We assume every bound is sound and each method eventually supplies its true value at some finite date. Neither date need be known in advance. The reports accumulate in opposite directions. For $u\ge t$, once both entries are present, we have $A_t\le A_u\le a$ and $b\le B_u\le B_t$.

A pair is **final** at $t$ if it is present and remains unchanged at all dates from $t$ onward. It is final exactly when $A_t=a$ and $B_t=b$. In one direction the inequalities prevent either correct entry from changing. In the other, take a date after both true values have appeared and use the assumed constancy. Eventual attainment matters here. A lower bound could otherwise remain constant forever one unit below the truth.

To measure how much improvement remains, keep the sign of the difference. Once the upper entry is present, write $D=a-b$ and $d_t=A_t-B_t$. Subtraction gives
$$
D-d_t=(a-A_t)+(B_t-b).
$$
The first term on the right counts the units still to be added to the first report. The second counts the units still to be subtracted from the second report. Both are nonnegative. Each unit of either improvement increases $d_t$ by one. Consequently the pair is final precisely when $d_t=D$. An independent proof of $D\le d_t$ suffices, since soundness gives the reverse inequality.

Taking an absolute difference loses this property. Suppose the successive pairs are $(0,1)$, $(1,1)$ and finally $(2,1)$. The absolute difference has its final value at the first entry. The signed difference increases from $-1$ through zero to one.

An independent upper bound $D\le U$ allows at most $U-d_t$ further units of improvement. Each later change consumes at least one unit because the entries are integers. There can be at most $U-d_t$ such dates. Whenever a change is still possible, this bound alone gives no deadline for it. Even if just one unit remains, the first report could increase by that unit at any prescribed later date.

**What an exact difference supplies.** Suppose the procedure producing the reports is fixed and we can run it from the beginning. Given $D$, stop the first time both entries are present and $d_t=D$. Attainment guarantees termination. The identity proves that this is the first date of the final pair, and we can read off both numbers. Conversely, given both numbers we can subtract them to obtain $D$. Even an upper bound on the date of the last change suffices to compute both numbers by running through that date.

The qualification “exact” matters. With a bound strictly above $D$, waiting for the signed difference to reach that bound would keep the procedure running forever.

<!-- page -->

## Dating a final pair

Once finality has been proved, the last change can be dated by finding the first occurrence of the final pair. Between two equal pairs every intermediate pair is the same, by monotonicity of each coordinate. If the final pair was present at the outset, use date zero. It suffices to retain the current pair and the date it first appeared. Compare each new pair with the saved values before replacing them. Overwriting yesterday's entries first would make every comparison report equality.

For example, let $a=b=4$ and suppose the reports and supporting evidence arrive on the following schedule. The observer has no prior relation between the two integers.

| Day | Reports | Additional evidence received that day |
|:---|:---:|:---|
| Monday | $(2,6)$ | |
| Tuesday | $(4,4)$ | |
| Wednesday | $(4,4)$ | |
| Thursday | $(4,4)$ | $a\le4$ |
| Friday | $(4,4)$ | $b\ge4$ |

The pair first became correct on Tuesday. Thursday's proof prevents a further increase of the first entry. A decrease to three remains possible through Thursday. Even a proof of $b\ge3$ would allow it. Friday's proof excludes that change and every larger decrease. Friday is thus the first day on which the observer can certify Tuesday as the last change. If only Friday's pair and the two proofs survived, the second entry might first have reached four on Friday itself.

Deciding whether $a=b$ need not require dating the final pair. If $A_t>B_t$, then $a\ge A_t>B_t\ge b$. The answer is already negative even if both reports subsequently change. At a meeting $A_t=B_t=k$, the information obtained from the two reports alone is $b\le k\le a$. A proof of $a\le b$ would settle both entries immediately.

There are two distinct statements about the whole process. Call $B_t\le A_t$ contact, allowing a jump past equality.

* Contact occurs at some date exactly when $b\le a$. Contact implies this inequality by soundness, and eventual attainment proves the converse.
* A strict crossing $A_t>B_t$ never occurs exactly when $a\le b$. This inequality prevents a crossing by soundness. If $a>b$, eventual attainment produces one.

A blank second entry counts as neither contact nor a crossing. Thus $a=b$ if and only if contact occurs and no strict crossing ever occurs. Equivalently, first contact occurs and gives an equal final pair. Indeed at contact under equality we have $a=b\le B_t\le A_t\le a$. Conversely, an equal final pair gives $a=b$ by attainment.

<!-- page -->

## Rank and order of vanishing

An elliptic curve over the rational numbers can be given by an equation
$$
y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6
$$
with integer coefficients and nonzero discriminant, together with a point at infinity $O$. The discriminant condition excludes singularities. The rational points have an addition law, with the point at infinity as zero. On a line meeting the curve three times, the three points add to zero, counting tangency twice.

By the Mordell–Weil theorem every rational point can be expressed as an integer combination of finitely many independent points plus a point of finite order. Multiplication by a positive integer means repeated addition. A point has finite order if some such multiple is zero. Independence here means that no integer combination with coefficients other than all zero has finite order. The number of independent points in such a basis is the **rank** $a$.

A second integer comes from counting solutions modulo primes. These counts supply coefficients of a function $L(E,s)$ associated to the curve $E$. Near $s=1$ the function has a convergent expansion in powers of $s-1$. The **order of vanishing** $b$ is the index of the first nonzero coefficient, counting the constant term as index zero. The rank assertion of Birch and Swinnerton-Dyer is that $a=b$ for every elliptic curve over the rationals.[^rank]

A proof of independence of $k$ points gives $a\ge k$. A proof that coefficient $j$ is nonzero gives $b\le j$, even if nothing is known about earlier coefficients. In particular, a small interval containing zero can leave the second report unchanged however narrow that interval becomes.

For the first search, enumerate tuples of rational points by increasing size of their numerators and denominators and their length. We use the standard theorem that the canonical height supplies a computable inner product on points modulo finite order. It plays the role of the dot product of vectors. For two points, for example, the squared lengths multiplied together exceed the square of their inner product exactly when the points are independent. In general, a strictly positive determinant of the matrix of pairwise inner products certifies independence.[^height] Increasing numerical precision eventually certifies any strictly positive determinant. An independent basis occurs in the enumeration, so the rank report eventually attains $a$. For rank zero the initial lower bound already suffices.

Each trial must receive time even if a previous trial has produced only intervals containing zero. For instance, at stage $t$ allow the first $t$ trials $t$ steps each. A trial that requires a finite amount of work will eventually finish. The same precaution applies to the search for a nonzero coefficient.

[^rank]: For the formulation see [A. Wiles, p. 2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2). In OpenAI, [*On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over* $\mathbb Q$](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2), 19 December 2026, Theorems 1.2 and 1.3 give $a\le b$ and $b\le a$ respectively. The formula for the leading coefficient is a separate assertion.

[^height]: W. Stein, [The Birch and Swinnerton-Dyer Conjecture, a Computational Approach](https://wstein.org/books/bsd/bsd.pdf#page=9), pp. 3–5, on the canonical height and computable error bounds. For a point $P$ with reduced $x$-coordinate $u/v$, $v>0$, the height $h(P)=\log\max(|u|,v)$ differs from the canonical squared length by a computable bound $C$ independent of $P$. Thus $4^{-m}h(2^mP)$ approximates the squared length within $4^{-m}C$, taking $h(O)=0$. Lengths of sums give inner products by expanding the square.

<!-- page -->

## Evidence from rational points

The curve
$$
E:\qquad y^2+y=x^3+x^2-2x
$$
allows the two reports to agree while a numerical test of the constant term still leaves zero in doubt. We will use two points $P=(0,0)$ and $Q=(1,0)$. The line $y=0$ meets the curve again at $(-2,0)$. Negation sends $(x,y)$ to $(x,-1-y)$, so $P+Q=(-2,-1)$.

**A lower bound.** Call a point a double if it is twice another point. Reducing the curve modulo a prime means doing arithmetic with remainders. At a prime where the reduced curve remains nonsingular, reduction of points respects addition. This is called good reduction. Include the point at infinity $O$. A point whose affine coordinates have a denominator divisible by such a prime reduces to $O$. A rational double must reduce to a double. For this equation the discriminant is the prime 389, so we can use 3 and 11.

| Prime | All doubles modulo the prime | Points excluded from the doubles |
|:---:|:---|:---|
| 3 | $O,(0,0),(0,2)$ | $Q,\ P+Q$ |
| 11 | $O,(3,5),(6,4),(6,6)$ | $P$ |

The table can be obtained by trying each pair of residues in the equation. For each solution take the tangent slope $m=(3x^2+2x-2)/(2y+1)$. The double has coordinates $u=m^2-1-2x$ and $m(x-u)-y-1$. A zero denominator gives $O$, as does doubling $O$. For instance the slope at $P$ is $-2$, so its double has first coordinate $4-1=3$ and second coordinate $6-1=5$.

There is no rational point of order two. Such a point would equal its negative and have $y=-1/2$. Then $t=2x$ would be a rational root of $f(t)=t^3+2t^2-8t+2$. None of the candidates $\pm1,\pm2$ works. A point of even order would have a multiple of order two. A point $R$ of odd order $2h+1$ is itself a double since $2(h+1)R=R$.

If an integer combination of $P,Q$ with coefficients other than both zero had finite order, divide both coefficients by two as often as possible. The resulting combination still has finite order, since a multiple of it does. At least one coefficient is odd. Subtracting the even parts of the coefficients would make one of $P,Q,P+Q$ a double. The table excludes all three. Hence $a\ge2$.

**An upper bound.** Two points are in the same class modulo doubles when their difference is a double. The upper bound depends on a separate theorem of descent. Applied to this equation it gives at most four such classes.[^cap] A group of rank $a$ with all its finite-order points doubles has $2^a$ classes, one for each list of coefficient parities in a basis. Thus $a\le2$.

[^cap]: The Brumer–Kramer bound, [Klagsbrun, Sherman and Weigandt, Prop. 3.1](https://arxiv.org/pdf/1606.07178v1#page=5), gives dimension at most two plus the 2-rank of the ideal class group of the field generated by a root of $f$. The discriminant is positive and the sole bad prime is multiplicative with exponent one. The field discriminant is $4\cdot389$ by Eisenstein at 2 and squarefreeness away from 2. Minkowski's bound $(2/9)\sqrt{4\cdot389}<9$ reduces the class group check to primes of norm at most eight. Those of norms two and three are principal by $f(0)=2$, $f(1)=-3$. They are unique at those norms. There are no roots modulo five or seven.

<!-- page -->

## Evidence from point counts

For a prime $p$ of good reduction let $c_p$ be $p+1$ minus the number of points on the reduced curve, counting $O$. For example, the five affine solutions modulo 3 give $c_3=4-6=-2$. Put $c_1=1$, multiply the coefficients for relatively prime indices and use
$$
c_{p^{k+1}}=c_pc_{p^k}-p c_{p^{k-1}}\qquad(k\ge1).
$$
Here 389 is the only bad prime. The reduced cubic crosses itself at $(299,194)$ with tangent slopes $148$ and $-148$ modulo 389. Counting the points including the node and $O$ gives 389, so $c_{389}=1$. Use $c_{389^k}=1$ for its powers.

The series $\sum_{n\ge1}c_n/n^s$ defines $L(E,s)$ for sufficiently large real $s$. To evaluate near 1 we use the modularity theorem for elliptic curves over the rationals. It gives analytic continuation and a symmetry about 1 after multiplication by a known factor.[^series] For this curve put
$$
c=\frac{2\pi}{\sqrt{389}},\qquad
F(s)=c^{1-s}\Gamma(s)L(E,s),\qquad
F(1+z)=2\sum_{j\ge0}u_j z^j .
$$
Here $\Gamma(s)=\int_0^\infty t^{s-1}e^{-t}\,dt$ for $s>0$. The multiplying factor is analytic and equals one at 1. Multiplying power series therefore preserves the first nonzero index. The factor two simplifies the computation, and $L(E,1)=2u_0$.

The symmetry for this curve is $F(1+z)=F(1-z)$, so all the odd coefficients vanish. For computation we need a rapidly convergent expression near 1. Write $g(y)=\sum_{n\ge1}c_n e^{-cny}$. Modularity gives $g(1/y)=y^2g(y)$ for this sign. For large real $z$, integrating term by term in $c\int_0^\infty g(y)y^z\,dy$ gives $F(1+z)$ by the gamma integral. Split at 1 and replace $y$ by $1/y$ in the lower part. The result converges also near $z=0$ and gives
$$
F(1+z)=c\int_1^\infty g(y)(y^z+y^{-z})\,dy .
$$
Expansion of $y^z=\exp(z\log y)$ is justified here by exponential decay. For the constant term integrate each exponential. For the quadratic term integrate by parts, differentiating $(\log y)^2$. The results are
$$
u_0=\sum_{n\ge1}\frac{c_n}{n}e^{-cn},\qquad
u_2=\int_1^\infty\left(\sum_{n\ge1}\frac{c_n}{n}e^{-cny}\right)
                       \frac{\log y}{y}\,dy .
$$

The same procedure works at every order. For an arbitrary rational elliptic curve, standard algorithms applied to its equation supply the positive integer called the conductor in place of 389, the sign multiplying $y^{-z}$ and the coefficients at bad primes. At each order the integrand gains at most a fixed power of $\log y$. Exponential decay permits arbitrarily narrow enclosures. The function is not identically zero since the defining series tends to 1 as $s$ increases without bound. Thus some coefficient is nonzero. Give each index and precision a turn. Eventually an interval at index $b$ excludes zero, and no smaller index can do so. The running minimum then equals $b$. The search need never announce that it has reached its minimum.

[^series]: See [Stein, §§1.3–1.4](https://wstein.org/books/bsd/bsd.pdf#page=12). Here the discriminant 389 is squarefree. The singularity is a split node since the quadratic terms in translated coordinates give $Y^2=120X^2$ and $148^2\equiv120\bmod389$. Thus the conductor is 389. The sign is the product of two minus signs, at infinity and at the split node. See [Cowland Kellock and Dokchitser, Thm. 2.3](https://arxiv.org/pdf/2303.07883v1#page=5).

<!-- page -->

## A numerical interval and an exact zero

For the curve above the following enclosures include all errors, including the omitted tails.
$$
0.371891\le u_2\le0.387582,\qquad
-0.000004\le u_0\le0.000005.
$$
The first proves $b\le2$. The second permits both zero and nonzero values. Since the odd coefficients vanish, the possibilities left by the numerical evidence and the symmetry are $b=0$ and $b=2$.

**Obtaining the intervals.** Use the first 48 coefficients. They begin $1,-2,-2,2,-3,4,-5,0$. For $q$ an upper bound on $e^{-c}$ below one, the omitted series in either calculation costs at most
$$
\frac{2q^{49}}{1-q}.
$$
Indeed the usual point-count bound of Hasse and the prime-power recurrence give $|c_n|\le d(n)\sqrt n$, where $d(n)$ counts the divisors of $n$. For example, at a good prime the two roots of $X^2-c_pX+p$ have magnitude $\sqrt p$ by Hasse's bound. The recurrence expresses $c_{p^k}$ as the sum of the $k+1$ products of these roots of total degree $k$. Multiplication gives the divisor count, and the bad prime contributes only ones. Pairing divisors gives $d(n)\le2\sqrt n$. Thus $|c_n/n|\le2$. For the integral use also $\log y/y\le1$ for $y\ge1$ and $cn>1$ for $n\ge49$. Integrating each exponential from 1 supplies the extra factor $1/(cn)$.

For $u_2$ stop the integral at 32. Since $c>1/4$, the integral from 32 onward costs at most $8q^{32}/(1-q^{32})$ by the same geometric sum. On $[1,32]$ use intervals of width $1/64$. Bound each exponential by its endpoint values, reversing bounds under a negative coefficient. Bound $\log y$ by lower and upper sums for the integral of $1/y$ starting at 1. Multiply the resulting intervals by the bounds on $1/y$ and by the cell width, and sum.[^precision]

**Excluding small nonzero values.** A denominator theorem gives a separate restriction on how close the central value can come to zero. The ratio $L(E,1)/\Omega^+$ is rational with denominator at most 24, where $\Omega^+$ is the least positive real period.[^period] This period is the integral of the positive length element $|dx/(2y+1)|$ around the real component containing $O$. On the branch $2y+1>0$ from $x=1$ to $x=2$ the denominator is at most $\sqrt{33}<6$. This branch continues to infinity. Hence $\Omega^+>1/6$.

A nonzero $L(E,1)$ would have absolute value at least $\Omega^+/24>1/144$. The interval for $2u_0$ bounds its absolute value by $1/100000$. Thus $L(E,1)=0$ exactly. Even symmetry and $u_2>0$ now give $b=2$.

[^precision]: For reproduction, bracket $\pi$ by 3.14159 and 3.14160 and $\sqrt{389}$ by adjacent multiples of $10^{-6}$. Use alternating Taylor sums through degrees 11 and 10 to bracket $e^{-c/64}$. Round powers and signed terms outward in units of $10^{-16}$. The [finite computation](https://github.com/Protonk/Dovetail/blob/main/experiments/small.py) uses rational interval endpoints.

[^period]: C. Wuthrich, [Numerical modular symbols for elliptic curves](https://arxiv.org/pdf/1608.06423v2#page=4), pp. 1, 3–4, applied at the cusp zero. The required semistability holds because the only bad reduction is multiplicative.

<!-- page -->

## When the evidence is available

To measure the effect of the available inferences, fix a schedule for releasing the evidence. The dates specify when an observer receives each result, independently of the historical order of discovery. The first report is the largest number of independent points certified by the point search. The second is the least index for which the numerical calculation has returned an interval excluding zero. An inference from a theorem can establish the value of an integer without creating an entry in either report.

| Stage | New evidence | $(A_t,B_t)$ |
|:---:|:---|:---:|
| 0 | The two independent points | $(2,\text{blank})$ |
| 1 | Even symmetry and the positive interval for $u_2$ | $(2,2)$ |
| 2 | The interval for $u_0$ | $(2,2)$ |
| 3 | The upper bound from descent | $(2,2)$ |
| 4 | The period and denominator bounds | $(2,2)$ |

Both observers keep all the entries. They reason from the supplied inequalities, symmetry and stated theorems alone, with no further computations on the equation. A possibility left open by these rules means a pair of integers compatible with those statements. It need not be realized by another curve. One observer also has the theorem that for any elliptic curve over the rationals with $b=0$ or $b=1$, the rank equals $b$.[^low]

This observer can infer $b\ge2$ at stage 0, since either smaller value would contradict the two independent points. At stage 1 the analytic order is therefore settled. The rank could still be larger under the admitted bounds. At stage 3 the descent supplies the missing inequality. The observer can now certify that both entries were correct at stage 1.

The other observer has the rank at stage 3. The interval for $u_0$ still permits the analytic order zero. Stage 4 supplies the exclusion of small nonzero values. This observer can then certify the same last change at stage 1. Withholding the descent would leave both observers without an upper bound on rank under these rules.

**With OpenAI's Theorem 1.1 available from the outset**, both dates of certification move to stage 1 in this example. More generally, for every rational elliptic curve the accumulating reports satisfy
$$
A_t\le a=b\le B_t
$$
once the upper report is present. Eventual attainment guarantees a meeting, and the first meeting certifies both numbers. Conversely, a guarantee for every rational elliptic curve of eventual contact gives $b\le a$ for every curve. A guarantee for every curve against a strict crossing gives $a\le b$ for every curve. Both guarantees are needed for rank equality.

OpenAI uses this stopping rule to find the rank before computing a basis modulo torsion [in the proof of Corollary 16.9, pp. 892–893](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=892). When we can stop depends on the observations. For instance, give both observers rank equality at the outset and delay the positive interval for $u_2$ until stage 6. Keep every other release on schedule. By stage 3 both observers can prove the common value is two, using the points and descent. The upper report is still blank. Its first entry, and hence the first meeting, comes at stage 6.

The date of that meeting cannot be recovered from the final pair. The two schedules give the same curve, the same proof of equality and the same numbers. Recording the date when the pair first appeared preserves exactly the distinction between them.

[^low]: See [Wiles, p. 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) for the theorem in analytic orders zero and one.
