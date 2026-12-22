# Which piece of string did you lose?

22 December 2026 · [Before the replay](before.md) · [First results](first.txt) · [Exact calculation](../../experiments/string_cuts.py) · [Rocq](../../Dovetail/StringCuts.v)

I gave the maker nine units. Each time she shortened my string I asked her to give me the piece she had cut off.

I kept two envelopes. If the new string reached on the roll I put the piece in the left envelope. Otherwise I put it in the right. I have eleven replies from [the first word](../lantern/second.txt).

~~~text
1 0 11 0 1 000 1 0
~~~

Without knowing anything about the rest of the book, how closely can I estimate the amount of string the left envelope will eventually contain? Will you let me write any estimate I like? Or will you insist that I hand you a possible book?

## The part still on the spool

Number visits from one and start with $s_0=9$. The announced instrument at $i$ has length $s_i=8+16^{-i}$. The maker cuts off

$$
w_i=s_{i-1}-s_i=15\,16^{-i}.
$$

Use a fresh model of the same two envelopes if the maker gives you a new string each time. The quantities are lengths in the original units. We assume exact cuts and use the declared lengths. Let $b_i=1$ mean that the roll reaches. The fold always reaches. We use the freedom of the two meshes in [the word construction](../lantern/README.md#a-moving-question). Every continuation is available. An effective author needs a way to supply its letters.

A run of ones from $a$ through $z$ pays $s_{a-1}-s_z$. The run can be open at $z$. This prices the part already seen. The next piece might go in the same envelope.

Write $P_N,Q_N$ for the lengths in the two envelopes and $W=16^{-N}$ for the excess over eight still on the spool. Then

$$
 P_N+Q_N+W=1,\qquad
 P_N\le X(b)=\sum_{i\ge1} w_i b_i\le 1-Q_N.
$$

Both ends of this interval are possible. Continue with nothing but zeros or nothing but ones. For the eleven replies the endpoints in hexadecimal are $0.\mathrm{F0FF0F000F0}$ and $0.\mathrm{F0FF0F000F1}$. Their difference is exactly $1/17592186044416$. Only the lower endpoint has a terminating expansion in the allowed digits. Use an infinite string of F's after the eleven recorded places to get the upper one.

The choice of scale came from the maker. This is a version of the [Cantor set construction](https://links.uwaterloo.ca/pmath370docs/week8.pdf#page=7) with digits $0$ and $15$ in base sixteen. In binary, a leading one followed by zeros and a leading zero followed by ones can name the same number. Here they are separated by a gap.

## Where can the estimate live?

Subtract $P_N$. On the next reply, the possible totals land in two smaller intervals.

| Next reply | Least addition | Greatest addition |
|---|---:|---:|
| Short | $0$ | $W/16$ |
| Reaches | $15W/16$ | $W$ |

Each interval has further gaps. Its endpoints are available.

* **Any real number.** The midpoint has worst absolute error $W/2$. No number is closer to both extreme completions.
* **A possible diary.** The midpoint has been removed. The best error is $15W/16$. Choose a zero and then all ones, or a one and then all zeros. Either inner endpoint works. Whichever side you choose, the far end of the other interval is at least that far away.

Requiring a witness multiplies the best guaranteed error by $15/8$. These are worst cases. There is no probability distribution on diaries.

## Give me an author to escape

In [Cantor's diagonal argument](https://sites.pitt.edu/~jdnorton/teaching/paradox/chapters/Infinity_sets/infinity_sets.html), a list of binary sequences gives a new sequence by flipping the entry in position $i$ of the $i$th sequence. Here the flip also gives a numerical guarantee.

Suppose two diaries first differ at $i$. They differ by $15\,16^{-i}$ at that letter. Even spending the entire remaining $16^{-i}$ against it leaves

$$
 14\,16^{-i}\le |X(b)-X(c)|\le16\,16^{-i}.
$$

Opposite constant tails attain both extremes. A difference at $i$ without agreement before it still gives the lower bound. An earlier disagreement can only raise that lower bound. Thus the flipped diary stays at least $14\,16^{-i}$ away from entry $i$ of **any** list. The first $N$ flips exclude the first $N$ entries with a margin of at least $14\,16^{-N}$, whatever happens later. The bound tends to zero. A list of all eventually zero diaries is dense among the coded values, so a single positive margin against every entry cannot be promised.

The lantern gives two lists at once. Let $T_{ij}$ denote the answer on roll $i$ to string $j$, including hypothetical requests for strings yet to be issued. Every earlier string reaches. Even the next string falls short because, for $r=16^{-i}$, its squared excess over 64 is $r+r^2/256<9r$, below the least squared excess of either roll. Hence

$$
 T_{ij}=1\ (j<i),\qquad T_{ii}=b_i,\qquad T_{ij}=0\ (j>i).
$$

Row $i$ begins with $i-1+b_i$ ones. Column $i$ begins with $i-b_i$ zeros. Their sum is $2i-1$ and their difference is $2b_i-1$. The **right envelope** holds the code of the flipped diagonal. The decision about piece $i$ excludes both row $i$ and column $i$ with the same guarantee. The physical measurements can be made in any order if the two desks keep the models. The hypothetical extra requests play no role in making the envelopes.

## Which errors does this buy?

**Squared heights.** Compare the two allowed choices at the same visit $i$. Put $k=4^i$, $n=3k$, $a=6(1-\cos(\pi/n))$ and $q_i=(ka)^2$. From the [original bounds](../lantern/README.md#what-is-certified-on-a-mesh), with $r=16^{-i}$,

$$
 9r\le q_i\le (100/9)r,\qquad
 J_i(1)^2=64+q_i,\quad J_i(0)^2=64+4q_i.
$$

A mismatch costs $3q_i$, between $27r$ and $(100/3)r$. Even the largest possible difference on any later visit is at most $(100/48)r$. Consequently the **first** differing letter gives the unique largest difference in squared heights. For $D=\sup_j |J_j(b_j)^2-J_j(c_j)^2|$ we have

$$
 \frac{27}{16}|X(b)-X(c)|\le D\le\frac{50}{21}|X(b)-X(c)|.
$$

This uses six and eight in the ordinary units. The constants are sufficient. No optimality claim for them. A shared prefix of length $N$ alone gives $D\le(100/3)16^{-(N+1)}$.

**A misread string.** If the error in the signed difference between roll height and string length is at most $(11/36)r$ in absolute value, either choice still gives the right letter. Indeed the shorter roll is strictly below $8+(25/36)r$ and the longer strictly above $8+(47/36)r$. This is one combined allowance. A shortening by $r/2$ already loses the one. With only an absolute error bound independent of the visit, the gap can eventually fall inside the uncertainty. Uncalibrated errors in the lengths of the saved pieces themselves would require their own budget.

**Counts.** Two authors who complement every letter differ on just $N$ of the $N^2$ entries of the first square. They disagree at every diagonal position. After any fixed prefix, all future guesses of a deterministic reader can be defeated by recursively choosing the opposite reply. The count of later mistakes need have no upper bound, even if the length at risk is tiny.

**Dates.** Retain a one at visit 1. Allow at most one more. Compare permanent silence with an extra one at $j>1$. Their values differ by exactly $15\,16^{-j}$, while the last agreement moves by $j-1$. At $j=13$ that is $15/4503599627370496$ of a unit for a move of twelve visits. A second one certifies its date on receipt. Absent that receipt, any finite prefix with only the first one is compatible with an arbitrarily late second one. See [the program version](../lantern/README.md#a-moving-question) for the distinction between a diary and an author's code.

The maker has supplied a particularly simple pair of counters here. The left total $P_N$ increases weakly, the unused part of the unit after paying the right envelope $1-Q_N$ decreases weakly, and the width is known before a single letter arrives. On this promise

$$
 X=15/16 \quad\Longleftrightarrow\quad\text{visit one was last}.
$$

A later one puts the lower endpoint strictly above $15/16$ on the day its receipt arrives. While all later replies are zero the lower endpoint stays exactly there. The upper endpoint stays strictly above it at every finite visit. For the bounded simulations in the program experiment, deciding equality to this **one fixed rational** would decide nonhalting. Any requested positive absolute accuracy is available by simply reading far enough. The promise narrows the set of possible totals. The two optimal errors above were for unrestricted tails.

## The earliest missing cut

Suppose some individual replies were lost. The reader knows which ones and sees no extra timing or run information. Let $U$ be the nonempty set of missing positions, including the unobserved future. Translate by the known contributions. Put

$$
 a=w_{\min U},\qquad u=\sum_{j\in U,\ j>\min U} w_j .
$$

We have $u\le a/15$. The unresolved sum lies in $[0,u]$ or $[a,a+u]$. All four endpoints can be attained by filling the missing replies. The best unrestricted numerical error is $(a+u)/2$. The best error with a compatible diary is exactly **$a$**. One way to attain it is to put a one at the earliest missing position and zeros at all other missing positions. For the lower bound, flip just that first missing bit in any proposed compatible diary. The resulting rival is still compatible. With no missing reply both errors vanish.

This proves that for a budget of $N$ individual tests on the table, asking for the first $N$ diagonal entries is optimal for both errors. Every off-diagonal answer is already fixed. The first $N$ weights are the largest, and any skipped one is larger than the whole later remainder. Adaptation cannot help since the same argument applies at each resulting transcript. A host who announces the eventual length of a run, or allows a new instrument or a reading of total saved length, has changed the experiment.

To check every finite pattern of erasures through length nine, fix the tail and translate out the common replies. The following control gave 1,022 patterns and 29,523 completions.

~~~sh
PYTHONPATH=experiments python3 -B - <<'PY'
from fractions import Fraction as F
from itertools import product
from string_cuts import width
cases = completions = 0
for n in range(1, 10):
    for missing in product((False, True), repeat=n):
        # The fixed replies add the same constant to every candidate.
        gaps = [15*width(j) for j, unknown in enumerate(missing, 1) if unknown]
        totals = [F(0)]
        for w in gaps:
            totals += [x+w for x in totals]
        extent = max(totals)
        mid = extent/2
        assert max(abs(mid-x) for x in totals) == sum(gaps, F(0))/2
        assert min(max(x, extent-x) for x in totals) == max(gaps, default=0)
        cases += 1
        completions += len(totals)
print(cases, 'erasure patterns,', completions, 'completions')
PY
~~~

## What is checked?

[Rocq](../../Dovetail/StringCuts.v) indexes the first letter by zero. Its index $n$ on a partial sum counts letters already seen. It constructs a unique reading of each infinite diary, proves the two optimal prefix bounds, a quantitative diagonal exclusion, the cost of a run, and the exact effect of a single changed letter. It also checks the margin and the comparison with squared heights given the stated bounds on $q_i$. The trigonometry, erasures and adaptive budget argument are on paper.

The existence proof constructs a real from the rational upper bounds of the partial sums. It uses the existing countable decision principle `sig_forall_dec` and functional extensionality of the standard real library. At $15/16$ the question “is this rational an upper bound for **all** the partial sums?” already asks for the missing bit. The classical proof supplies no terminating program for that decision. Computing the two finite envelopes needs only the received bits and rational arithmetic.

[Replay](../../experiments/string_cuts.py) and [controls](../../experiments/test_string_cuts.py) use Python fractions. They inspect both options at the first 100 visits against the first 100 strings, all 1,022 nonempty words through length nine and all 174,251 unordered pairs of the same length in that range. For pairs we compare the entire enclosing intervals, including the tail budget beyond the tested places.

~~~sh
python3 -B experiments/string_cuts.py
python3 -B -m unittest discover -s experiments -p 'test_string_cuts.py'
./scripts/connections
./scripts/check.sh
~~~
