# One positive measure for all 49 frequencies

23 December 2026 · [Original reader](README.md) · [Normalization and analytic bounds](arithmetic.md) · [Triple calculations](joint.txt) · [Square calculations](squares.txt)

The [recorded bins](positive.txt) arrive in file order. Each entry $k$ certifies at least one positive zero ordinate in the open interval $(k,k+1)/10^6$. Here are the **first prefix lengths** at which just one assignment of eight local traces remains, with all calculations for that prefix available.

| Traces given at the outset | 98 separate inequalities | Add all signed triples | All squares through degree 49 |
|---|---:|---:|---:|
| $a_{13}=a_{17}=-6,\ a_{19}=-8$ | 38 | 33 | 14 |
| None | 168 | 112 | 44 |

The assignment in all six cases, in prime order $2,3,5,7,11,13,17,19$, is
$$
A=(-1,-3,-4,-5,-6,-6,-6,-8).
$$
The earlier [minimum selection of 102 bins](arithmetic.md#why-101-cannot-work) concerns arbitrary selections with the separate inequalities. The new dates concern prefixes with more inferences allowed. All dates count information supplied. A proof that those bins were valid or that an earlier prefix sufficed can arrive later.

## What is available

Keep the conductor $N=234446$, modularity and GRH for each proposed elliptic curve over $\mathbb Q$. Supply only the positive intervals and any indicated traces. No assumption about missing entries, completeness through a height, independence, simplicity, the sign or the central order is needed. The input bins are distinct. Their widths are fixed. There is no use of a rank assertion.

At 2 allow $\pm1$ by multiplicative reduction. Elsewhere in the list allow every integral trace with $a_p^2\le4p$. These are formal rows. Excluding a row excludes every curve satisfying the hypotheses with those traces. A surviving row need only pass the declared tests.

Write
$$
W(t)=\frac{\sin^6(t/9)}{(t/9)^4},\qquad W(0)=0,\qquad
\theta=t/20,\qquad z=e^{i\theta}.
$$
Count each pair $\pm t$, with multiplicity, as mass $2W(t)$ at this angle. GRH makes the angles real. The decay of $W$ and the zero count give finite total mass. Work in units of $10^{-12}$. The [explicit formula calculation](arithmetic.md#conditions-and-units) encloses the moments $m_j=\int\cos(j\theta)$ for $0\le j\le49$. The mass $m_0$ is in a common interval $[L_0,U_0]$ because the support ends at $2/3<\log2$. For $j>0$ the moment is $C(G_j)-A_j$ in the notation of that calculation. All shifted supports end before $\log23$. The powers $4,8,9,16$ are included as well as the primes, with $c_9=a_3^2-6$. No tail of unseen ordinates is discarded.

Each old upper slack $S_{\pm j}$ is an upper bound on $m_0\pm m_j$ less the sum of the certified debits for that sign. Equality passes. These are the entries returned by [the original reader](../../experiments/zero_reader.py). At cut zero,
$$
L_0-S^0_{-j}\le m_j\le S^0_{+j}-L_0.
$$

## Subtracting a common mass

In each bin let $t_i$ be its midpoint and $\epsilon=1/(2\cdot10^6)$. Use a lower bound for $|\sin(t_i/9)|$, subtract $\epsilon/9$, and take the positive part. Denote the result by $b_i$. A common lower mass for one pair, in the same integer units, is
$$
\lambda_i=\left\lfloor
   2\cdot10^{12}\frac{b_i^6}{((t_i+\epsilon)/9)^4}\right\rfloor .
$$
The sine is 1-Lipschitz and the denominator is greatest at the right end. The implementation rounds the radius upwards in the trigonometric units $10^{-60}$. The same reasoning gives a lower bound for $1\pm\cos(j\theta)$ by subtracting $j\epsilon/20$ from a lower midpoint bound and clipping at zero. The [joint replay](../../experiments/zero_joint.py) verifies that every old debit is at most $\lambda_i$ times this last bound.

Deduct $\lambda_i$ once at the **true angle** of one pair in each supplied bin. The residual measure $R$ is positive. It contains the excess mass of those pairs and every other occurrence. In particular,
$$
R(1)\ge L=L_0-\sum_i\lambda_i,\qquad
R(1\pm\cos(j\theta))\le S_{\pm j}.
$$
The lower mass here depends on the specific amount deducted. Subtracting the full unknown mass while retaining this $L$ would invalidate the argument.

## Three frequencies

For $1\le j<k\le49$ and $s,u\in\{-1,1\}$, expand a single square. The three cosine coefficients are $2s,2u,2su$ at indices $j,k,k-j$. When indices coincide add their coefficients. Since the constant is three,
$$
0\le R\bigl(|1+s z^j+u z^k|^2\bigr)
\le 2(S_{sj}+S_{uk}+S_{su(k-j)})-3L .
$$
A test fails only for a strictly negative upper bound. There are $4\binom{49}{2}=4704$ signed choices, including permutations of the same inequality.

At line 37 with the three disclosures, the [original alternative](seven.md)
$B=(-1,-3,-3,-4,-6,-6,-6,-8)$ has positive slack in all 98 separate tests. At $(-6,+32,-26)$ the new upper bound is
$$
2(73123755503+55788433282+6396526521)-3(224959978394)
=-404262504570 .
$$
Thus B is already excluded before any of the seven further receipts. Those receipts retain their original meaning for the reader using separate tests alone.

For the first dates, [the full enumeration](joint.txt) gives the following controls. At 33 the old tests leave 13 rows. At 112 they leave five. Each row other than A has a strictly negative triple. The replay also verifies two survivors on **every** shorter prefix, without assuming that rounding preserves monotonicity of the new bounds.

| Rival obtained from A | Last prefix passing | Least bound there | Least bound one line later |
|---|---:|---:|---:|
| Change $a_{11}$ to $-5$, with disclosures | 32 | 97012146517 | $-43286970288$ |
| Change $a_{19}$ to $-7$, without disclosures | 111 | 7573078 | $-29721784$ |

For the old tests the slacks decrease weakly. The two rows at 37 and the two at 167, followed by the singletons at 38 and 168, suffice to date the old verdicts. The triple dates are for the displayed bound with the specified outward arithmetic.

## All squares through degree 49

For each row allow every test
$$
q(\theta)=\left|\sum_{i=0}^{49}h_i z^i\right|^2
  =a_0+\sum_{j=1}^{49}a_j\cos(j\theta),\qquad h_i\in\mathbb R.
$$
In this section $a_j$ are coefficients of $q$. They satisfy
$$
a_0=\sum_i h_i^2,\qquad a_j=2\sum_{i=0}^{49-j}h_i h_{i+j}\quad (j>0).
$$
The only requirements beyond the supplied traces and bins are the row's 50 moments and positivity of the remaining mass. A row can be excluded if no placement of one pair in each bin with its full weight leaves nonnegative integrals of all these squares. The omitted part is otherwise unrestricted.

**Sufficiency.** For the total integral use the upper moment endpoint for a positive coefficient and the lower endpoint for a negative one. For a bin centred at angle $b=t_i/20$, put $\delta=1/(40\cdot10^6)$. Charge at least
$$
\left\lfloor\lambda_i
\max\left(0,q(b)-\delta |q'(b)|
       -\frac{\delta^2}{2}\sum_{j=1}^{49}j^2|a_j|\right)\right\rfloor
$$
with the first term bounded downwards and the derivative magnitude upwards. Taylor's inequality applies throughout the bin because the sum bounds $|q''|$. The signed derivative is enclosed before taking the absolute value. The sine multiples use the same recurrence as the cosine multiples, starting at $0,\sin b$. Interval products and rounding use the [original arithmetic](../../experiments/zero_weights.py). Reject if the sum of lower debits strictly exceeds the upper total.

The [nine integer vectors](../../experiments/zero_square_reader.py) were selected retrospectively using numerical eigenvectors. The reflection sign and first 25 entries determine each entire vector. Only the recorded integers and rational bounds enter the proof. Applying them in order gives the [following counts](squares.txt).

| Cut | Disclosures | After separate tests | After successive squares |
|---|---|---:|---|
| 14 | Three | 18018 | 12043, 3293, 830, 1 |
| 44 | None | 124 | 79, 59, 57, 25, 1 |

**Sharpness.** A single choice of phases must work for every square. To exhibit one, place one pair at each bin midpoint and deduct its **full** mass $2W(t_i)$. Enclose the remaining cosine moments $r_0,\ldots,r_{49}$ by subtracting interval products, including the unit conversion. For this part the midpoint is an admissible placement for a rival. Charging a midpoint to exclude a rival would require evidence that the true pair was there.

For $0\le i,j\le49$ put $M_{ij}=r_{|i-j|}$. The integral left for any square is $h^{\mathsf T}Mh$. The [replay](squares.txt) certifies positive definiteness at each of these cuts.

| Cut | Disclosures | Row |
|---|---|---|
| 13 | Three | $(1,-3,-4,-4,-5,-6,-6,-8)$ |
| 14 | Three | A |
| 43 | None | $(-1,-3,-4,-5,-6,-6,-6,-7)$ |
| 44 | None | A |

Here is the check on the entire interval matrix. Let $C$ and $D$ be the matrices of midpoints and radii. For every real $h$, symmetry and $2|h_i h_j|\le h_i^2+h_j^2$ give
$$
h^{\mathsf T} M h \ge h^{\mathsf T} C h-\sum_i h_i^2\sum_j D_{ij}.
$$
Twice the lower matrix has integer entries. Fraction-free elimination checks 50 positive leading principal minors in each case. At each step the next matrix has entries $(p x_{ij}-x_{i0}x_{0j})/p_{\rm prev}$ for $i,j>0$, where $p=x_{00}$ and the initial previous pivot is one. The divisions are checked exactly. Each step is a positive multiple of a Schur complement, proving strict positivity.

There is even a common positive measure for the residual moments. Take vectors $e_0,\ldots,e_{49}$ with Gram matrix $M$ in a complex space. The shift $e_i\mapsto e_{i+1}$ for $i<49$ is isometric by the constant diagonals. Extend it to a unitary operator by matching orthonormal bases of the complements. At each eigenvalue put the squared length of the projection of $e_0$ onto its eigenspace. By the spectral theorem the real parts of the first 50 moments are $r_j$.

Shorter prefixes add back positive contributions. Thus both the rival and A pass every square on every earlier prefix. The rival measures need not arise from zeros of any elliptic curve. Arithmetic requirements on such a measure, additional frequencies, or different observations are outside this lower bound.

## A reader with only the packet

The [reader](../../experiments/zero_square_reader.py) needs only [the original reader](../../experiments/zero_reader.py), [the weight calculations](../../experiments/zero_weights.py) and the lines handed over on standard input. The public lists are fixed in advance. It applies all nine to either packet. It has neither a reference row nor a path to the full record. The host supplies any disclosed traces on the command line.

~~~sh
head -n 14 reports/zero-editor/positive.txt | python3 -B experiments/zero_square_reader.py --keep 13=-6 --keep 17=-6 --keep 19=-8
head -n 44 reports/zero-editor/positive.txt | python3 -B experiments/zero_square_reader.py
~~~

Each command returns the same single row. Decrease either count by one to see a rival. The [isolated test](../../experiments/test_zero_joint.py) copies just the three programs to an empty directory for all four runs. The fuller replays below belong to the host. They consult the reference rows to check the results and prove the obstructions.

## Replay

From a plain checkout use Python 3 without optimization. The programs also run by absolute path from other directories. No additional packages, network, private files or Git history are needed.

~~~sh
python3 -B experiments/zero_joint.py
python3 -B experiments/zero_squares.py
python3 -B -m unittest discover -s experiments -p test_zero_joint.py -v
~~~

Both readers exit 0 for a nonempty set of formal survivors, 1 for inconsistent data or assumptions and 2 for invalid input. A singleton still needs the stated arithmetic premises to identify the row of a curve.

The [tests](../../experiments/test_zero_joint.py) reproduce both logs, compare the separate bounds with the earlier reader, check the coefficient expansion at three phases, and exercise duplicate bins, a bin crossing a sine zero and failures of strict matrix positivity. These are finite arithmetic checks. The analytic derivation and the positive measure arguments are given on paper.
