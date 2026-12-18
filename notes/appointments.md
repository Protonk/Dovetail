# What changes on Thursday?

18 December 2026 · [Audit](without.md) · [Arithmetic input](counts.md) · [Checks](../experiments/test_appointments.py)

Suppose we have to post an answer every day, and may amend it. The blackboard keeps every answer. There is no lottery over days and no decision to stop. This is one way to test what a final declaration used to buy us.

## Alice and Bob need two amendments

At date $t$ we see just the dated pairs $(A_i,B_i)$ through $i=t$. A missing upper report is above every natural. Each stream has finite true values $a,b$, is sound ($A_i\le a$, $b\le B_i$), remembers the best reports, and attains both optima at finite, possibly different dates. The question is whether $a=b$. Neither true value nor its date of attainment is supplied.

An online display gives a yes or no at **every** date, including date zero. Agreeing prefixes must get the same answer. It succeeds if on **each** legal history all sufficiently late answers are correct. This imposes no deadline and gives no signal that the last change has happened. Count changes between consecutive answers, with the first entry free.

**Two changes suffice.** Say yes exactly at a displayed equality. By the later attainment date both reports have reached their true values and will keep them. The yes dates form an interval, possibly empty or unbounded. Between two agreements the lower report can only rise and the upper can only fall, so they must all be equal throughout. There can be one entry into the interval and one departure.

**Two are necessary.** Take any successful display. Consider these three entire histories in order.

1. Keep $(0,1)$ forever, with true pair $(0,1)$. At some date $i$ the display says no.
2. Keep that history through $i$, then report $(1,1)$ forever, with true pair $(1,1)$. At some later date $j$ the display says yes.
3. Keep the second history through $j$, then report $(2,1)$ forever, with true pair $(2,1)$. At some later date $k$ the display says no.

The third, single history requires no, yes, no at $i,j,k$. We used the first two histories to specify dates for the third. For an executable display, run it until the specified answer appears on each continuation. Each search ends under the success hypothesis. No point of stabilization has to be recognized. The same extensions work for the stipulated evidence batches in [walk.py](../experiments/walk.py) if no other information is exposed.

[Revision.lean](../Dovetail/Revision.lean) proves online dependence, eventual correctness, the interval property and the lower bound for **all** online displays, including noncomputable ones. The lower bound is for abstract reports. Exhibiting those three histories as arithmetic inputs would be a different assertion. The actual equation, auxiliary certificates and the schedule of a particular algorithm could disclose more.

After contact, just one further change can be forced by this construction. With an independent $a\le b$ we could never use the third continuation. With $b\le a$ guaranteed we could never use the first. Permitting silence before the first answer also changes the problem. Requiring eventual correctness still allows arbitrarily many **wrong dates**. Keep the second history through as many yes entries as desired before making the third extension.

## What a group of readers can certify

Fix a set $I$ of names. Each name designates a deterministic reader with all instructions fixed. On a given input keep the names issuing the correct answer in finite time. A divergent computation supplies neither answer. We do not draw a name or feed any reader the hidden input. A rule $P$ specifies which sets of names suffice on the reference, and $N$ specifies which suffice on a rival. The person judging the declarations has to supply both standards.

Two properties suffice for an impossibility proof.

* **Overlap.** Every set sufficient for the reference intersects every set sufficient for a rival.
* **A sufficient stage.** If an increasing sequence of sets exhausts a set sufficient for the reference, some stage already suffices there. A stage can contain infinitely many names.

Number the questions by size, with replies determined by the input. Suppose for each size bound $n$ one opposite input agrees with the reference on all questions of size through $n$. No single opposite input has to work at all bounds.

Let $A$ be the names saying reference on the reference. Take $C_n$ to be the names whose yes is secured by the replies through size $n$. The sets increase to $A$ by finite use. If $P(A)$, choose a sufficient $C_n$. A single rival matching through $n$ gets yes from everyone in $C_n$. Its correct names are disjoint from $C_n$, contradicting overlap. The same name is held fixed in the two executions. No count or comparison of sizes of sets of readers entered.

[Reader.obstructionByStage](../Dovetail/Reader.lean) proves this with arbitrary standards and no totality hypothesis. Its $C_n$ uses agreement against **all** reply functions through the bound. In direct applications we can instead take the actual halting paths bounded by $n$. With free residues include the moduli in the bound and use their common multiple. With individual places include their indices in a fixed enumeration. The [twist premise](counts.md) is external.

### Break each condition

* Give one clerk the permanent answer yes and another the permanent answer no. Accept the first alone on the reference and the second alone on the rivals. Each standard admits a sufficient stage. Now every input passes. The person checking the accounts has supplied the distinction.
* Number appointments $i=0,1,\ldots$. Require every sufficiently late appointment to be correct on each fixed input. Two sufficient sets overlap, but no finite initial segment suffices even though their union does. At appointment $i$ ask depth $i+1$ and declare reference on 2, rival on 0. On rival $h$ the first correct appointment is $h$ and every later one is correct. On the reference all are correct. The date depends on the input. Every finite set of appointments can still be fooled together.

