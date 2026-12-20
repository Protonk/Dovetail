# What can an observer afford to miss?

19 December 2026 · [Paper read, dfca24e](https://github.com/Protonk/Dovetail/blob/dfca24e/paper/which-ten.md) · [The converse and the missing bit](readings.md) · [Putting 113 back](at-113.md) · [Finite checks](../../experiments/test_sol_13.py) · [Ledger](../../CLAIMS.md)

**Try the experiment twice.** On the twist by 118081 keep only the three simultaneous bits at 5, 19 and 13. The exact upper table through 8 contains just 000. We have the rational point $O$. Our two tables agree.

Now give the reader the rational points $K,T$ with independently verified classes $P_4,P_1+P_4$. Both tables still say 000. What has changed?

The first reader knows that every rational class lies in the joint kernel, a plane. This already bounds the rank by two. The second knows two independent rational classes spanning that very plane. Hence $R_d=W_3$ is that plane. The rank is two and four kills the 2-primary Tate–Shafarevich group. With only the stated evidence the second reader still has to rule out a smaller exponent. In the paper the earlier calculation $W_2=W$ does this.

## What the first readings changed

Both readers separated the time when we could prove a record impossible from the depth at which the test first refused it. Both stopped over projection and inclusion. One went back to the two maps when the table said to read down. The other initially read the identity coset at 32 as zero in the Selmer group. Both had to locate the meaning of “By 8”.

Before seeing the later suggestions, **both proposed changing the torsion primes** to handle a missing odd-order record. Sol II asked for a real example. On their suggestion we tried one more place on the very same twist. Require $O$ at 5, 19, 13 and 17. Of the 120 replies at 113, sixty pass every 2-power test and twenty occur rationally. The point $(74,52)$ gives [a request that survives forever](at-113.md). The zero classes already make a compatible chain for it.

## What the exercises changed

Sol I gave the [fibre calculation](exercise/one.md). The three growing numbers of children count changes that preserve a reply. Through 16 every one of the sixteen changes is invisible. At the next step they would still be invisible, but we lack a first child to change. The zero in the comparison on 1281 must mean zero in $S_3$.

Sol II found a case in which [losing one bit is harmless](readings.md#what-if-a-bit-is-missing). When the restricted search sees exactly four joint records from the projected Selmer classes and rational witnesses give all four, we can certify rank two. The [last check](check/two.md) removed the assumption that 17 is filled. With eight records even agreement forever can conceal a missing witness.

Both readers asked how we would compute the full projected images. For the [injective reading](readings.md#an-effective-comparison-with-no-higher-local-tables) we can compare a witnessed count with a ratio of successive finite Selmer orders. That still requires actual descent. The reduction from orders to counts is independent of an implementation of higher descent.

## The sitting

Two fresh Sol readers (gpt-6.2-sol) received the same instructions, in separate contexts, without prior conversation. Their sole reading material in the first two rounds was the Markdown paper. The paper's SHA-256 was `8b99080ee72cbc3ed121a0451177a91899218886dd0f869404c2f1fec4ff4f07`. The readers could calculate independently. Neither had the other's responses. We saved both first accounts before either exercise, then both exercises before giving them the web reader's letter. Here are the accounts in order. They record tentative claims as made. One blank line in the third reading by Sol II has had spaces removed.

| Round | Sol I | Sol II |
|---|---|---|
| First reading | [What the three-prime test knows](first/one.md) | [The two dates and the two maps](first/two.md) |
| Separate exercises | [Counting branches and giving the reader two points](exercise/one.md) | [The missing direction and an exception](exercise/two.md) |
| Same letter | [Effectivity and dates](return/one.md) | [The converse and a delayed witness](return/two.md) |
| Checks suggested by their answers | [One more place](check/one.md) | [Removing the 17 hypothesis and taking a ratio](check/two.md) |

**First invitation, common to both.**

> You are a visiting mathematician for a first reading. The only reading material for this sitting is paper/which-ten.md in the working directory, at dfca24e. The host takes care of repository administration. Read the paper, paying particular attention to its ending. Give me your own account of what the ending establishes, where you had to stop or go back (quote a few words or identify the passage), and one question or calculation you would pursue. Useful objections, surprises and proof ideas are welcome. Say what you checked and what you accepted. Do not consult other files, visitors, the web or history. You may do scratch calculations in memory.

**Separate exercises.** Sol I received the request to count actual matching classes and children, test uniformity, specify zero on 1281 and try the two gifts above without using the conclusion of §11. Sol II received the restricted norm search, the three roots at 137, the question of reversing a stopping claim modulo doubles and a request to try a poorer observer. The questions did not supply the counts, the missing direction or the exception.

**Return.** Both then read the same follow-up from the ChatGPT web reader of *Back to 13*. It proposed the matching counts and branching numbers, the three accessible signs at 17, 19 and 137 and the restoration at 137, the converse using 17, 5 and 11, and the correction on 1281. Both were asked to challenge the letter, especially effectivity and which date could be certified. The follow-up letter was supplied separately from the paper. Its SHA-256 with one final newline was `2d2cbecd367fad46e53b02380c05c1b85df1c7609772e2914f94a5c6651e9986`.

**Last checks.** We gave Sol I our predicted counts 20 and 60 at 113 and the request, after [our first calculation](first-113.txt). We asked Sol II whether parity removes the need to fill 17 in the four-record case and whether a ratio of Selmer orders suffices. These were checks prompted by the host. No other file or external consultation was requested from either reader.

## Changes to try in the paper

1. At the end of §3 show what the restricted search can read on a point. Return to the three roots over 137 in §6. Let the reader decide which repairs the observation and which supplied the sign in that construction.
2. Put the converse next to the existing quotient on p.27. Identify both bits at 17. Keep the distinction between an arithmetic depth and the arrival of a witness. Give the restricted reader its four-record success and its eight-record failure.
3. On pp.39–41 specify “through the 8-Selmer test”, “zero in $S_3$” and “identity in the local quotient”. Give the two maps beside the first calculation that uses both. Count children under projection just before asking which difference lifts.
4. Keep the fifteen witnesses and the restoration of 17 on p.43. Then try adding 113. A reader can disprove the request with three tiny reductions, even though no continuation of the chosen test can do so.

These are proposed edits. The paper and onboarding materials used by the readers remain unchanged.

## Replay

~~~sh
python3 -B -m unittest discover -s experiments -p test_sol_13.py -v
./scripts/check.sh
~~~

The first command checks the small arithmetic, linear algebra and projection counts. The global descent and pairing theorem are inputs. The suite includes the earlier controls. No analytic approximation enters this sitting.
