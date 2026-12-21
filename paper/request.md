# You write

20 December 2026 · Longer calculation for [Which Ten? §14, pp.65–66](which-ten.md#you-write) · [Who wrote the zero?](anonymous.md#can-we-arrange-matters-before-we-start) · [Inputs](request-inputs.md) · [First run](request-first.txt)

## Which envelope did you open first?

You are 47. You have just compared my departure with $X$ through 4. You got zero. You send that zero privately to 233.

Two envelopes come back. One contains the comparison made at 233. The other tells you who will write in the book. You know our rule. If the comparisons agree you write. Otherwise 233 writes. Whoever writes must enter their own original comparison. Both envelopes arrive on every start. You may open them in either order.

**Open the instruction.** It says “You write.”

What is in the other envelope?

It contains a zero. A moment ago you could have been looking at either of these departures on the twist by 118081. The labels are those on [p.54](which-ten.md#who-moves-first).

| Offset | Your comparison at 47 | Comparison at 233 | Who writes |
|---|---:|---:|---|
| $0$ | 0 | 0 | 47 |
| $6=P_2+P_3$ | 0 | 1 | 233 |

Even the opening at 263 would read zero in both cases. The instruction strikes out 6. Of the eight starts you had left, four remain, labelled $0,2,8,10$.

**Open the comparison first instead.** It says zero. That strikes out 6. You already know who will write before opening the instruction.

Take offset zero and come back by reflection. The entry, the fresh reading at 47 through 8, the opening at 263 and the return at 1321 are all zero. Hand me the whole journey, both envelopes, their contents and your name. Leave out the order in which you opened them. I can still give you both accounts of when you found out.

### Could we have used a different rule?

Call the original comparisons $A,B$, in order 47, 233. Let the reader have just the written bit $m$, the fresh $A$, the opening $s$ and the return mark $r$. For an offset $w=\sum w_iP_i$ the [four readings](which-ten.md#what-can-we-forget-together) give, modulo two,

$$
A=w_1,\qquad B=w_1+w_3,\qquad s=w_1+w_2+w_3+w_4,\qquad r=w_1+w_2+w_4+e.
$$

The reader must call $e$, zero for reflection and one for translation. All sixteen starts are available with either return. The writer is chosen before the walk. The name and the private exchange stay out of the record. Everyone knows the rule and its guarantee of a correct call.

It follows that $m=B$ on every start. Indeed if you write $A$ on a disagreement, add label 6 to the start. This preserves $A,s$ and reverses $B$. The comparisons now agree, so either writer will give the same $m$ as before. Exchange the return instructions and even $r$ agrees. The reader would have to give different answers to the same card. Conversely with $m=B$ the reader can call $e=m+A+s+r$.

So under **any** such rule, being asked to write tells you the comparisons agree. Say you know this when the comparisons agree on every start still possible for you. Immediately before you open the instruction, can you still supply a start fitting everything you have seen on which the comparisons differ? If so, the request teaches you that you agree. Otherwise you knew already. If you have seen just your own comparison and sent a copy of it, such a rival is always available. Adding 6 supplies one.

### What did 233 have to learn first?

Suppose we allow the two of you any finite conversation. You start with just $A$ and $B$ respectively. At each step the conversation so far specifies who speaks next. The speaker's comparison and the preceding messages determine the next message. Include any observable timing or choice of action among the messages. At the end 233 decides whether to ask you to write.

Stop just before an actual request. Here are four starts. All four even give the same opening mark.

| Offset | $A$ | $B$ |
|---|---:|---:|
| 0 | 0 | 0 |
| 3 | 1 | 1 |
| 5 | 1 | 0 |
| 6 | 0 | 1 |

If two pairs $(a,b)$ and $(a',b')$ fit the conversation so far, so does $(a',b)$. Take the messages one at a time. You can give every one of your answers from the second account. At 233 they can give every one of theirs from the first. The next speaker sees the same preceding messages at every step.

Now let $(a,b)$ be the actual pair. On $(a',b)$ the reviewer at 233 will issue exactly the same request. Both requests must be sound. Hence $a'=b=a$.

**Anyone who heard the whole conversation already knows your comparison before 233 asks you to write.** The reviewer at 233 also knows their own comparison. They must already know that you agree. You might be the last person in this conversation to find out.

---

## Make the request on the curve

Use the known points $K,T$ of [§11](which-ten.md#11-can-we-keep-47-fixed), with $T$ here denoting the point. Their classes are $P_4,P_1+P_4$. Thus adding $j(P_1)$ to a reference through 4 is the rational move $2(T-K)$. The [calculation](../experiments/request.py) starts from the slopes of the two points, reduces them and adds in the local groups.

| Prime | $2(T-K)$ | Multiplier through 4 | Contribution |
|---|---|---:|---|
| 47 | $(0,25)$ | 14 | $(39,0)$ |
| 233 | $(103,124)$ | 61 | $(48,0)$ |

At 233 keep the original comparison $B$. On receiving $A$ from 47, compare the same departure a second time with $X+j(AP_1)$. If $A=1$ the two possible reference marks $O,(48,0)$ exchange places. The new comparison reads $A+B$. On zero ask 47 to write. On one write the saved $B$. This is the operation of [p.54](which-ten.md#who-moves-first) put to a different use. Writing the temporary comparison itself would change the rules.

When the instruction is opened first we can dispense with the envelope containing $B$. To make even one such request using only these two reviewers, 233 still needs to hear from 47. With just $B$, every possible decision to ask 47 would also be made on a disagreement.

In the one-message trial there are four maps from $A$ to one bit, then sixteen maps from that bit and $B$ to a writer. Six of these 64 procedures succeed and sometimes ask 47. The first message must distinguish the two values of $A$. Either naming of the values works. The remaining choice is which nonempty subset of $(0,0),(1,1)$ gets a request. Ask 47 only on $(0,0)$, for instance. When 47 has a one, hearing “I write” from 233 tells them nothing about $B$.

## Withdraw one assumption at a time

**Let 13 issue the request.** A third reviewer reading the relative sign at 13 through 4 knows $C=A+B$ directly. Ask 47 on zero. The issuer knows the comparisons agree but may have no idea what either reviewer saw. Offsets 0 and 3 both give zero at 13 and reverse both individual comparisons. The argument about crossing conversations required that each message depend on one of the two private readings and the preceding messages. A test of $C$ can retain both diagonal pairs and exclude both crossed pairs.

**Let the reader see the signature.** Keep only the two reviewers. Have 233 ask 47 to write on $B=0$ and write personally on $B=1$. The name alone supplies $B$. With $A,s,r$ the reader can always call $e=A+B+s+r$.

On starts 0 and 5 the reviewer at 233 has exactly the same zero and sends exactly the same request. On 0 the request tells 47 that the comparisons agree. On 5 it tells 47 that they differ. In both cases 233 could issue it without knowing which. Erase the signature and try 5 with translation against 3 with reflection. Both give $(m,A,s,r)=(1,1,0,0)$.

### How long can 47 remain uncertain?

Keep the signature. Suppose you have been asked to write. Give me your $A$ and the opening $s$. I can tell you $B$ before the return, under **every** successful rule.

Indeed if two starts still fit and differ in $B$, bring each back with $r=0$. They need opposite instructions since $e=A+B+s+r$. Yet both books have your name, your entry $A$ and the same $A,s,r$.

If the writer is chosen using just $A,B$, we can dispense even with $s$. Every pair occurs with $s=0$, as in the table above. Whatever the opening will be, an invitation possible on that pair is possible with opening zero. Use the preceding argument there.

**Let 1321 choose.** Use the [departure comparison on p.51](which-ten.md#must-i-uncover-a-class),

$$
D=w_1+w_2+w_4=s+C,\qquad C=A+B.
$$

Ask 47 on zero and 233 on one. The name tells the reader $D$, so $e=D+r$. On starts 0 and 4 you see $A=0$ and get the same request. On 0 you agree with 233. On 4 you disagree. Now look at the opening. Since you were asked to write, $D=0$, so $C=s$. The opening reads zero on 0 and one on 4. Here your signature and the return suffice for the reader to call the instruction even if we cover what you wrote.

### Was it the prime that mattered?

Try any single nonconstant linear comparison of the departure. Let it choose the writer, one name for each value. Which comparisons guarantee the call and can leave you uncertain until the opening?

Use $A,s,C,w_4$ as coordinates. These recover $w_1=A$, $w_3=C$ and $w_2=s+A+C+w_4$. At fixed $A,s$ the invitation must settle $C$. If the comparison uses $w_4$ in these coordinates we can arrange an invitation with either value of $C$ by choosing $w_4$. If it omits both $w_4$ and $C$, again the invitation leaves $C$ free. This leaves just

$$
C,\qquad C+A=B,\qquad C+s=D,\qquad C+s+A=D+A.
$$

All four work. Only the last two leave $C$ unsettled when you know $A$ and have yet to see $s$. To you they differ by a bit you already possess.

We can do the last comparison at **809**. The unique root of $h$ is 665. Subtract it from $-40,-36,-32,-28$ as on p.49. The residues are $104,108,112,116$. Just the second and fourth are nonsquares, giving the row $0101$ on $W$. The group has order 840. The two places let us compare the same departures through 4 with the same reference $X$.

| Prime | Comparison | Multiply by | Possible marks |
|---|---|---:|---|
| 1321 | $D$ | 324 | $O,(826,0)$ |
| 809 | $D+A$ | 210 | $(492,659),(492,150)$ |

At 1321 inclusion from 4 to 16 multiplies a representative by four, followed on p.51 by multiplication by 81. At both primes multiplication by a quarter of the group order kills exactly the fourth multiples. The two marks come from the two classes above $L$. The row at 1321 vanishes on $L$ and the row at 809 takes value one. Hence in the first case doubling the marks gives $O$. In the second it gives the point of order two and the two marks are negatives of each other.

Cover the ordinates. At 1321 we can still send the request. At 809 both marks read 492.

### Count the change

The anonymous rules can ask 47 on any subset of eight agreeing starts, giving 256 rules. With signatures, fix $A,s$. This leaves two starts with $C=0$ and two with $C=1$. Among starts given to 47, $C$ must be constant within this group, as we just proved. Conversely such constancy suffices. The reader knows the rule, and on starts given to 233 the entry supplies $B$ directly. So choose nobody for 47, or a nonempty subset of one of the two pairs. There are $1+3+3=7$ choices independently for each of the four values of $(A,s)$. This gives $7^4=2401$ rules. The count permits a chooser who sees the start. Only three signed rules can be carried out by 233 from $B$ alone.

For a given $A$, how often can the invitation leave you uncertain? You must be asked at both openings with opposite values of $C$. Choose which opening gives zero and a nonempty subset of each pair. That gives $2\cdot3\cdot3=18$ of the 49 choices. Thus $49^2-31^2=1440$ signed rules leave you uncertain on at least one invitation.

## Replay

~~~sh
python3 -B experiments/request.py --start 0
python3 -B experiments/request.py --start 6 --turn T
python3 -B experiments/request.py
python3 -B experiments/request.py --signed
python3 -B experiments/request.py --signed --start 4
python3 -B -m unittest discover -s experiments -p test_request.py -v
lake build Client.Request
~~~

The [experiment](../experiments/request.py) enumerates the two orders and tests every choice of writer against the actual returns. In the [counts](request-first.txt) “can ask 47” counts rules issuing at least one request. A signed rule may give different conclusions for different values of $A$, so the last categories overlap. The [second trial](request-signed.txt) tries each linear comparison and finds 809. [Controls](../experiments/test_request.py) include the rational move, both possible reference marks, the reversal at 13 and the erased signature.

In [`Dovetail.Request`](../Dovetail/Request.lean), `on_receipt` tests a change in what a view determines. `issuer` tests the person making the decision. `cross` and `before` work for arbitrary finite lists of message conditions along a conversation. The [client](../clients/Client/Request.lean) uses the earlier `owes` theorem, checks both orders of learning, and gives the signed counterexample. Use `opening` and `two_inputs` to see when 47 can infer $B$ with a signature. The descent and the identification of the prime readings remain inputs from the paper.
