# Which primes can the machine miss?

19 December 2026 · [Question and first runs](plan.md) · [My argument before the visits](before.md) · [Two readers](#three-questions-for-two-readers) · [Replay](#replay)

In the [graph census in *the master's tools?*](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/CHECKS.md#L129-L135) we cut an arc to get an entrance and an exit. A legal piece can already have an arc from exit to entrance. Putting a second copy back would give a forbidden parent. We can inspect every cut without ever seeing that piece.

Here is a machine with the same difficulty. Its output consists entirely of correct proofs of membership in a subgroup. **Which prime ideals have no parent?** We can answer this for every one of the forty cases in the descent. At 137 we can even arrange for the machine to print the correct rational prime repeatedly and miss two of its three positions forever.

## Two searches on the same field

Take $f(T)=T^3-T^2-64T+170$, $f(t)=0$, $\mathcal O_K=\mathbb Z[t]$. Write $P_{p,r}=(p,t-r)$ for a prime of degree one, and let $\lambda=[P_{2,0}]$, $\mu=[P_{5,0}]$. Use the [field calculation](../../paper/which-ten.md#2-a-restriction-on-every-rational-point) in *Which Ten?* through the discriminant. We take neither the class group answer nor the rank of the curve as an input.

A **slip** is an element $x$ with $|N(x)|=2^i5^jp$ for a prime $p>5$. It accounts for the unique prime over $p$ in $(x)$ by putting its class in $H=\langle\lambda,\mu\rangle$. For a second machine require $j=0$. Its target subgroup is $H_2=\langle\lambda\rangle$. All classes over 2 are in $H_2$, and the two over 5 are inverses.

Enumerating **all** algebraic integers eventually prints a given position exactly when its class is in the corresponding subgroup. The [two implications and the independent proof that $\mu\notin H_2$](before.md) explain how to certify a permanent omission. The converse need not supply a witness of any particular shape or size.

For the experiment restrict to $x=t^2+bt+a$, $|a|\le80$. The [source](../../experiments/parents.py) computes the norm, strips the allowed factors and finds the position by reducing $f$ modulo $x$. The caller independently schedules the primes and tries every residue. The [run](run.txt) counts all slips, including repeated visits to a position. There are 33 rational primes to check above 5. Eleven have no roots, thirteen have one and nine have three. This gives 40 positions.

| Allowed factors besides $p$ | Bound on $\lvert b\rvert$ | Slips | Positions reached | More from $(p)$ | Left over |
|---|---:|---:|---:|---:|---:|
| 2 and 5 | 5 | 116 | 38 | 1 | 1 |
| 2 and 5 | 6 | 139 | 40 | 0 | 0 |
| 2 alone | 6 | 53 | 17 | 0 | 23 |

**Two temporary absences.** In the first row, $(139,102)$ follows by multiplying the three primes over 139. The other two have slips. At $(101,68)$ there is no second linear prime. Increasing the bound supplies $t^2-6t+26$ of norm $80800=2^5\cdot5^2\cdot101$. The old induction also has $3t-2$ of norm $-2\cdot17\cdot101$. The answer about 101 depends on which proofs we let the reader use.

**Twenty-three permanent absences.** Factor the slips from the second row at 5. The [parity calculation](before.md#how-to-refuse-a-request-before-completing-the-census) gives the class modulo $H_2$. All 23 missing positions in the third row have the nontrivial class. This excludes even unrestricted algebraic integers for that search. The other 17 already have positive witnesses. At 137 the sole reachable root is 63. At 73 the two-prime search has a witness at 18 while the restricted search can never report it. These are 23 exclusions for one fixed field and one choice of allowed factors.

**The inventory can fail earlier.** In the [old routine](https://github.com/Protonk/Dovetail/blob/8cf6e05/experiments/descent_audit.py#L32-L55) I removed the key 37 in memory. The checks on the remaining entries ran, and even the counts 43 and 38 survived. Removing the key 73 instead gave 42 and 38. Providing 73 with an empty row was rejected. The archived transcript comparison detects both missing keys. The [comparison with a fresh schedule](../../experiments/parents.py) detects them without a previous transcript. An absent row, a verified empty row, a failed witness search and an excluded class now have separate evidence. None of these experiments changes the actual earlier results.

## A verifier that receives no root list

The [standalone verifier](../../experiments/cover_primes.py) takes pairs $(b,a)$ alone. The caller determines which primes are due and calculates the signed norms. It never needs a root of $f$. It reports rejected turns and outstanding primes separately, continuing after damage. A rejected item never pays an obligation. We use a clean replay for the certificate.

1. Minkowski gives the integer bound 152. Deal with 2, 3 and 5 as [before](before.md#what-can-the-norm-search-print). For every prime $5<p\le152$ test the norm of $t^p-t$ modulo $p$. A nonzero result says there is no linear factor, since $T^p-T$ has precisely the field elements as roots. A rootless cubic is irreducible, so $(p)$ is already prime and principal. This deals with eleven primes.
2. Where there is a root, the discriminant $468892$ is a nonsquare modulo $p$ in thirteen cases. Dividing $f$ by any linear factor leaves a quadratic whose discriminant differs by a nonzero square from the cubic discriminant. Thus there is just one linear prime, and one slip suffices. In the remaining nine cases the cubic splits completely. Two **different** positions suffice. These splitting tests use only primes away from the discriminant.
3. Compute each norm by the determinant of multiplication. After stripping all powers of 2 and 5 from its absolute value the residual integer must itself be a scheduled prime. The target exponent is therefore one. At a split prime retain the first checked slip $x$. A later checked slip $y$ hits a different position exactly when
$$
p\nmid N(x-y)\quad\text{or}\quad p\nmid N(x+y).
$$
Indeed the norms are products over the three residue fields. Equal zero positions force both norms to vanish modulo $p$. For distinct positions neither sum nor difference can vanish there. At the third position two nonzero values in odd characteristic cannot be both equal and opposite. No equality of signed norms is needed.

The 31 pairs in the code suffice. The test establishes membership in $H$ by ordinary ideal multiplication, so the conclusion is about the **whole** class group. It does not require the earlier linear-box induction or a class group table. Together with [the four residue tests](before.md#how-to-refuse-a-request-before-completing-the-census) this gives $\mathrm{Cl}(K)\simeq C_4\times C_2$.

**Why distinguish the whole group?** In the quotient by $H$ write the sole equation for the position over 101 as $e=0$. Hand on only $3e=0$ instead. The reduced equations modulo two give exactly the same bound. Modulo three the damaged presentation admits a free coordinate. Omitting the relation altogether leaves one coordinate free in both tests. The [control](../../experiments/test_parents.py) uses all 40 positions and the nine products. This is a statement about what the equations imply. We have constructed no extra class in the cubic. The reader gets the rows alone, with no opportunity to recognize and extract a cube.

## What one withdrawal costs

Use only these local rules. One form accounts for one position. At a complete split two different positions settle the prime. No new slips can be sought once the list is submitted.

* A shortest list has $13+2\cdot9=31$ forms. Each of the 13 single positions needs one and each split needs two. Removing any one of the displayed 31 breaks the certificate. Repeating all surviving forms cannot repair it.
* To survive any one withdrawal, every single position needs two reports and every split needs at least three. The minimum is $26+27=53$. The [supplement](../../experiments/cover_primes.py) adds one form per non-inert prime in this range. The three at each split occupy different positions. All 53 forms are distinct. After seeing the counts I enlarged the linear coefficient bound from 6 to 10 to get distinct second forms also at 101 and 149. The 53 for this certificate and the 53 in the restricted search above count different sets.
* Of the $\binom{53}{2}=1378$ pairs of removals, precisely $13+9\binom32=40$ break coverage. Both withdrawals must strike the same rational prime. Removing **every** report at a non-inert prime leaves that prime outstanding in all 22 trials. For an inert prime the caller settles the question without a report.

The bounds depend on the rule for using submitted evidence. A relation involving several new rational primes, a fresh search or an independent class group argument would change the problem.

## Three questions for two readers

| Same message | Sol | Opus |
|---|---|---|
| [Would you install this verifier?](invitation.txt) | [First reading](sol-first.txt) | [First reading](opus-first.md) |
| [Try 53 and allow a withdrawal](return.txt) | [Return](sol-return.txt) | [Return](opus-return.md) |
| [Two controls and the cost of continuing](check.txt) | [Final reading](sol-check.txt) | [Final reading](opus-check.md) |

I selected three equal-norm forms at 137 after seeing the repetitions in the small box. Their roots are $32,43,32$. The proposed test using only $p\mid N(x-y)$ to announce a repeat gets all three pairs right. I had found [the following failure](before.md#a-question-to-give-the-visitors) outside that box before either reading. Neither reader saw it in the first question.

Both identified the possible collision at a third root. Sol kept open whether it could occur with the extra condition on the signed integers. Opus said that condition could not help. Agreement modulo $p$ alone did not establish the latter claim. The example at 53 does.

| Slip of norm $+1696$ | At 1 | At 8 | At 45 |
|---|---:|---:|---:|
| $D=t^2-15t+56$ | 42 | 0 | 28 |
| $E=t^2-6t-6$ | 42 | 10 | 0 |
| $F=t^2+t-56$ | 52 | 16 | 0 |

$DE$ covers the split. $EF$ repeats one position. Both differences have norm divisible by 53. For $DE$ the two forms agree at 1 on the nonzero value 42. Both readers recommended keeping the zero position. The two-norm test above was my alternative. The position at 1 is also available at this same signed norm, via $t^2-8t+7$.

Opus had also equated a unique vanishing root with exponent one. The control $g=t^2+3t-57$ has a single zero at 1 and norm $53^2$. Sol lifted the common root to $1+53\cdot32$ modulo $53^2$. Opus reduced $f$ modulo $g$ to $5T-58$ and obtained the exact norm. The two checks agree.

On the second question Sol kept a capped count and a possible singleton index per position. Opus proposed marking the history safe as soon as a repeated position had company. In $DEE$, withdrawing the first turn leaves only the position 45. Opus corrected both claims on the third question. The first answers stand as received.

## How much must survive?

Fix a split prime. The alphabet consists of its three verified positions, all available, in any order with repetitions. Each turn asks whether two different positions have occurred. With no withdrawals an ordinary receiver starts empty, then remembers one of three names until it can say yes forever. Five states including startup, four reachable after startup. These counts include the answer itself.

Give the examiner one more question. May I remove turn $i$ from the history and ask for the answer without it? The number is valid and the query leaves the history intact. Sol and Opus both distinguished $n$ histories by the location of one exceptional position. Each returned the following exact refinement when challenged. At any common length $n\ge3$ the counts are

| History | If play ends now | If any common continuation is allowed |
|---|---:|---:|
| All one position | 1 | 3 |
| Two positions with a single exception | $n$ | $3n$ |
| Every withdrawal leaves two positions | 1 | 1 |
| **Total** | **$n+2$** | **$3n+4$** |

The middle row needs the exceptional turn. Its name can be forgotten. If play continues, remember the **majority** name. Another copy of it keeps the same turn vulnerable. Either other name makes all withdrawals safe for ever. Compare $DEE$ and $EDD$. They answer every immediate withdrawal alike. Append $E$ and ask to withdraw turn 1. The first now fails and the second succeeds. The same argument separates any two majorities. For two different constant histories, append the name of one and ask the ordinary question.

These are counts **at a common length**. The [receiver](../../experiments/withdraw.py) stores the length while a run is constant so it can date the first exception. It stores an ordered pair if the first two positions differ. From length three a single exceptional index and the majority name suffice until it reaches the permanently safe state. The memory grows on the order of $\log n$ bits, since the $n$ exceptional turns must be distinguishable. There is no outside clock or replay. The [finite check](withdraw-run.txt) compares every history of lengths three through eight with direct deletion and distinguishes continuing states with at most one additional letter. The argument for all lengths is the one above. The setting follows [§12c](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#12c-the-closing-matching) and [§31d.11](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#31d11-how-much-must-they-remember-to-pass).

## Replay

~~~sh
python3 -B experiments/cover_primes.py
python3 -B experiments/parents.py
python3 -B experiments/withdraw.py
python3 -B -m unittest discover -s experiments -p test_parents.py -v
./scripts/check.sh
~~~

The first command needs only its own file and the Python standard library. The second reproduces the [named positions and signs](run.txt). The third reproduces the [state counts](withdraw-run.txt). The tests compare the three norm calculations, remove each row and each root, perturb labels, run the smaller searches, substitute the same signed norm at 137, enlarge the box and check the examples above. All finite calculations use integers. The arithmetic implications use ideal factorization, Minkowski's bound and Dirichlet's unit theorem as in the [paper](../../paper/which-ten.md#how-many-directions-can-the-cubic-allow). These are written proofs with executable checks. There is no new Lean theorem or conclusion about analytic vanishing.

## Record of the visits

Sol (`gpt-6.2-sol`) worked in a fresh native Codex conversation. Opus (requested `claude-opus-5-5`) worked in Berman episode `episodes/dovetail-parents-8yadrwox`, three sittings in one native session. The CLI usage records include `claude-opus-5-5` and `claude-opus-5`. The closed record verified with SHA-256 `252916c0a689b5baff137c87a6efd908363d958eec3955e2dae206025400b637`. No denials or limitations were recorded. Berman supplied its usual opening and a checkout of `8cf6e05` without the private library. The checkout stayed clean.

The mathematical instructions were identical in each round. Both were asked to use only the messages, without tools. Each saw its own previous replies and no account from the other. Neither received the working notes. The surrounding systems and permissions differ. [First replies](https://github.com/Protonk/Dovetail/commit/6654b39) and [second replies](https://github.com/Protonk/Dovetail/commit/732e29d) were preserved before the next questions. These are two readings, with the final controls chosen in response to them.
