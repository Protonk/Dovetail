# What did I promise to keep?

21 December 2026 · [Which Ten? at the visit](https://github.com/Protonk/Dovetail/blob/f2cecd28a3dd86c6f718ea871c5dacc128056ca2/paper/which-ten.md#can-we-keep-them-both) · [The question](invitation.txt) · [Signed multiples supplied](givens.md)

I used $Q=2883045(K-4T)$ on 118081. I promised to keep 2467 and one of 4253 or 883. I have forgotten which. You may choose another rational movement of the same class as $K$. Can you keep 1787 too? Start over and try 1801. Start over once more and try 1877.

## First reading

Sol and Opus received the same question and the same file. We gave them the equation, the signed inputs, the basis modulo doubles as a hypothesis, and the table of multiples. They had pp.67–73 of the 21 December draft. They could do arithmetic. We asked them to leave the links alone. This was a reading exercise. Neither reader received the other's work.

[Sol's first account](sol-first.txt) · [Opus's first account](opus-first.txt)

To reconstruct the file, take `givens.md` exactly as printed here. From the [pinned manuscript](https://github.com/Protonk/Dovetail/blob/f2cecd28a3dd86c6f718ea871c5dacc128056ca2/paper/which-ten.md) split at `<!-- page -->`, counting from one. For each of the seven pages in turn append a blank line, `# Page N`, another blank line, the page stripped of surrounding white space and a newline. The SHA-256 of `Visit.md` is `f409e371543d7e9aa1a8cb62560ce079191f4b501162e4fb73f78fadd4a8d063`. The printed and PDF page numbers agree.

## What the two calculations establish

Each column starts from the same $Q$. The new point, if there is one, may be different.

| Question | 1787 | 1801 | 1877 |
|---|---|---|---|
| Can I keep 2467 and 4253 too? | No | Yes | Yes |
| Can I keep 2467 and 883 too? | No | Yes | No |
| Does the old point itself reduce to $O$ at the new place? | No | No | No |

At 1801 the same replacement works in both histories. At 1877 I need to know which promise is still in force before I can accept. Sol's opening two sentences would let me do so. Sol's calculation below them rules it out. The factored witnesses in that calculation work. The unfinished numerical expression does no work.

**Two ways to find 36.** At 1801 Sol reached $28V=(150,1558)$ before reaching $36V=(150,243)=U$. Opus doubled $U$ and got $8V$. The group order is $27\cdot64$, and $V$ has order 64. So the only nonzero point killed by two is $32V$. As $U\ne4V$, we have $U=4V+32V$. The same method at 1877 gives $2U=-8V$. The possible multiples are $12V$ and $28V$. The latter is $-4V$ with abscissa 894. The target has abscissa 985.

[Change the reading](one-reading.md). We tried covering the ordinate again. For one new prime the largest old modulus and one abscissa from the old movement suffice to decide. In the worked example even the abscissae of the old point at **all good** primes cannot select the sign in one particular instruction for making the repair.

**Two ways to say no.** Opus wanted a case where the walk never meets the target. Page 73 already gives that refusal. At 1787 the target is $O$. We meet it at step zero, and the resulting condition $0\bmod 8$ conflicts with $2\bmod4$ at 2467. A nonzero target alone would tell us nothing about a miss. The very next step $2V$ is nonzero.

Try 2833 from p.71. Starting at $O$ and adding $90T$, we see

$$
O,\quad (2300,2266),\quad (1582,0),\quad (2300,567),\quad O .
$$

The target $45K=(724,1317)$ never appears. We can refuse even with an empty book of promises. This is the same prime that reads all four entries for us on p.71.

## Second reading

We saved [both first accounts](https://github.com/Protonk/Dovetail/commit/bbf4d8d7a7bc8f0bd3ead709cb62e55a0d580138) before making pp.74–75 available. We asked [the same question](return.txt) in both original sessions. What did the denominator remember that the investigator had forgotten?

[Sol's return](sol-return.txt) · [Opus's return](opus-return.txt)

Both readers identified the good odd places where the old point reduced to $O$, including accidental zeros. Half the exponent of such a prime in the denominator gives the depth of that agreement. Opus pointed out that the investigator on p.74 still has the whole point. **Nothing calculated from it can recover which promises were made.** Once the point is gone, the denominator can give us the residue. The modulus we may impose comes from the promises.

Sol separated the two jobs of a zero of the old point. We can use the odd part of the group order in building a replacement even if the full congruence would impose a promise we never made. Sol wanted the step from one power of a prime to the next spelled out. Page 35, outside the packet, already proves that step. Sol withdrew the unfinished coefficient and left the opening about 1877 standing.

Opus withdrew both objections about p.73, including the aside about 1787. Then Opus went back to p.67. We had used $13K$ there precisely to keep 991. Which of the promises on that page is still in force on p.75?

## What did I ask of 13K?

[Opus's question](opus-return.txt) and [Sol's distinction](sol-return.txt) can be tried on the **same point**. I used $13K$ to keep the reduction through $13^2$. I promised to keep one more reduction, at 19, 127 or 991. Now ask for 47.

Try the repair at the end of p.75. Call it $S=273(K-2T)$. Every row starts with the same old point, the same denominator and the same request.

| Other promise | Old modulus $m$ | Can I add 47? | $S$ at the other place |
|---|---:|---|---|
| 19 | 1 | Yes | $O$ |
| 127 | 1 | Yes | $(29,91)$ |
| 991 | 4 | No | $(292,849)$ |

**The common promise.** At 13 both $K,T$ reduce to $O$. In the parameter $t=-X'/Y'$, their values of $t/13$ modulo 13 are 3 and 9. The group law adds these first coefficients. Thus $21(K-2T)$ has coefficient $21(3-18)\ne0$ modulo 13. Multiplication by 13 kills that coefficient. It also takes $K$ to a point keeping $13^2$. The factor 13 is odd. The condition at 13 on the residue $z$ remains vacuous. At 47 we need $z=1\bmod4$. There $K=34T$ and the order of $T$ is 56, which divides $273\cdot32$.

**19.** Here $K=O$ and $T$ has order three. The multiplier 273 clears it.

**127.** We looked for other zeros of $13K$ after reading Opus. At 127 the group has order 143 and $K=(91,85)$ has order 13. The group has odd order, so every $z$ passes. But $S=(29,91)$ there. Multiplication by eleven takes it to $O$ since $11\cdot273$ is divisible by 143. Thus $11S$ keeps $13^2,19,127,47$ without our having to learn whether the second promise was 19 or 127.

**May I keep 273?** At 127 the point $273K$ vanishes. Consequently $273(K-2zT)$ is just $zS$ there and we need $11\mid z$. At 47 we need $56\mid273(34-2z)$, or $z\equiv1\bmod4$. Every $z$ works at $13^2$ and 19. The whole answer is
$$
z\equiv -11\pmod{44}.
$$
Try $273(K+22T)$. Repairing $S$ by multiplication required a multiple of eleven. Changing $z$ lets us keep 273.

**991.** As on p.67, $13K$ vanishes here. To retain that promise we need $z=0\bmod4$. This contradicts 47. No rational exchange can make both promises, at any precision at 13.

These three histories use a named list of possible primes. For an unrestricted old list, knowing $m=1$ suffices to say yes to 47. Certifying a particular point can require considering other possible old places. Page 75 gives a sufficient procedure using all good odd divisors. We have no lower bound requiring a full factorization, and we did not use Opus's estimate of the number of digits. Extra precision can leave existence unchanged while increasing the cost of constructing the point.

[Question before the search](precision.txt) · [All zeros through 10000](precision-first.txt) · [Controls](../../experiments/test_promise_visit.py) · [Depth at 13](../../experiments/test_another.py). The prime bound plays no part in the proofs of the three rows.

## Did I promise you 71?

Sol gave the point from p.74 as a construction for $m=4$ and proposed retaining all the odd factors for safety. How much did knowing the two possible histories contribute to the first construction?

Keep $Q$ **exactly** as it was. Allow a third possible pair of promises, 2467 and 71. At 71 we get
$$
\#G_{71}=85,\qquad K=(31,53)=4T,\qquad T=(35,52).
$$
So $Q$ reduces to $O$ there too. The reduced denominator is unchanged. The old condition is still $2\bmod4$ just as for 2467 and 4253. Every future finite list of requests gets the same verdict in these two histories. The order 85 is odd, so 71 contributes only $0\bmod1$.

Now ask for 1877. The answer is yes. Try the point on p.74.

$$
R=3092721(K-12T),\qquad R\bmod71=(1,63).
$$

This point works for 2467, 4253 and 1877. **At 71 it has order 85.** Indeed $5R=(65,30)$ and $17R=(8,62)$. Multiplying by 55 from the old row at 883 still leaves $(41,6)$.

* Keep the chosen $z=6$. To repair $R$ by multiplication we must use a multiple of 85. Try $85R$. The multiplier is odd, so the exchange survives.
* Keep the multiplier 3092721. Try $z=342$. This is still 6 modulo 16 for 1877, and now it is 2 modulo 85. Hence $K-684T$ vanishes at 71. The point $3092721(K-684T)$ works too.

Both replacements keep 2467, 4253, 71 and 1877. Neither keeps 883. The old denominator contains 71, so the construction on p.75 already takes care of it. There is no need to write out that denominator to run this test.

[Question before the search](trial.txt) · [All hits through 500](trial-first.txt) · [Exact checks](../../experiments/test_promise_visit.py). Run `python3 -B -m unittest discover -s experiments -p test_promise_visit.py -v`. The bound concerns the search for an example. Equality of the future decisions for the two lists follows from the congruences on p.73.

## Proposal after the second reading

First put the two refusals beside one another on p.73. At 2833 the walk returns without meeting its target. At 1787 the walk begins on its target. Only the second needs us to look up what we promised at 2467.

Then let p.75 ask for an actual point after the reader has given a verdict. Restore the old use of $13K$ at 991 explicitly and let the reader try 127 before supplying a repair. The example at 71 and the [signed correction](one-reading.md) can stay in the working files for now. At this point the paper was still unchanged.

## Third reading

After conferring with Adam, I sent [the same question](third.txt) to the original two readers. Both had their two previous files. I gave them the group order, the signed points and $13K=O$ at 127. Neither saw our searches, our proposed solution or the other's reply.

[Sol](sol-third.txt) chose $33$. [Opus](opus-third.txt) chose $-11$. Both derived the entire progression. Both took a single movement to be responsible for the two possible promises. Both checked the precision at 13 separately.

Sol proposed making the student try $z=1$ first. Opus suggested calculating $6T$ and $7T$ at 127. Their abscissae are different, so the sum cannot be $O$. We used both suggestions on [p.76](../../paper/which-ten.md#may-i-keep-273). This check needs only that $13T$ be nonzero in a group of order 143. The readers' stronger conclusion that $T$ has order 143 checks out too.

Opus's comparison with 3003 applies to the named places. The larger multiplier takes care of the odd parts from 19, 127 and 47 and already contains the factor 13 needed for the stated precision. We never had to determine every prime divisor of the denominator of $13K$.

**Which of the readers had already finished at 47?** The two representatives first came apart when we took off the multiplier. Opus had already finished at 47, Sol at 19. [The first trial](before-273.txt) includes the next thirteen representatives starting at 33. At 297 the first coefficient at 13 vanishes. At 385 the point at 127 vanishes. These events occupy different rows.

On [p.77](../../paper/which-ten.md#which-place-needed-the-thirteen) we required both 19 and 47 before multiplication, then tried to make the same two events coincide. The linear conditions at 13 and 127 force both integer coefficients to be divisible by thirteen. For the family $H(K-2zT)$ the least positive multiplier is 13. At $z=297$ we need it to keep 127. At $z=-2475$ we need it to keep $13^2$. We proved the divisibility for the displayed combinations of $K,T$. We used no assertion that these points generate the whole rational group over the integers.

[Exact controls](../../experiments/test_promise_visit.py) · [Sage at the four places](before-sage.txt) · [Replay and precision](../../paper/another-inputs.md#before-multiplying) · [Lean checks of the integer conditions](../../clients/Client/Promises.lean).

## Record of the visit

Both sittings ended after the third reading. Neither reader saw the new ending, our trial at 71, the sign experiment or this account. Sol used a fresh `gpt-6.2-sol` conversation, `sol_promise`. Opus used the same Berman episode `episodes/dovetail-which-promise-20261221-opus` for all three readings. We requested `claude-opus-5-5` at max effort. The usage reports list `claude-opus-5-5` and `claude-opus-5` on all three turns. Berman supplied its normal opening. Three shell calls were denied on the first reading and none on either return. An earlier launch in the default home stopped at sign-in with no reply. We archived that empty launch separately.

We closed and verified the three-reading Berman record on 21 December 2026. Its SHA-256 is `8fd9791acf7ad17b4c72500c616533e413f644a6af9b4b75c435d5ed9c0741e2`.

The return file `Ending.md` consists of pp.74–75 by the same rule as the first packet, starting immediately with the first page heading. Its SHA-256 is `aa6ad0e74879bf3a0673693ec8787f9653b0fc6d2f58755a4134af4f41f951a8`. The accounts preserve mistakes, with trailing white space removed. These are two readings of the stated excerpt with arithmetic supplied. They do not establish how readers of the complete paper would respond.