[Appointments](../clients/Client.lean) checks the singleton standard, overlap of the eventual standard, its failure at bounded stages and the working rule. There is no last examination after which all conceivable rivals have been ruled out.

### An exact converse for the depth game

Here the reference always replies 2 and rival $h\ge0$ replies 2 through depth $h$, then 0. No tags. Assume that adding names to a set sufficient for $N$ keeps it sufficient. For deterministic readers halting on the reference, the following describes **exactly** the attainable requirements, as a statement about sets.

There must be an increasing sequence $C_0\subseteq C_1\subseteq\cdots$ with

$$
P\left(\bigcup_h C_h\right)
\quad\text{and}\quad
N(I\setminus C_h)\ \text{ for every } h.
$$

Take $C_h$ to be reference-accepting names whose greatest depth there is at most $h$, using zero for no purchase. They all lose on rival $h$. Conversely a name that never enters says rival immediately. At first entry $j=0$ it says reference immediately. At first entry $j>0$ give it the single question at $j$ and let it follow the reply. The correct sets are exactly those displayed above.

**Effectivity matters.** With a computable list of readers total on the computable reference, simulate each requested name on the reference to obtain its entry depth or the instruction to say rival. Conversely an effective implementation of the construction needs those instructions, including the never-enter case. Decidability of each $C_h$ alone does not supply them. For example let $C_h$ list programs seen to halt within $h$ steps. A simulation that waits for entry may never issue a declaration. This converse is on paper. The obstruction in Lean also covers missing declarations.

## The price of a named obligation

The same construction removes adaptive purchases in the bare depth game. For each name it preserves the reference declaration, never increases the reference bill, and keeps every correct rival answer. A reader declaring rival on the reference can simply always declare rival. Otherwise use its greatest reference depth as above. Any rival through which that depth fails to distinguish the inputs was already lost. This is exact for every name, including a rule which stops without asking. It assumes nonnegative additive charges and free computation.

It can increase the **rival** bill. Someone who asks at 1, then at 5 only on 2, can finish for one on rival zero. The replacement spends five. Free side observations also break the argument that all shallower names necessarily lose on one specified rival.

Give one named reader the duty of being correct on the reference and on the rivals of a specified finite nonempty list $H$. At unit price per depth the least bill on the reference is

$$1+\max H.$$

It must go past the last rival on its reference run, and exactly one purchase there suffices. An empty list costs zero. An unbounded list defeats every finite reference decision. A duty covering height 2 has already paid to distinguish height 1. This is the order constraint behind [the swap](../reports/sol-luna-02/return/README.md). Nothing here assigns the old surcharge of $1/8$ to moving one purchase. The reader making that move pays one additional penny.

## What can be learned for free?

In the restricted [389a1 game](delay.md#contract) promise the displayed reference or a rank-zero rival. The reference tuple is known. Check the coefficients modulo $1,2,\ldots$ in order. Display reference until the first mismatch, then retain rival forever. Every rival differs in at least one integer coefficient. A modulus larger than the absolute nonzero difference exposes it. No depth purchases, at most one correction. This upper bound needs no distributional theorem. Use of the word *free* inherits the old price list. The observations and computation still take work.

Even this one correction is necessary for a universally settling display if the finite matching premise holds. Wait until the display says reference there. One rival repeats that finite prefix and must later receive the opposite verdict. This uses a single match, independent of any criterion on groups. If a tag is allowed to equal the reference tag exactly on a rival, as on the synthetic tags card, the free rule can fail forever. If residue mismatch is forgotten, a difference of 6 disappears when we go from modulus 5 to 6.

**All displayed integral equations.** Drop the two-kind promise. At date $n$ ask for the five residues modulo $2n+1$ and lift each uniquely into $[-n,n]$. For any fixed tuple every date at least its largest absolute coefficient now recovers it exactly. No finite agreement certifies that bound. A nonzero multiple of all moduli seen so far can be added to the constant coefficient, avoiding any singular models.

On a nonsingular candidate run stage $n$ of the [two searches](arithmetic.md) **from scratch**. On a singular candidate display a provisional default. Keep each candidate's evidence separate. Once the tuple stabilizes these are the actual stages, so the two numbers and the equality display eventually stabilize under the stream hypotheses. No BSD assumption is needed for this limit statement. No uniform bound of two changes is asserted while the tuple changes. For a known fixed equation keep every certified improvement. Mixing evidence across equations would destroy soundness.

These are constructions about standard integers in ordinary mathematics. A rule that eventually displays the truth need never be able to certify its final entry. Nothing above proves termination of a rank decision, a new arithmetic realization, or an independence result.

Run `./scripts/check.sh` for Lean and the [finite controls](../experiments/test_appointments.py). The controls retain the dated evidence before and after contact, examine every depth tree with at most two questions from depths 1 through 3, and exercise counterexamples to stronger readings.
