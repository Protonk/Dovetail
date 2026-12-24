# May I Lift the String?

*Two journeys on the same paper*

Adam (<adam@adampunk.com>)

## Abstract

A traveller can send home every measurement made on the paper and still need permission to lift one end of a string. We ask when the two accounts last agreed. Then we add pins, keeping every old pin. Can the whole journey become arbitrarily expensive as every step becomes small?

---

**I have made two copies.** Put three pins equally spaced round the bottom of a cylinder of radius six. Put three more directly above them at height eight. Halfway up, put a third ring of three, turned through sixty degrees. Join neighbours on each ring by straight edges. Join each pin to the nearest two on the next ring. Cover the triangles with flat paper. Leave both ends open.

I take a second copy of the marked paper and roll it smoothly into a round tube, keeping the rings horizontal. Every printed length along the paper is preserved. I give you one copy and your partner the other.

![One circuit cut open. Identify the two short ends. The heavy line is your walk.](string-net.svg){width=85%}

Leave the bottom pin $A$. Go straight to the midpoint $M$ of the edge opposite it. Continue straight on the paper to the top pin $B$. You have walked five units twice. Your partner reports exactly the same thing.

Exchange any measurements along the paper, including angles, shortest paths, loops and areas. You can exchange your entire diaries. No looking across space, feeling a crease, sighting an axis, or measuring how the paper bends in your hand.[^same_diary]

**Make your first call.** Were you given the fold or the roll? Save your reasons. Write an account for the other answer that fits the evidence you have.

**Now ask permission.** Your string, tied at $A$, is nine units long. You can leave it on the paper or ask to lift it clear. Slack counts. On the second leg you can stop as often as you like. Each time you learn just whether the string reaches. Where will you try it? If it reaches, what have you learned?

For a [sitting with a host](https://github.com/Protonk/Dovetail/blob/main/onboarding/lantern/reader.md), stop here. Ask for a hint if you like. Make a last call before opening the book.

[^same_diary]: If every permitted request has the same answer on two sheets, any rule choosing the next request from the diary gives identical diaries for any finite number of visits. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#same_diary) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies) · [How Deep? p.38](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#37-when-is-it-safe-to-forget)

<!-- page -->

## 1. How big was the second cylinder?

**Suppose I gave both cylinders radius six.** Then let me walk round the bottom of each. On the fold I walk three chords, each $6\sqrt3$. On a smooth cylinder of radius six I walk $12\pi$. Your travellers will send different diaries before you hand out any string.

Here is the fold seen from outside. At the right we look squarely at the plane of the walk. The horizontal coordinate in this drawing is distance from the axis along the ray through $A$.

![The two shaded triangles meet along an edge. In the section the dashed chord from departure to arrival lies outside the fold.](string-fold.svg){width=86%}

The ends of the middle edge have radial projection $6\cos 60^\circ=3$ onto our ray. Its midpoint has radius three. Each altitude has vertical rise four and horizontal displacement of magnitude three, so its length is five.[^unfolded_strip] Both meet the common edge at right angles. On turning the two triangles flat about that edge the altitudes make one straight line.

**Can I do this all the way round?** Lay out strips of height five with marks $6\sqrt3$ apart on every row. Offset the odd row by half a spacing. The bases and the two other sides of every triangle match the original lengths. These triangles tile the strips exactly. A full turn translates the picture horizontally by $18\sqrt3$, with no vertical slip. The cut in the picture on the first page may pass through a face.

Roll this rectangle with the short ends identified. The radius must be $9\sqrt3/\pi$ and the height ten. The walk runs along a generator. On either copy every path to the opposite rim costs at least ten, since its vertical displacement **on the rectangle** is ten.

This construction transports every allowed request and reply. Identical pasts lead to the same next request, even for a rule written after studying the two diaries. Include both travellers in that rule. Swapping their sheets still changes no intrinsic answer. The promise that they have different sheets tells them that much on day one. Which one is mine?

[^unfolded_strip]: If the base has half-length $s$ and the rise and inset are $h,a$, the squared side $s^2+h^2+a^2$ leaves exactly $h^2+a^2$ for the squared altitude after unfolding. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#unfolded_strip) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## 2. The courier brings two arrows

A courier gives you a sum $S=(0,8)$ and a difference $T=(-6,0)$. She says the two instructions, in order, were $P,Q$ and that $T$ means first less second.

I begin dividing at once. You stop me to ask where the two axes came from.

**On the paper** I could use horizontal distance around the unrolled sheet and distance up the sheet. The two instructions would both be $(0,5)$. They would have sum $(0,10)$ and difference zero. The same thing happens on my partner's copy.

**In the section** the courier has a signed horizontal axis directed away from the axis of the cylinder and an upward vertical axis. She subtracts positions in this one common frame, in the room. Now I can believe her report on the fold.[^signed_steps]

$$
\begin{gathered}
\forall i,j,k,l\in\mathbb Z,\\
(i+k=0\land j+l=8\land i-k=-6\land j-l=0)\\
\Rightarrow(i=-3\land j=4\land k=3\land l=4)
\end{gathered}
$$

**Which division is licensed?** For any two replies in a free integer lattice check that $S-T$ is a double. Put $Q=(S-T)/2$ and $P=S-Q$. A basis tells you how to do the test coordinate by coordinate. In the room, real vectors in a common frame can always be halved. A distance and an unsigned bearing are another matter. A coordinate basis need not be orthonormal either. Ask for the metric before buying lengths.

Read both replies only modulo doubles. Here both are zero. I can tell that the original slips agree modulo doubles. I cannot tell whether their common class is $(1,0)$ or $(0,0)$. Indeed any common class works. Two zero instructions imitate this report. Even if you remember two lengths of five, two copies of $(0,5)$ imitate it too.

With the full replies the determinant is $48$, and the original signed determinant is $-24$. There really are two directions in this account. With only the parities I could have invented the second direction myself.

If a courier knows the signs but uses a different frame at each visit, ask her to supply the rotation between the frames. Subtracting a pair of coordinate lists before transporting one of them can turn a straight walk into a turn.

**Try the other direction.** If I have the two genuine replies and a unit in that frame, I already know the direct distance from $A$ to $B$. It is the length of $S$. What must I spend to get an answer from inside the paper?

[^signed_steps]: The signed sum $(0,8)$ and difference $(-6,0)$ force the two columns $(-3,4),(3,4)$. Two zero columns give the same reports modulo two. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#signed_steps) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## 3. Six from three marks

Someone has written $6,3,6$ at the three visits. Last less first gives zero. Add the outside marks and subtract twice the middle one. The answer is six. At $-1,0,1$ the quadratic $3+3t^2$ fits. Between marks the radii actually vary linearly on each leg.

**Who wrote the numbers?** A person with the axis and a radial ruler. I could copy the same numbers onto the smooth sheet. There the actual radii are constant. A printed six and a measured six have different witnesses.

Let $p=P\cdot P$, $c=P\cdot Q$ and $q=Q\cdot Q$ in a common inner product space. Walk $P$ and then a fraction $t$ of $Q$. The squared direct distance from departure is $p+2ct+qt^2$. Here is the bill for using the length of the first step twice.[^gram_remainder]

$$
\begin{gathered}
\forall p,c,q,t\in\mathbb R,\\
(1+t)^2p-(p+2ct+qt^2)-t(p-2c+q)=t(1+t)(p-q)
\end{gathered}
$$

For $t>0$ the proposed discrepancy equals $t\|P-Q\|^2$ precisely for equal lengths. At zero it always does. Only the quadratic form on the span matters. An arbitrary norm can fail. In the taxicab norm take the two positive coordinate steps and $t=1$. The discrepancy is zero while the squared difference is four.

In the inner product calculation we can even use unequal steps. For actual lengths $u,v$ and $t\ge0$, using the distance really walked gives the correction $t(\|P-Q\|^2-(u-v)^2)$. Try lengths one and two in the same direction. The walk wastes nothing.

**When does one column of readings suffice?** Take $P=(-a,h)$, $Q=(a,h)$. The outside marks on a radial line are $r,r$ and the middle mark is $r-a$. The second difference is $2a$.[^hinge_message]

$$
\begin{gathered}
\forall a,h,t\in\mathbb R,\\
(1+t)^2(a^2+h^2)-((t-1)^2a^2+(1+t)^2h^2)=t(2a)^2
\end{gathered}
$$

More generally, along one fixed unit direction the second difference is the projection of $Q-P$. Its square pays the whole discrepancy per unit of $t$ exactly when the transverse part of $Q-P$ vanishes. Turn the ruler vertically here and the message is zero.

**No axis available.** Measure the lifted final chord once and call its square $D$. For equal steps the squared distance at any fraction is $(1-t)^2p+tD$.[^one_lift] So one exact chord at any known positive fraction works in reverse. You have paid for a measurement across space. Can you do it with a single bit?

[^gram_remainder]: For Gram entries $p,c,q$ the excess of the proposed discrepancy over $t(p-2c+q)$ is $t(1+t)(p-q)$. At a positive fraction the proposed identity holds exactly when $p=q$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#gram_remainder) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

[^one_lift]: For equal squared lengths $p$ and squared final chord $D$, the squared chord at fraction $t$ is $(1-t)^2p+tD$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#one_lift) · [Other End p.11](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#10-before-you-show-me-anything-move-one-place) · [How Deep? p.15](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#14-keep-the-date)

[^hinge_message]: For the mirrored steps the discrepancy at every fraction is $t$ times the square of the second difference of $r,r-a,r$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#hinge_message) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## 4. Who put eight on the bill?

Use the signed section again. We need $a>0$ and $h>0$ for two independent steps. On the ordinary ruler the area of their parallelogram is $A=2ah$. Changing the columns to $S,T$ multiplies the area by two. Doubling the quadratic form multiplies every squared length by two. This multiplies area by another two. Call the final area $B$.

| Measurement | Original steps | Diagonals |
|---|---:|---:|
| Ordinary ruler | 24 | 48 |
| Doubled form | 48 | 96 |

**We each got 48.** One clerk uses the new form on the original steps. The other uses the old form on the diagonals. They checked their work independently and agreed. Ask each to send the squared length of the first column they used. One sends 50 and the other sends 64. Agreement on the area had concealed two different omissions.

**Pay for a reading.** Offer $C$ units per unit of the absolute quadratic coefficient $x$. The three marks have $x=3$ and second difference $b=6$. The comparison in the old units is $A\le C|x|$. Doubling the message and quadrupling the bill gives $B\le 2C|b|$.

Take $C=8$. Both clerks land exactly on equality. A [joint calculation](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Lantern.lean) recovers these very steps, feeds their Gram entries $25,7,25$ to the comparison and checks both equalities. It accepts the courier's frame and the three marks as inputs.

**Where did the rate come from?** Let the two outer marks be $r$ and the middle one $r-a$. The coefficient is $a$. Cancel it.[^price_of_rise]

$$
\forall a,h,C\in\mathbb R,\quad 0<a\Rightarrow(2ah\le Ca\iff 2h\le C)
$$

The least acceptable rate is the length of the final chord. Choosing eight after seeing the vertical rise has already supplied the answer. A rate fixed in advance could test an upper bound, given an independently measured area and coefficient. At $a=0$ both bills are zero at every rate. The two directions have collapsed.

On the smooth roll the steps are collinear. Sending the same ink to a second clerk will reproduce the arithmetic. Which of the inputs has that clerk actually measured?

[^price_of_rise]: When $a>0$, both $2ah\le Ca$ and $8ah\le 2C(2a)$ say precisely $2h\le C$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#price_of_rise) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## 5. Date the last agreement

Keep three columns in the ledger. In the first put the position of the traveller. In the second put what the instrument would show there. In the third date the receipt of a usable answer. My partner sometimes writes on Friday about a mark passed on Tuesday.

**First allow exact chords.** Take $t=0$ at $M$, $t=1$ at $B$. The first leg is straight in space on both sheets. On the second the folded chord has square $25+14t+25t^2$. On the roll it has square $25(1+t)^2$. The difference is $36t$. We agree for the last time at the crease. Give me any later mark and I can name an earlier one where the chords already differ. There is no first instant of disagreement.[^no_first_mark]

**Now take away the scale.** Hold one end of the string at $A$. When I am allowed to lift it, the straight segment through space is available. From $A$ to a point beyond $M$ on the fold it runs outside the two panels in the section. On the roll the shortest segment lies on the generator itself. The test is whether the distance is at most nine.[^nine_units]

$$
\begin{gathered}
\forall t\in\mathbb R,\quad (0\le t\land t\le1)\\
\Rightarrow(25+14t+25t^2\le81\land(25(1+t)^2\le81\iff 5t\le4))
\end{gathered}
$$

At $t=4/5$ the string runs out on the roll. It still reaches. On the fold eight units suffice even at the top. The last equal answer is at $4/5$, with no first unequal answer in continuous time. Kept on the paper, the string gives identical reports through the whole walk.

| Fraction of second step | Fold, lifted | Roll, lifted | Either, held flat |
|---|---|---|---|
| $1/2$ | reaches | reaches | reaches |
| $4/5$ | reaches | reaches | reaches |
| $81/100$ | reaches | short | short |
| $1$ | reaches | short | short |

With just those four visits, the first distinguishing request is the third. With visits only at $t=1/2$ and $t=1$, we last observe agreement at $1/2$. Neither timetable changes the cut.

From the construction we could certify both cuts before setting out. That did not tell me which copy I held. To name it I need a separating reply or something else that gives it away. Suppose we reach $81/100$ on Tuesday and the answer is sealed until Friday. Tuesday is the first separation on this timetable. Friday is when the reader of the sealed letter can first name the sheet, provided no other evidence arrives.

[^nine_units]: For $0\le t\le1$ the two squared chords agree exactly at zero. The folded chord always reaches with nine units, the rolled one exactly through $5t=4$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#nine_units) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests) · [How Deep? p.15](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#14-keep-the-date)

[^no_first_mark]: Whenever a mark is strictly after a cut, there is an earlier mark still strictly after that cut. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#no_first_mark) · [Other End p.12](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#11-how-long-may-we-leave-the-page-unread) · [How Deep? p.15](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#14-keep-the-date)

<!-- page -->

## 6. What did the host give away?

**I spy the length.** At the finish a string of length $s$ distinguishes the sheets exactly for $8\le s<10$.[^string_window] The same nine-unit string, publicly chosen before either assignment, tells me nothing about my label until I use it. If the host promises to choose a separating length, even the unopened box marked nine tells me the smaller distance is at most nine and the larger exceeds it. Many pairs fit that description.

Suppose the host always issues the shortest whole number of units that will reach on **your** sheet. Seeing the label on the box now finishes the game. A rule to supply exactly one unit more than you need would give away your distance by subtraction.

**I spy a place.** The words “stop at the first inward crease” give one traveller an impossible instruction. “Stop at the first printed line” makes sense to both. Even with just the original string the place matters. Let me attach it between the ends of one horizontal edge of the bottom ring. Its length on the fold is $6\sqrt3>9$. On the roll that edge is a third of a circle. Its direct chord is $27/\pi<9$. This time the roll wins. The chord must be allowed through the hollow interior.

**I spy a date.** Grant permission at the first scheduled point where nine would fall short on the assigned sheet. The arrival of permission is itself a measurement. So is silence at a promised deadline. Without a deadline silence can also be a late letter. A promise to issue permission at the first real instant of failure on the roll cannot be kept.

**Deal the same menu to both.** In the [game](https://github.com/Protonk/Dovetail/blob/main/onboarding/lantern/reader.md), length, attachment, places, permission and the hint are independent of the assignment. The hint asks you to spend five units before doing anything surprising. It is possible to use it and still make the wrong call. You can save your last call and keep testing.

**A cheap certificate for the wrong question.** A clerk writes “allow a lift when the two outside readings agree”. The first and last radii on the fold are both six. The two radii on the roll also agree. The clerk will authorize the test on either copy, even though he had to give somebody access to the axis to run his rule.

Try giving the host a rival prediction before either of you learns the lifted result. If you agree at the first three marks, which later marks have you actually ruled out?

[^string_window]: For two distances $d\le D$ a slack string gives different answers exactly for lengths in $[d,D)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#string_window) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [How Deep? p.38](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#37-when-is-it-safe-to-forget)

<!-- page -->

## 7. A visitor with a semicircle

Maria Gaetana Agnesi gives a construction in [Problem III, §238](https://archive.org/details/A298183/page/380/mode/2up) of her 1748 book. Here is her *versiera*, the Witch of Agnesi, with the diameter set upright and made one unit long.

Draw a semicircle on $AC$. On the diameter take $B$ at height $v$ above $A$. At the same height let $D$ be on the circle and $M$ on the extension, with $BM=u$. Ask for $AB:BD=AC:BM$. These letters belong just to this drawing.

![Agnesi's construction for the five-unit step. At right two opposite slopes give one height.](string-agnesi.svg){width=92%}

Thus $BD=uv$ and $BD^2=v(1-v)$. Cancel the positive height. We get $v=1/(1+u^2)$.[^semicircle_reading] Reflect to include negative $u$ and fill in the vertex at zero by continuity.

**Now put a step alongside it.** Set $u=a/h$ with $h>0$. Then $v$ is exactly the fraction of the squared paper distance retained by the final chord.[^retained_fraction]

$$
\forall a,h,u,v\in\mathbb R,\quad
(a=uh\land (1+u^2)v=1)\Rightarrow v(a^2+h^2)=h^2
$$

At $u=3/4$ Agnesi places $B$ at $16/25$ and $D$ at distance $12/25$ from it. We have $16/25=8^2/10^2$. The missing fraction $9/25$ is also $6^2/10^2$. The same construction prices every continuation. Divide the squared direct distance at $t$ by the squared walk so far. What remains is $1-4t(1-v)/(1+t)^2$.

**A second reading of her ordinate.** The horizontal edge is perpendicular to our section. In the section a unit face normal has components $(h,\pm a)/\sqrt{a^2+h^2}$, with the first component pointing radially out at the centre of the edge. Its squared radial component is $v$. One number measures both losses.

A chord diary cannot tell which way the hinge bent. Reflect the section horizontally. Every chord and every area survives. The signed second difference changes sign. That rival is available if we forget which side of the cylinder the pins occupied.

[^semicircle_reading]: On a semicircle of unit diameter, $v>0$ and $(uv)^2=v(1-v)$ are equivalent to the positive solution of $(1+u^2)v=1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#semicircle_reading) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

[^retained_fraction]: With $a=uh$ and $(1+u^2)v=1$, multiplying $a^2+h^2$ by $v$ gives $h^2$. The same fraction works for any number of strips. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#retained_fraction) · [Which Ten? p.101](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#19-can-these-two-answers-come-from-one-pair) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## 8. How small were the triangles?

Serret proposed to measure a curved patch by a limit of areas of inscribed triangular faces, the boundary polygons approaching the boundary. Would the answer be independent of the way the faces shrink? On [p.309 of his collected account](https://archive.org/details/gesammeltemathem02schwuoft/page/309/mode/2up) Schwarz quotes Serret and points to the angle between a face and a nearby tangent plane as a restriction worth considering. He uses the side of an ordinary circular cylinder.

Schwarz counts $m$ divisions around and $2n$ intervals up. Change letters here. Put $n\ge3$ positions around **each** ring, $m$ even intervals up, radius $R>0$ and intended height $H>0$. Turn alternate rings by $\theta=\pi/n$. In one strip write

| Quantity | Length |
|---|---|
| Horizontal edge | $2R\sin\theta$ |
| Vertical rise $h$ | $H/m$ |
| Inset $a$ | $R(1-\cos\theta)$ |
| Altitude on the paper $d$ | $\sqrt{h^2+a^2}$ |

There are $2nm$ triangles. They unfold to circumference $L=2nR\sin\theta$ and height $J=md$. The area equals $LJ$. An alternating walk through edge midpoints realizes $J$, the shortest journey between rims. The top pin is directly above the bottom one. A lifted string on the fold can span $H$.[^slant_accumulates]

$$
\forall m,a,h\in\mathbb R,\quad
m^2(a^2+h^2)-(mh)^2=(ma)^2
$$

**The pins get dense.** With $n,m$ both tending to infinity, the largest edge is at most the larger of $2R\sin\theta$ and $\sqrt{(R\sin\theta)^2+d^2}$. Both vanish. Every pin is on the intended cylinder and every point of that cylinder is close to a pin. Every face point is close to one of its vertices. This gives convergence of the sets in ordinary space. The two boundary polygons converge as well.

**The journey can still diverge.** Since $n^2a\to R\pi^2/2$, take $m$ of order $n^3$. The trip grows without bound. In a single two-strip experiment the squared loss $4a^2$ tends to zero. For the entire journey it must be multiplied by $(m/2)^2$. Adding up the local squared losses would have charged the wrong price.

[^slant_accumulates]: The excess of the squared developed height over the squared axial height is $(ma)^2$ for $m$ identical strips of inset $a$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#slant_accumulates) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler)

<!-- page -->

## 9. Which limit have I bought?

Set $w=ma/H$, $z=J/H$ and $p=L/(2\pi R)$. Then $z^2=1+w^2$, $p=\sin\theta/\theta$, and the ratio of areas is $pz$. The Witch gives $v=1/z^2$.

**Normals.** On each face, compare its outward unit normal with the radial unit normal at the point's azimuth. At the central ray the cosine is $1/z$. Elsewhere the azimuth changes by at most $\theta$, since the triangle lies in that sector. Thus the angle is between $\arctan w$ and $\arctan w+\theta$. Use face interiors or one-sided normals at an edge. Uniform convergence of these normals requires and suffices that $w\to0$.

**Unfolding.** Identify marks by fraction of a circuit and fraction of the height in the rectangular developments. Horizontal distances scale by $p$ and vertical ones by $z$. Every length ratio lies between them. For a shortest path one may minimize over all translates by a circuit and the same bounds hold. A trip between rims tests the upper factor exactly.

Consequently, in this family with $n,m\to\infty$, convergence to the intended area, convergence of the marked intrinsic distances to their intended values and convergence of the normals are equivalent to $m/n^2\to0$. Convergence of the pins alone implies none of these. If $m/n^2\to c>0$ is finite, the limiting development has height $\sqrt{H^2+(cR\pi^2/2)^2}$ and the correct circumference. Each pair of copies still agrees intrinsically at every stage.

**A receipt for the next sheet.** Pick a relative tolerance $0<e<1$. The following test pays for all marked distances and for area at once.[^mesh_ticket]

$$
\begin{gathered}
\forall p,z,w,e\in\mathbb R,\\
(0\le e\land e\le1\land 1-e\le p\land p\le1\land 0\le z\\
\land z^2=1+w^2\land w^2\le 2e+e^2)\\
\Rightarrow(1\le z\land z\le1+e\land 1-e\le pz\land pz\le1+e)
\end{gathered}
$$

It suffices to check $2/n^2\le e$ and $(5Rm/(Hn^2))^2\le 2e+e^2$. Indeed $\sin\theta\ge\theta-\theta^3/6$ and $1-\cos\theta\le\theta^2/2$, with $\pi^2<10$. For an angular tolerance in radians use $5Rm/(Hn^2)+4/n$. A failed sufficient test leaves the question open.

For six and eight, $n=24,m=16$ pass at one percent. If the counts are covered up, try a string of length $H(1+e)$ on **both** sheets between the marked end pins. Two successes certify $z\le1+e$. You still need a lower bound on the circumference ratio to certify the area. One measurement around the rim does it.

[^mesh_ticket]: If $0\le e\le1$, $1-e\le p\le1$, $z\ge0$, $z^2=1+w^2$ and $w^2\le 2e+e^2$, both $z$ and $pz$ are within $e$ of one. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#mesh_ticket) · [Which Ten? p.103](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-marks-can-the-clerk-rub-out) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [How Deep? p.41](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#bring-the-receipt)

<!-- page -->

## 10. Keep every old pin

Return to six and eight. Replace $(n,m)$ by $(rn,sm)$ with $r,s$ positive integers of the same parity. Each old ring $j$ appears at $sj$. The phase difference in units of the new half spacing is $(r-s)j$ modulo two. Every old pin survives. We have rejoined the pins. Subdividing the old **flat faces** in place would have kept every length.

I can promise you the next set of pins. Can I promise you the limit?

**Cover up both counts.** You receive just two bits at the end of each journey. The fold always reaches with nine. The roll reaches precisely if $(ma)^2\le17$, or equivalently $v\ge64/81$. No intermediate marks, clocks, new counts or other measurements are reported.

For $n\ge3$ we have $27m/n^2\le ma\le30m/n^2$. For the lower bound use $a=12\sin^2(\theta/2)$ and the chord under the sine from zero to $\pi/6$. The upper bound was on the last page.

| Start at $(3,2)$ and repeat | First reply on roll | Every later reply | Limit of $m/n^2$ |
|---|---|---|---|
| Double both | short | reaches | $0$ |
| Double both once, then use $(r,s)=(2,4)$ | short | reaches | $1/9$ |
| Use $(2,4)$ throughout | short | short | $2/9$ |
| Use $(2,8)$ throughout | short | short | unbounded |

In the first two rows $ma\le10/3$ after the first change. In the other two $ma\ge6$ throughout.[^two_schedules] Each pair of identical diaries hides different destinations. Even the infinite endpoint record fails. The [exact replay](https://github.com/Protonk/Dovetail/blob/main/reports/lantern/README.md) also keeps a case where the rational bounds cannot decide the bit.

**Try eight and a quarter.** At $(12,8)$ we have $ma\le5/3$. At $(12,16)$ we have $ma\ge3$. The shorter string separates those rolls. A traveller allowed a tape on the paper could have measured $J$ directly. Either traveller can detect excessive height given the intended eight, without learning which copy they hold from an intrinsic request.

**Close the book here.** After any finite prefix of meshes the author can double both counts forever or switch to $(2,8)$ forever. A finer reading of the same past cannot settle that choice. A rule promising $s/r^2\le1/2$ at every subsequent change, with $r,s\ge2$, gives a geometric bound on the remaining ratios. Now a receipt for one sheet also bounds the later ones. Who will sign the rule?

[^two_schedules]: A squared length of $64+w^2$ is at most $81$ for $0\le w\le10/3$ and exceeds $81$ for $w\ge6$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#two_schedules) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests) · [How Deep? p.38](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#37-when-is-it-safe-to-forget)

<!-- page -->

## 11. Send me a word

The string maker publicly announces every length before the author chooses a mesh. We keep the original nine for the first sheet at date zero. At visit $j\ge1$ set $k=4^j$, $r=1/k^2$ and give each traveller a string of length $8+r$. The only question is whether it reaches between the two marked pins on leaving the paper.

Here is my [first word](https://github.com/Protonk/Dovetail/blob/main/reports/lantern/second.txt).

**1 0 1 1 0 1 0 0 0 1 0**

A one asks for agreement. The fold always reaches. I want the roll to reach exactly at the ones. You may send me your word a letter at a time.

**I will keep your pins.** Set $n=3k$ on either instruction. For a one take $m=k$. For a zero take $m=2k$. I multiply the old horizontal count by four and the vertical one by two, four or eight. This works even on the first move from $(3,2)$.

**I will give you the right limit.** We always have $m/n^2\le2/(9k)$. Even before the next letter arrives, $ma\le20/(3k)$ and $2/n^2=2/(9k^2)$. The relative error test on page 10 passes with $e=1/k^2$ for every word. The angle bound tends to zero as well.

**Will the roll obey me?** Subtract $64$ from both squared lengths. On the string I have

$$
\forall r\in\mathbb R,\quad (8+r)^2-64=r(16+r)
$$

On the paper I have $(ma)^2$. Divide both by $r$. Write $u=kma$ for the new reading. On a one it lies between $3$ and $10/3$. On a zero it lies between $6$ and $20/3$.[^writing_clearance]

$$
\begin{gathered}
\forall u,r\in\mathbb R,\quad(0\le r\land r\le1)\\
\Rightarrow(((0\le u\land 3u\le10)\Rightarrow u^2\le16+r)\\
\land(6\le u\Rightarrow 16+r<u^2))
\end{gathered}
$$

**Keep yesterday's string.** On the very next visit the roll costs at most $8(1+r/16)=8+r/2$. That is strictly less than $8+r$. This string will always reach from then on, whatever you write.

Every question we have already asked has a guaranteed answer from the next sheet onwards. Keeping just the new answer at each visit lets you write any word.

[^writing_clearance]: For $0\le r\le1$ the rescaled clearance $16+r$ lies above every $u^2$ with $0\le3u\le10$ and below every $u^2$ with $u\ge6$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#writing_clearance) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests) · [How Deep? p.41](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#bring-the-receipt)

<!-- page -->

## 12. I promise a last agreement

I give you the whole rule for shrinking the string. I guarantee the rate of convergence of the paper, printed on the preceding page. I even promise agreement at visit one and at most one later agreement. Can you date the last one?

**If you receive the diary.** Keep two possible authors. Both send a one and then eleven zeros. One goes on sending zeros. The other sends a one at visit thirteen and then zeros. The same sheets, pins, strings and measurements through twelve fit both stories. Replace twelve by any later date. Measuring every earlier chord exactly would not help. Once a second one arrives the promise itself certifies that date. A reader waiting for that certificate can wait forever.

**If you receive the author's program.** Give me any program and input. I will write you an author who always answers a request for a numbered visit in finite time.

1. Write a one at visit one.
2. At visit $j=k+2$ run the supplied computation for at most $k$ steps. Write a one exactly if it first halts at step $k$. Count an initially stopped computation at zero.
3. Build that visit's mesh by the rule on page 12. No test of an infinite future enters the construction.

If the computation runs forever, visit one is last. If it first halts at $k$, the last agreement is $k+2$.[^last_pulse] Every such book satisfies the promise.

A uniform terminating procedure to date the last agreement from the author's code would decide halting. In ordinary classical computability theory this is impossible. Given such a halting decider, write a program that loops when the decider predicts it will halt on its own code, and halts otherwise. Apply it to its own code.

In the other direction a halting oracle suffices. Ask if the search through visits two onwards for a one will stop. A negative answer certifies visit one. A positive answer licenses running the search to its first hit. Here the author is promised to compute each bit and to keep the one-extra-agreement rule. The oracle question concerns the search.

The traveller knows how close tomorrow's paper must be. The uncertainty is about which side of tomorrow's string it will lie on. A proof about a particular author may remove it. The impossibility concerns a single method that always succeeds.

[^last_pulse]: Give agreement at visit one and at $k+2$ for each event at $k$. One is the last agreement exactly when no event occurs. A unique event at $k$ gives last agreement $k+2$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#last_pulse) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies) · [How Deep? p.15](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#14-keep-the-date)

<!-- page -->

## 13. The folded letter

I wanted one more refinement. My correspondent sent two, in a particular order.

**An author who never lets the answer settle.** Put the nine-unit string back in service. First double both counts. Then double the first and multiply the second by eight. Repeat the two instructions. Every old pin survives. The quotient $m/n^2$ alternates between $1/9$ and $2/9$. The roll answers first one way and then the other, forever. The triangles become arbitrarily small.[^alternating_strips]

At fixed strip count, sending the number of positions around a ring to infinity gives limiting cost eight. At a fixed number of pins per ring, sending the strip count to infinity gives unbounded cost. Taking the remaining limit in each case does not repair the discrepancy. Reordering a single convergent sequence by a permutation would preserve its limit. The author has been choosing which meshes to include and where to go next.

**An earlier piece of paper.** In the [notes to his second volume](https://archive.org/details/gesammeltemathem02schwuoft/page/369/mode/2up) Hermann Schwarz dates his objection to Serret to a letter of 19 and 20 December 1880 to Angelo Genocchi. In the next letter, of 25 and 26 December, he sent a model made of folded paper.

Genocchi answered on 4 January 1881. He had the model and wanted the argument for unbounded increase of area. Schwarz dates his explanation to 8 January. On 13 January Genocchi acknowledged it. Possession of the object, a request and confirmation of the argument have separate dates.

Schwarz also records on [p.370](https://archive.org/details/gesammeltemathem02schwuoft/page/370/mode/2up) that Giuseppe Peano had independently given the example in Turin in May 1882. The [correspondence](https://ems.press/content/serial-article-files/39858#page=1) preserves both claims. The note communicated to Charles Hermite identifies the second printing of Hermite's course, Paris 1883, pp.35–36. The [collected text](https://archive.org/details/gesammeltemathem02schwuoft/page/310/mode/2up) of 1890 gives the three regimes and the picture. The date on its title page is late evidence for an earlier exchange.

**What would you send back?** I have your model. I have measured every one of its edges. For the next sheet I can ask for more accurate measurements of these edges, the two new counts, or a restriction on how you may choose the counts thereafter. Which request could ever entitle me to date a last wrong answer?

[^alternating_strips]: For positive counts $n,m$, doubling both halves the ratio $m/n^2$. Doubling the first and multiplying the second by eight then restores that ratio. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#alternating_strips) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [How Deep? p.15](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#14-keep-the-date)

<!-- page -->

## 14. Keep the pieces

I gave the maker nine units of string. Each time she shortened it I asked her to give me the piece she had cut off.

Keep two envelopes. If the new string reaches on the roll, put the piece in the left envelope. Otherwise put it in the right. Use the same instructions as on page 12. At visit $i$ the length is $s_i=8+16^{-i}$, starting with $s_0=9$. Let the maker measure exactly.

**How much will I have on the left when she has finished cutting?** Try the beginning of my diary. A one means the string reaches.

~~~text
1   0   11   0   1   000   1   0
~~~

For a run of ones from visit $a$ through visit $z$, I need just $s_{a-1}-s_z$.[^run_length] To pay for the three zeros running, put $s_6-s_9$ in the right envelope. You can settle up to the present visit without knowing when the last run ends.

After $N$ visits write $p,q$ for the lengths on the left and right and $w$ for the excess of the string over eight. We began with one unit to distribute.

$$
\forall p,q,w\in\mathbb R,\quad p+q+w=1\Rightarrow (1-q)-p=w
$$

The final amount on the left lies between $p$ and $1-q$. The interval has length $16^{-N}$, exactly the part still to be cut. All zeros and all ones from here on give its two ends. At eleven places the difference is already less than one part in seventeen trillion. Every later letter is still free.

**Offer me an estimate.** The middle of the interval guarantees error at most $w/2$. No estimate can do better against both ends. Now I ask you to bring a diary which could actually give your estimate.

The next piece is $15w/16$ long. Which envelope will you put it in?

[^run_length]: A run of ones from visit $a+1$ through $z$ saves exactly $s_a-s_z$, where $s_n=8+16^{-n}$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#run_length) · [Which Ten? p.104](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#20-bring-me-the-point) · [Other End p.35](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#32-a-spare-ruler-in-the-drawer) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip)

<!-- page -->

## Which piece did I lose?

Put the next piece on the right. The most you can add to the left is $w/16$. Put it on the left and you have already added $15w/16$. The middle estimate is gone. The best estimate you can accompany with a diary costs $15w/16$ in worst error. Put the next piece on the left and all later pieces on the right. The opposite choice works too.[^two_estimates]

This is a Cantor set made by the string maker. At every cut take the two end intervals, each a sixteenth as long as its parent. In base sixteen the only digits needed are zero and F.

**Now lose a receipt.** Perhaps I know which envelope got the first, third and fourth pieces but have lost the second entry. The missing positions are known. Any assignment at those positions is permitted. Subtract all the known contributions. Call the earliest missing length $a$ and the sum of the other missing lengths $u$. In our book $u\le a/15$.

If I merely owe a number I can quote $(a+u)/2$. For a diary I quote $a$. Against any possible total $x$ this works whenever $u\le a$.

$$
\begin{gathered}
\forall a,u,x\in\mathbb R,\quad
(0\le x\land x\le a+u\land u\le a)\\
\Rightarrow(x-a\le a\land a-x\le a)
\end{gathered}
$$

Whatever diary you propose, change just the earliest missing entry. You get a compatible rival exactly $a$ away. So $a$ is the sharp price.[^earliest_cut]

**Change the maker.** Let her take positive pieces with finite total in any order. With free choices, that same price works precisely when the missing remainder is at most $a$. Otherwise even a number needs more than $a$ to cover zero and $a+u$. Try pieces of lengths 4, 3, 2. They grow smaller at every cut. Four fails.

If I can recover one entry, I know where to start. What if the maker offers a report about two entries without telling me either one?

[^earliest_cut]: If the remaining totals have attained extremes $0,u$ and a piece $a\ge0$ can be included or omitted independently, allowance $a$ suffices exactly when $u\le a$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#earliest_cut) · [Which Ten? p.103](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-marks-can-the-clerk-rub-out) · [Other End p.35](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#32-a-spare-ruler-in-the-drawer) · [How Deep? p.45](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#the-purse-must-last-all-week)

[^two_estimates]: For every finite prefix with remaining length $W$, the optimal errors are $W/2$ for a number and $15W/16$ for a compatible diary. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#two_estimates) · [Which Ten? p.105](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#where-can-i-put-the-pin) · [Other End p.36](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-far-from-the-half-mark) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip)

<!-- page -->

## Did the run end here?

I show you the first two letters, one and zero. Cover up the rest of the word on page 15. You have $15/16$ on the left and $W=1/256$ still to cut. Give an estimate of the eventual amount on the left and a compatible diary. You can replace both when you get news. Keep your first account.

The maker has two cards for you. The order is fixed independently of the letters. Use only the open cards.

* A says there was no change of envelope between visits three and four.
* B says the third piece went to the left.

**Open A first.** The next two pieces must travel together. Together they weigh $255W/256$. Each extreme total is still possible. The two best diaries you could previously have supplied have both disappeared. One began the new part with 01 and the other with 10.

With the two pieces treated as one, the rest of the diary is free. Quote the combined weight and send the rest to the right.[^two_pile_price] Remember to restore the amount already on the left.

| Cards open | Possible next pair | Least error with a diary, in units of $W$ |
|---|---|---:|
| Neither | 00, 01, 10, 11 | $15/16$ |
| A alone | 00, 11 | $255/256$ |
| B alone | 10, 11 | $15/256$ |
| Both | 11 | $15/4096$ |

**Keep cutting.** After both cards, the fifth piece can still go either way. Quoting an end of what remains would cost $1/256$ in the table. A better diary is available.

Fix the allowance at $cW$ throughout. Say $\mathcal{R}(c)$ when A first gives acceptance, refusal, acceptance and B first gives three acceptances. Read the four prices, counting a tie as acceptance.

$$
\forall c\in\mathbb R,\quad
\mathcal{R}(c)\iff (15\le16c\land 256c<255)
$$

Recovering one individual letter could only have reduced the missing weight. Learning that a run continued has made the most expensive missing piece longer.

[^two_pile_price]: For a free piece $a$ at least as long as the remaining range $[0,u]$ with both ends available, the least allowance with a slip is $a$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#two_pile_price) · [Which Ten? p.106](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-envelope-will-you-open-first) · [Other End p.37](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#would-a-third-contrast-help) · [How Deep? p.44](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#in-which-order-shall-i-send-them)

<!-- page -->

## One less than what?

The clerk notices $15/16$ and $255/256$. He offers to tell me the next price. He writes $4095/4096$. I ask him what the next card says.

**Three together.** Start a fresh book. Suppose the next three pieces go into the same envelope. I must be free to choose which envelope and free to dispose of the rest. The clerk is right. If the next card simply names the first letter, he has priced the wrong request.

Let $w$ be the length left to distribute before a block and $u>0$ the length after it. Write $w=nu$. The block weighs $w-u$. We already know the condition under which that weight is the exact price.[^run_share]

$$
\begin{gathered}
\forall n,u,w\in\mathbb R,\quad (w=nu\land 0<u)\\
\Rightarrow ((u\le w-u\iff 2\le n)\land n(w-u)=(n-1)w)
\end{gathered}
$$

Divide the price by the opening length $w$. The fraction is $(n-1)/n$. On page 12 the maker multiplies $k$ by four and the excess is $1/k^2$. A block of $d$ cuts gives $n=16^d$. Put two successive blocks together. Their ratios of lengths multiply.

**Try twelve.** Start at $(3,2)$ with nine units of string. At the first visit take $k=12$. Put $3k$ pins around the ring as on page 12 and use $k$ or $2k$ strips. Here the ring count is 36. The ratio of excess lengths in the preceding calculation is 144. The price for one free piece is $143/144$ of a unit.

More generally, choose any positive multiple of four as the next multiplier of $k$. Both counts then have even multipliers, including the first move. Every old pin survives. The bounds $3\le kma\le10/3$ or $6\le kma\le20/3$ still decide the new bit. The maker must announce the multipliers independently of the answers.

Try four and then twelve. Before I tell you the envelope, what will you charge if the two pieces must go together?

[^run_share]: If $W=nu$ with $u>0$, the block $W-u$ covers its tail $u$ exactly when $n\ge2$. Its share is then $(n-1)/n$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#run_share) · [Which Ten? p.105](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#where-can-i-put-the-pin) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip)

<!-- page -->

## Who kept the ruler?

Take a word of seventeen visits beginning on the left. Mark zero, the end of every run and the end of the word, counting the last mark once. For every two marks $i<j$ measure **all** the string cut between them, whichever envelope got it. Rub off both names. Send the measurements in a bag.

Start with the timetable on page 12. Write $u_i=16^{-i}$. You will draw $u_i-u_j$ from the bag. You can put back both names.

**How?** The amount is below $u_i$ and at least $u_{i+1}$. Find that interval on the public list, then subtract the amount from $u_i$ to find $u_j$. Indeed if the start $a$ leaves $x$ after one cut, even that first cut beats a whole block from a later start $b$ down to $y$.[^marked_separation]

$$
\forall a,b,x,y\in\mathbb R,\quad
(2x\le a\land b\le x\land 0<y)\Rightarrow b-y<a-x
$$

**Reset the ruler.** Give the amount as a fraction of the excess left at the earlier mark. I now draw $1-16^{-(j-i)}$. I can recover the distance $j-i$. I have the [turnpike problem of Lemke, Skiena and Smith](https://dodona.be/exercises/1441444585/media/Lemke2003.pdf#page=2).

Here is my bag, with each distance repeated as many times as indicated.

~~~text
distance   1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17
copies     3  4  3  3  3  1  3  1  3  2  2  2  2  2  0  1  1
~~~

I give you the run lengths too. On the left I have $1,1,2,5$. On the right I have $1,2,2,3$. I have sorted them separately.

Did pieces four and five go together? Write your answer before asking for a hint. Try to produce a rival diary.

**Hint.** The first two runs took three visits. See what you can put at the other end without making a distance of fifteen.

[^marked_separation]: On a finite schedule with positive last reserve $u$ and each reserve at least twice the next, different pairs of marks give absolute lengths at least $u$ apart. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#marked_separation) · [Which Ten? p.107](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-i-put-back-the-names) · [Other End p.38](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-if-the-attendant-moves-the-zero) · [How Deep? p.46](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#how-much-for-a-postmark)

<!-- page -->

## One change on the first visit

Here are two possible lists of marks. The first breaks after visit four. The second keeps the fourth and fifth pieces together.

~~~text
0  1  3  4   5  10  12  14  17
0  1  3  8  10  12  13  14  17
~~~

Try the runs on alternate sides. Then take the differences from each mark to all later marks. You get both envelopes and the whole bag on the preceding page either way. To [check every possibility](https://github.com/Protonk/Dovetail/blob/main/experiments/run_distances.py), choose the seven inner marks from the positive distances below seventeen. Each occurs as a distance from zero. There are just these two lists after checking both envelopes.

**Keep resetting the ruler.** Can we change the timetable so that the maker gives herself away? Tell her to multiply $k$ by twelve on the very first visit. After that use four as usual. Give this instruction before the word is chosen.

Suppose I draw $(n-1)/n$. No other positive denominator $m$ of the same form can give that reading.

$$
\forall n,m\in\mathbb R,\quad (n-1)m=(m-1)n\iff n=m
$$

For a block of $d$ visits starting at zero, $n=144\cdot16^{d-1}=9\cdot16^d$. Starting anywhere else, $n=16^d$. Separate out the multiples of three. For each of these divide by nine and read the exponent of sixteen. You have recovered **all the positive marks** simply by finding the distances from zero.[^first_row]

The argument works for a word of any positive finite length. Put back the first envelope and you have the whole word. Without that first envelope, exchanging left and right would still pass every distance test.

**Let the maker move the twelve to the last visit.** Keep that move from the reader. Now the multiples of three pick out distances to the end. The reader writes down the reflected list. Even checking the whole bag of fractions against that list and the reader’s timetable will pass. A separate record of the runs in each envelope might give the game away.

We paid for a public change of timetable and exact readings. At length $d$ the two fractions we separated differ by just $8/(9\cdot16^d)$. How late can I keep finding names with the same pencil?

[^first_row]: In any file of blocks using these denominators, $9\cdot16^d$ occurs exactly when the file includes the block starting at zero of duration $d$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#first_row) · [Which Ten? p.107](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#can-i-put-back-the-names) · [Other End p.38](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-if-the-attendant-moves-the-zero) · [How Deep? p.46](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#how-much-for-a-postmark)

<!-- page -->

## How close can I get to the last date?

Return to the timetable on page 12. Take two completed diaries. Suppose they first differ at visit $i$. The new piece has length $15r$ with $r=16^{-i}$. The remaining pieces together weigh $r$. Call the later contributions on the two left sides $x,y$, giving the new piece to the second diary.

$$
\begin{gathered}
\forall r,x,y\in\mathbb R,\quad
(0\le x\land x\le r\land 0\le y\land y\le r)\\
\Rightarrow (14r\le15r+y-x\land15r+y-x\le16r)
\end{gathered}
$$

The two diaries can never pay out the same amount. Even the closest pair stays $14r$ apart. This gives a price to [Cantor's diagonal argument](https://sites.pitt.edu/~jdnorton/teaching/paradox/chapters/Infinity_sets/infinity_sets.html). Write a list of diaries. For the $i$th letter of a new one reverse the $i$th letter of diary $i$. The new amount misses that diary by at least $14\,16^{-i}$. An earlier difference only improves the guarantee.[^cantor_diagonal]

**Try the actual rolls.** At this visit put $k=4^i$ and $q=(ka)^2$ using the inset on page 9. By page 12, $9r\le q\le100r/9$. The two squared heights are $64+q$ and $64+4q$. Their difference is at least $27r$. Every later difference is at most $100r/48$. The first disagreement is where the squared heights differ most.

**Keep the promise from page 13.** One at the first visit and at most one further one. The eventual amount is exactly $15/16$ if and only if the first visit was the last agreement.[^last_cut] Give me a second one at visit $j$. You have moved the last date by $j-1$ and added just $15\,16^{-j}$ to my envelope.

A request for a positive tolerance tells the maker when she may stop cutting for me. Suppose I ask her instead whether all the pieces she will ever put on my left are already there. Which part of her ruler would answer that?

[^cantor_diagonal]: The diary made by reversing letter $i$ in entry $i$ of a list misses that entry in saved length by at least $14\,16^{-i}$, numbering from one. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cantor_diagonal) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.31](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#30-can-i-ask-for-any-prime) · [How Deep? p.38](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#37-when-is-it-safe-to-forget)

[^last_cut]: With a one at visit one, the total is $15/16$ exactly when every later reply is zero. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#last_cut) · [Which Ten? p.99](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#will-you-give-me-the-factor-or-the-interval) · [Other End p.31](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#30-can-i-ask-for-any-prime) · [How Deep? p.38](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#37-when-is-it-safe-to-forget)

<!-- page -->

## 15. May I cut up the diary?

The maker has kept the timetable on page 19. She has another way to give me a hint. She takes a copy of the diary, writes one for left and zero for right, and gives me every four consecutive letters with their two envelope names. She keeps the places secret. I get all fourteen strips, including overlaps, and all shorter strips too.

First put a price on the drawer. At distance $d$ I read $1-16^{-d}$. Consecutive readings get closer. The last two, at 16 and 17, are $1-16u$ and $1-u$ with $u=16^{-17}$. If the same reading $x$ can stand for both, with error at most $e$, then

$$
\forall u,x,e\in\mathbb R,\quad
(1-u-x\le e\land x-(1-16u)\le e)\Rightarrow15u\le2e
$$

At equality their midpoint does stand for both. I ask for $2e<15u$. This is the cost of reading each slip by itself. Keep the exact run lengths in the two envelopes.

Here are the two possible diaries in the order of the two lines on page 20.[^turnpike_diaries]

~~~text
A    10010111110011000
B    10011111001101000
~~~

I must say whether the fourth and fifth pieces stayed together. For a second bet I choose a run boundary, allowing both ends, and pay the greatest number of visits from there to any boundary. I want to know the least I could pay with the diary open.

**Make a call.** I found 0010. Can you settle both bets?

**The maker objects.** She told me which envelope was which. She never told me which way to read a strip. Show me where she got the very same hint from the other diary.

[^turnpike_diaries]: On the four normalized distance-file realizations, keeping the separate sorted left and right run inventories leaves precisely A and B, whose words are 10010111110011000 and 10011111001101000. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_diaries) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [Other End p.40](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill) · [How Deep? p.48](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#40-how-long-a-strip-shall-i-buy)

<!-- page -->

## What was on the back of my hint?

On A read visits 2 through 5. On B read visits 13 through 16 backwards. The pieces split on A and stayed together on B. On A the cheapest boundary is 10 and costs ten. On B it is 8 and costs nine. The hint has lost both bets.

Allow the maker two permissions. She may turn a strip round. She may exchange the envelope names on it. She chooses afresh for **each strip**. I see its class under the permitted changes. How long a strip must I buy to settle the bets?[^turnpike_permissions]

| Turn | Exchange | First length | A class to count | A | B |
|---|---|---:|---|---:|---:|
| No | No | 4 | 0010 | 1 | 0 |
| Yes | No | 5 | 01001 | 1 | 0 |
| No | Yes | 6 | 001100 | 2 | 1 |
| Yes | Yes | 6 | 001100 | 2 | 1 |

To check the lower bounds, slide each shorter window along both rows. Write the first permitted spelling in dictionary order. Sort the answers. Every shorter list agrees. With both permissions denied this test through length $k$ is called [$k$-abelian equivalence](https://arxiv.org/pdf/1302.3783#page=1).

**Why does the last permission cost nothing?** Mark a change by one, a repetition by zero. Here is what a single pair tells me.

$$
\begin{gathered}
\forall x,y,a,b\in\mathbb Z,\quad
(0\le x\land x\le1\land0\le y\land y\le1\\
\land0\le a\land a\le1\land0\le b\land b\le1)\\
\Rightarrow((x=y\iff a=b)\iff
((x=a\land y=b)\lor(x=1-a\land y=1-b)))
\end{gathered}
$$

Choose the first letter. All the others follow from the changes. Reversing a strip reverses its changes.[^turnpike_changes] Both 001100 and 110011 give 01010, which reads the same backwards. Count the overlaps. A single yes to its presence would still let the maker win.

[^turnpike_permissions]: For the two surviving diaries, the complete overlapping strip reports first distinguish at allowances 4 with neither permission, 5 with reversal only, 6 with exchange of envelope names only, and 6 with both permissions. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_permissions) · [Which Ten? p.108](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#21-shall-i-send-nine) · [Other End p.39](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#33-which-way-did-the-pencil-slip) · [How Deep? p.48](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#40-how-long-a-strip-shall-i-buy)

[^turnpike_changes]: For two binary strips of equal length, their adjacent-change words agree up to reversal exactly when the strips agree up to reversal and bitwise complementation. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_changes) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [Other End p.39](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#33-which-way-did-the-pencil-slip) · [How Deep? p.49](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-else-could-be-in-the-drawer)

<!-- page -->

## One more letter than changes

Write the changes between visits. The first and last marks on page 20 were put there by hand. Neither records a change.

~~~text
A    1011100001010100
B    1010000101011100
~~~

With both permissions, buying all strips of six visits gives me exactly the reversible strips of five changes. On A find 01010 beginning at the ninth and eleventh gaps. On B begin at the seventh. Keep the shared middle letters. The maker never had to tell me which end was which.

**What if I need a much longer diary?** Repeat each letter $a$ times for a positive integer $a$. Multiply the distances and the run inventories by $a$ too. If I am reading fractions, I must now put $u=16^{-17a}$ in the pencil test. Every possible mark has to be a multiple of $a$ since its distance from zero is in the drawer. Divide through and we are back to the two diaries. The bills are now $10a$ and $9a$. Ask whether visits $4a$ and $4a+1$ went together.

Take a row whose first distinguishing length was $k$. Number positions from one in a stretch of $k$ blocks. Let the strip start at $x$ in the first block and finish at $y$ in the last.[^turnpike_stretch]

$$
\begin{gathered}
\forall k,a,x,y\in\mathbb Z,\quad
(2\le k\land1\le a\land1\le x\land x\le a\\
\land(k-1)a<y\land y\le ka)
\Rightarrow ((k-2)a+2\le y+1-x\\
\land(y+1-x=(k-2)a+2\iff x=a\land y=(k-1)a+1))
\end{gathered}
$$

All shorter strips touch fewer than $k$ blocks. For each old strip of blocks, take all cuts of the required length touching both outside blocks. These contributions agree, since a turn pairs the cuts from opposite ends and an exchange changes all their names together.

At equality each old strip of $k$ letters contributes once. Keep one letter at each end and $a$ copies of every letter between. You can read the old strip back, even up to the permitted changes. The contributions from fewer blocks still agree. The first difference survives.

The new lengths are $2a+2,3a+2,4a+2,4a+2$. The maker can give me an arbitrarily long strip and still leave me an arbitrarily large unpaid bill.

[^turnpike_stretch]: For $k$ consecutive blocks of $a$ letters with $k$ at least two and $a$ positive, a strip touching both outside blocks needs at least $(k-2)a+2$ letters. Equality forces the last letter of the first and the first of the last as endpoints. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_stretch) · [Which Ten? p.109](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-do-i-know-when-to-shut-the-drawer) · [Other End p.40](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill) · [How Deep? p.50](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#a-million-empty-places)

<!-- page -->

## 16. Which piece did you charge me for?

The maker has brought back her drawer from page 19. I get the thirty-six distances and the two sorted lists of runs. I still know that she began on the left. This time she wants to see whether I can check a bill.

Number the nine run boundaries from 0 through 8. Write $y_j$ for the number of visits completed at boundary $j$. There are two possible lines, in visits.

~~~text
boundary     0  1  2  3   4   5   6   7   8
A            0  1  3  4   5  10  12  14  17
B            0  1  3  8  10  12  13  14  17
~~~

She announces her rule before choosing. She will cover boundary two on her own line and use the other eight readings to predict it. She gives me the weights of her prediction less the truth. The minus one under the cover subtracts the true answer.

~~~text
boundary     0  1  2   3  4  5  6   7  8
weight      -1  4 -1  -8  5  2  3  -6  2
~~~

This rule will return the correct answer for **any quadratic in the boundary number**.[^cut_moments] Add the weights. Then take the sums from the right, beginning at each boundary $j=1,\ldots,8$. Call them $S_j$. You will find both $\sum S_j=0$ and $\sum jS_j=0$. A quadratic rises by

$$
\begin{gathered}
\forall a,b,c,j\in\mathbb Z,\quad
(aj^2+bj+c)-(a(j-1)^2+b(j-1)+c)\\
=a(2j-1)+b
\end{gathered}
$$

Each rise persists. Multiply it by the corresponding sum from the right. Call this its charge. All the charges together give the signed error.

She tells me she predicted three. She uncovers a three. **Did the run with the greatest absolute price per visit make the largest absolute charge?** Make an early call and find a rival.

[^cut_moments]: The public weights, including minus one at the covered boundary, annihilate constants, linear readings and quadratic readings in the boundary number. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_moments) · [Which Ten? p.110](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#22-did-the-worst-cut-do-it) · [Other End p.41](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#34-read-the-weights-from-the-right) · [How Deep? p.51](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#41-how-far-apart-can-the-two-cuts-be)

<!-- page -->

## She paid me back to the penny

**A hint to ask for.** Was there a run of more than three visits before the fourth boundary? Make your last call before adding up the columns.

~~~text
run            1   2    3    4   5   6   7   8
price          1  -3   -2    6   1  -1  -4   2
length A       1   2    1    1   5   2   2   3
charge A       1  -6   -2    6   5  -2  -8   6
length B       1   2    5    2   2   1   1   3
charge B       1  -6  -10   12   2  -1  -4   6
~~~

Both charge rows total zero. The fourth run has the highest price per visit. On A it is beaten by the seventh. On B it wins.[^cut_diaries] A yes to the hint selects B. The short strip 0010 on page 22 also settles the question if I know which way to read it.

The maker was able to send me the whole distance drawer, the contents of each envelope by run length, her true reading and her estimate. She kept the order of the runs to herself.

**Could she put the highest price wherever she liked?** I asked her to try the fifth run. This seems a friendly request. On A it has five visits to help it along.

Give her complete freedom to choose new signed step prices $a,b,c,d,e,f,g,h$ in run order. Require that her rule still come out exactly right on both diaries. Subtract the two bills.

$$
\begin{gathered}
\forall a,b,c,d,e,f,g,h\in\mathbb R,\quad
(a+2b+c+d+5e+2f+2g+3h=0\\
\land a+2b+5c+2d+2e+f+g+3h=0)\\
\Rightarrow4c+d=3e+f+g
\end{gathered}
$$

There is still quite a lot of freedom. Which other promises did we make her keep?

[^cut_diaries]: On the two surviving diaries, the announced rule gives zero error in both cases. Its unique largest unit price is at cut four. The largest actual charges are at seven on A and four on B. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_diaries) · [Which Ten? p.111](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-he-put-under-the-cover) · [Other End p.42](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-many-signals-must-i-try) · [How Deep? p.53](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#give-me-a-number-of-places)

<!-- page -->

## The price she could not name

She must still reproduce quadratics. Her prices therefore sum to zero, as do the prices multiplied by their run numbers. Try the linear and square readings separately to see the necessity.

Take ten copies of the zero bill on A and one on B. Subtract nine copies of the sum of prices and twice the sum weighted by run number. What remains is $9b-5d+33e-2g+8h=0$.

Let $m$ bound the absolute prices at runs two, four, seven and eight. Use just one side of each bound.

$$
\begin{gathered}
\forall b,d,e,g,h,m\in\mathbb R,\quad
(33e=-9b+5d+2g-8h\\
\land -m\le b\land d\le m\land g\le m\land -m\le h)
\Rightarrow11e\le8m
\end{gathered}
$$

Change all signs. The fifth price in magnitude is at most **eight elevenths** of the greatest of those four.[^cut_obstruction] She cannot make it the most expensive unit.

**Can she spend the whole allowance?** Try these two price lists. Divide the first by 29 and the second by 16.

~~~text
run        1    2    3    4    5    6    7    8
first     -3  -22    7   22   16  -20   22  -22
second    13  -13    3   13   14   -8   -9  -13
~~~

To get the error weights put a zero at each end and subtract each price from its predecessor. At boundary two you get minus one after division. Omit this entry to get the prediction rule.

The first list keeps every promise. It attains $16/22=8/11$. On A the fifth charge has magnitude $80/29$. Even the eighth, its nearest rival, reaches only $66/29$.[^cut_attained]

The second list still gives zero on both diaries and reproduces linear readings. Its sum weighted by run number is $-97/16$. We have let go of the square. Now the fifth unit can cost the most.

Which promise would you have asked her to repeat before letting her choose the line?

[^cut_attained]: The row with divisor 29 attains the ratio $8/11$ at five and makes five the sole largest charge on A. With quadratic reproduction dropped, the row with divisor 16 puts the largest unit price at five as well. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_attained) · [Which Ten? p.111](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-did-he-put-under-the-cover) · [Other End p.42](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-many-signals-must-i-try) · [How Deep? p.55](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#farther-by-count-nearer-by-distance)

[^cut_obstruction]: For any step row annihilating both run lists, the constant list and the list of indices, the fifth magnitude is at most eight elevenths of any common bound on magnitudes two, four, seven and eight. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_obstruction) · [Which Ten? p.110](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#22-did-the-worst-cut-do-it) · [Other End p.41](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#34-read-the-weights-from-the-right) · [How Deep? p.52](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#which-unit-costs-the-most)

<!-- page -->

## 17. Which pins did we agree to meet at?

The maker has put away the diary. She has my first piece of string, nine units long. She will let me fasten one end at the bottom pin. I must tell her in advance which pin I mean to visit.

Take even $n\ge4$ places round each ring of the lantern, radius six and height eight. Divide the height into $n^3$ strips. The turn between rings is $\pi/n$. When I double $n$ the maker multiplies the vertical count by eight. Every old pin stays.

**Two appointments.** On every sheet walk up the same line of altitudes. Stop after $n$ strips for the first appointment. Continue to strip $n^2$ for the second. Both stops are at pins directly above the departure, since both counts are even.

![With four places round each ring, the two stops on the same walk. The horizontal and vertical rulers are shown separately.](near-stops.svg){width=96%}

It takes more and more steps to reach either appointment. The second pin is only $8/n$ above my hand. The first is $8/n^2$ above it. If I may lift the string on the fold I can reach both from the bottom.

Keep the string on the paper. Before working out the lengths, try to say on which sheet both pins will first come within reach.

For a calculation put $a=6(1-\cos(\pi/n))$, $b=n^2a$. Use $27\le b\le30$ from page 11. Let $h=8/n$ be the longer chord. The square of one altitude is $(8/n^3)^2+a^2$. Call the two squared paper distances from the bottom $S$ and $L$.[^near_steps]

$$
\forall n,d,S,L\in\mathbb R,\quad
(S=n^2d\land L=n^4d)\Rightarrow L=n^2S
$$

How much of the journey did I pay for when I measured a single strip?

[^near_steps]: For squared lengths $S=n^2d$ and $L=n^4d$, the longer count gives $L=n^2S$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_steps) · [Which Ten? p.113](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#23-would-one-more-coefficient-do-it) · [Other End p.48](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#who-moved-the-crest) · [How Deep? p.56](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#42-name-a-day-after-which-i-may-stop-counting)

<!-- page -->

## They have both come back to my hand

The line of altitudes is straight on the developed paper. Any path on it must pay at least the change of height on the development, even if it winds round. Thus these are the shortest distances on the paper. Put $d=(8/n^3)^2+a^2$ in the calculation on page 28.

We have $L=h^2+b^2$ and $n^2 S=L$. Here is all the precision I need.[^near_strip]

$$
\begin{gathered}
\forall n,b,h,S,L\in\mathbb R,\quad
(4\le n\land27\le b\land b\le30\land nh=8\\
\land n^2S=h^2+b^2\land L=h^2+b^2)\\
\Rightarrow(0<h\land h\le2\land S<81\land729\le L\\
\land L\le904\land L=n^2S)
\end{gathered}
$$

The string reaches the first appointment on every sheet. It misses the second on every sheet. On the smooth copy the same paper distances apply. I have allowed no lifting in either test.

**Are the two stops themselves getting close?** The chord between them is $8/n-8/n^2$. On the paper the distance between them is $(1-1/n)\sqrt L$. Since $b\to3\pi^2$, this last distance tends to $3\pi^2$.

The two appointments have come back to my hand in space. They have separated by nearly thirty units along the paper. I kept every old pin, but I chose a new pair of pins every time.

**Try another stopping rule.** Stop at any even strip $q$ up to $n^3$. The chord is $8q/n^3$. The paper distance is $(q/n^2)\sqrt L$. Thus I get home in space precisely when $q/n^3\to0$, and on the paper precisely when $q/n^2\to0$. I used the positive lower bound on $L$ in the second answer.

The maker now wants to choose the stop herself. She says she can send me a number on a different ruler. I am to tell her where to put the other end of the string.

[^near_strip]: For $n\ge4$, $27\le b\le30$, $nh=8$ and $n^2 S=L=h^2+b^2$, we have $S<81$ and $729\le L\le904$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_strip) · [Which Ten? p.117](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#could-the-last-gap-win) · [Other End p.47](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#now-start-with-the-missing-weights) · [How Deep? p.57](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#a-price-good-at-every-cut)

<!-- page -->

## Send me the number before you name the pin

The maker folds a ruler by writing $s=1-2x^2$ at radius $x$. She reads $x=j/m$ with $m$ a positive integer. Her number is the distance from the centre on this folded ruler, magnified $m$ times.

$u=m(1-s)=2j^2/m$.

She offers either one or three as her destination. I call it $c$. She must certify that her present $u$ is within a twelfth of $c$. She may send a different $j$ each day.

**Here is the conversion we agree on before she chooses.** Take $n$ even and at least eight. The maker puts a pin at the nearest even strip $q$ to $n^2 u/4$, choosing the earlier strip at a tie. There is room, since $0<u<4$. What I receive on my ruler is $v=4q/n^2$. Its error from $u$ is at most $4/n^2$, less than a twelfth.[^near_round]

$$
\begin{gathered}
\forall n,q,u,v\in\mathbb R,\quad
(8\le n\land n^2 v=4q\\
\land4q-n^2u\le4\land n^2u-4q\le4)\\
\Rightarrow(12(v-u)\le1\land12(u-v)\le1)
\end{gathered}
$$

At $m=n^2/4$ the instruction is especially short. Take $2j^2$ strips. Every mark is exact. The error in the maker's original report remains hers to pay.

**Cover the counts.** Only the maker sees $c,j,q$ and the certificates. An attendant does the walking out of sight. The reader receives just the two replies from the string, first on the paper, then lifted off the fold. A clock or a view of the stopping pin would be another instrument.

I have spent two twelfths of a unit. Can I still tell which number she meant to send?

[^near_round]: With $n\ge8$, $n^2v=4q$ and $|4q-n^2u|\le4$, the error $|v-u|$ is at most a twelfth. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_round) · [Which Ten? p.113](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#23-would-one-more-coefficient-do-it) · [Other End p.48](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#who-moved-the-crest) · [How Deep? p.58](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#give-me-the-timetable)

<!-- page -->

## Ask the string for one bit

Write $Y$ for the square of the new paper distance from the bottom. The conversion gives $16Y=v^2 L$. Take both twelfths. If she meant one, I have $5\le6v\le7$. If she meant three, I have $17\le6v\le19$.

Here is the test using the same nine units as before.[^near_bit]

$$
\begin{gathered}
\forall v,L,Y\in\mathbb R,\quad
(729\le L\land L\le904\land16Y=v^2 L)\\
\Rightarrow((5\le6v\land6v\le7\Rightarrow Y<81)\\
\land(17\le6v\land6v\le19\Rightarrow81<Y))
\end{gathered}
$$

Use $49\cdot904<36\cdot16\cdot81$ for the first reply and $289\cdot729>36\cdot16\cdot81$ for the second. The chord is $2v/n$. It is short enough either way.

~~~text
                         on the paper       lifted from the fold
      one                    reaches                reaches
      three                  short                  reaches
~~~

The reply on the paper settles the question. Permission to lift the string loses the distinction if I am given only the second reply.

**Try it once.** Take $n=16$, $m=128$. At $j=8$ the maker gets one exactly. At $j=14$ she gets $49/16$, a sixteenth above three. The pins are at strips 64 and 196. Neither needs rounding. Cover the counts and try the string.

**Who supplied the twelfth?** It is enough to know $12|2j^2-cm|\le m$. If the maker promises only that $2j^2/m$ tends to $c$, the test will eventually work. Her promise supplies no date.

At any finite round let her send precisely the same earlier numbers on both histories. Later she can approach either destination by rounding $\sqrt{cm/2}$ to the nearest integer as $m$ increases. The rounding changes $2j^2/m$ by at most $2\sqrt{c/(2m)}+1/(2m)$. All the earlier replies survive.

I need her receipt for **this** round if I am to know when to trust the bit.

[^near_bit]: If $729\le L\le904$ and $16Y=v^2L$, then $5\le6v\le7$ implies $Y<81$ and $17\le6v\le19$ implies $Y>81$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_bit) · [Which Ten? p.118](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-would-i-charge-for-my-answer) · [Other End p.46](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#is-this-the-last-matching-report) · [How Deep? p.60](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-would-a-twelfth-cost)

<!-- page -->

## A rehearsal without the receipt

The maker offers me two lists of indices. I know which two lists she can use, but I cannot see which one she chose. We agree to try the conversion twice on the **same** lantern with $n=16$. This time she makes no promise about a twelfth.

~~~text
                  first appointment      second appointment
       m                  63                     64
       A                  13                      3
       B                   9                      9
~~~

At the first appointment $m$ is one short of $n^2/4$. The pin must be rounded. Work it out before reading the next line.

The two stops on A are 344 and 18. On B they are 164 and 162. For instance, on A the first request is $128\cdot169/63$, just over 343. The next is exactly $2\cdot3^2$.

Both first stops are beyond the string on the paper. The second stop on A has come back within reach. On B it is still too far away. A count at least 162 costs at least $162\cdot27/256$ on the paper, while eighteen costs at most $18\sqrt{904}/256$. Even the longest chord costs less than one.[^near_rehearse]

$$
\begin{gathered}
\forall L\in\mathbb R,\quad (729\le L\land L\le904)\\
\Rightarrow (18^2 L<81\cdot256^2\land81\cdot256^2<162^2 L)
\end{gathered}
$$

The attendant therefore knows which list was used. May she say whether its destination is one or three?

Try A. At the second appointment its number is $18/64$. It misses even one by much more than a twelfth. The string has done exactly what I asked it to do. What would entitle me to date the first time I could have used its answer for the other question?

[^near_rehearse]: Throughout $729\le L\le904$ one has $18^2L<81\cdot256^2<162^2L$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_rehearse) · [Which Ten? p.114](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#suppose-i-had-said-twelve) · [Other End p.44](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#35-leave-the-coefficient-file-open) · [How Deep? p.61](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#thirteen-steps-out-and-ten-steps-back)

<!-- page -->

## 18. Can you put the pin back?

I am lending you the lantern with sixteen places round each ring. I have marked ten pins on the walk up the altitudes. I shall choose one, let you try the nine units of string from the bottom on the paper, then cover the walk. Tomorrow a new attendant must put my finger back on the pin I chose.

You may keep a diary and check her work. You cannot speak to her.

![The ten pins by strip count. I shall take a reading at one of the two stations below the line.](again-pins.svg){width=96%}

Give each pin a name $j$ from $-4$ through 5. Its strip count is $q=88-12j$. All the counts are even. On this fold the direct chord costs $8q/4096=q/512$. The most expensive chord costs $17/64$. If I let you lift the string at once it reaches every pin.

**Leave it down.** We measured the square of the paper distance to strip 256 in §17. Call it $L$. Each strip costs the same, so the square of the price to my pin is $q^2L/256^2$. We have enough accuracy already.[^again_pins]

$$
\begin{gathered}
\forall L\in\mathbb R,\quad (729\le L\land L\le904)\\
\Rightarrow(76^2 L<81\cdot256^2\land81\cdot256^2<88^2 L)
\end{gathered}
$$

There are no pins in my list between 76 and 88. The string answers exactly the question **is the name positive?**

I offer the attendant an unsigned count of strips from station 88 or station 82. I tell her which station I used. You can leave her a single yes or no about the pin. You have to choose the question before I choose the station.

Will you want permission to lift the string?

[^again_pins]: For $729\le L\le904$ the square price $81\cdot256^2$ lies strictly between $76^2 L$ and $88^2 L$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_pins) · [Which Ten? p.120](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#24-can-you-give-me-my-point-again) · [Other End p.50](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-much-of-the-middle-do-you-need) · [How Deep? p.64](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#may-i-charge-for-looking-at-forty-four)

<!-- page -->

## Six strips from the station

I say 82 and six strips. Write down both places I might have gone. Which one can you reach on the paper?

The two answers are 76 and 88. The first is within reach. The second is beyond it. If the attendant has the reading you took before I covered the walk, she knows where to put my finger.

Let the station be $88-6t$ for $t=0,1$. An unsigned count gives $6|2j-t|$. Two pins equidistant from the station either coincide or add to twice its position.[^again_station]

$$
\begin{gathered}
\forall j,k,t\in\mathbb Z,\quad
(88-12j=88-12k\\
\lor(88-12j)+(88-12k)=2(88-6t))\\
\iff(j=k\lor j+k=t)
\end{gathered}
$$

Two distinct names adding to zero or one have opposite answers to your question. So the string on the paper always suffices.

**Could you have asked anything else?** Begin at the pin on station 88. Reflect first across 82, then across 88, and continue in turn while you can. Write the names of the pins.

~~~text
      0     1    −1     2    −2     3    −3     4    −4     5
~~~

Your answer must change at every step. You may exchange yes and no. That is the whole choice.

Now cover my pin and choose it uniformly from the ten. Always use 82. The attendant sees the count and tosses a fair independent coin for the side. Each count occurs with probability $2/10$ and each side with probability $1/2$ given the count. She returns every pin with probability $1/10$. She gets **my** pin only half the time.

At 88 she can guarantee two pins even if she loses your answer. One is 88. Look for the other at the end of the walk where the reflection first fell off my list.

[^again_station]: The unsigned strip count from station $88-6t$ to pin $88-12j$ is $6|2j-t|$. Equal counts mean $j=k$ or $j+k=t$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_station) · [Which Ten? p.121](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-day-did-you-lose-it) · [Other End p.49](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#36-could-you-do-it-again) · [How Deep? p.65](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#one-account-for-the-two-evenings)

<!-- page -->

## The attendant gets a better gauge

The attendant can no longer see your yes or no. You set a dial to $v=2$ if the string reached and $v=1$ if it fell short. The maker chooses $u=1$ or 2 independently. She engraves a scale with reading $6u+6v(x^2-1)$ at position $x$. She covers the dial.

On day $d=1,2,\ldots$ a fresh attendant gets the station, the unsigned count, the exact reading $6u$ at the right end and one reading at $x=d/(d+1)$ with any error of magnitude at most $12/(d+8)$. That is all. The pin, dial and scale stay fixed.

**Make an early call.** At station 82 the count is six. The end reads 6. On day five the gauge reads $13/4$. Put my finger back if you can. Write down what could make you change your mind.

**A hint.** How far from the middle of two true readings must you be willing to stray to make both possible? Try the same count a day earlier, with a reading of $42/25$.

On day four the true readings for $v=1,2$ are $96/25$ and $42/25$. An error of one is allowed. The latter reading forces 76. On day five $25/6$ and $7/3$ are each $11/12$ from the reported value. Both pins pass. The error has gone **down**.

Multiply the half separation and the allowance by $(d+1)^2(d+8)$ and call the results $h,e$.[^again_pin_early]

$$
\begin{gathered}
\forall d,h,e\in\mathbb Z,\quad
(h=3(2d+1)(d+8)\land e=12(d+1)^2)\\
\Rightarrow(h\le e\iff (2d+1)(d+8)\le4(d+1)^2)
\end{gathered}
$$

Subtract the left side of the last inequality from the right. The result is $(d-5)(2d+1)+1$. It is negative through four. Until then the two intervals are disjoint. On those four visits the attendant can recover your yes or no and therefore **every** pin at either station.

[^again_pin_early]: At either station, an equal count and a shared allowed probe reading with the same outside value on days one through four force the same pin. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_pin_early) · [Which Ten? p.120](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#24-can-you-give-me-my-point-again) · [Other End p.51](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#the-better-instrument-arrives) · [How Deep? p.62](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#43-can-you-send-me-my-colour-again)

<!-- page -->

## Who kept the fourth slip?

You object. I told you the pin stayed put. If you saw $42/25$ on day four you can still point to 76 on day five. Even my new reading checks out. Where is your rival history?

It need only agree on what the **attendant** receives. Send her the midpoint on every visit from five onward. The allowance now covers half the separation. Keep 76 on one walk. On the other use the name $k=t-1$.[^again_pin_late]

$$
\begin{gathered}
\forall t,k\in\mathbb Z,\quad
((t=0\lor t=1)\land k=t-1)\\
\Rightarrow(k\le0\land76+(88-12k)=2(88-6t))
\end{gathered}
$$

At 82 use 88. At 88 use 100. The same two pins work forever at the chosen station. Your old slips can distinguish them. No slip in her hand need do so.

**Can I put all the rivals in boxes?** Take three intervals of radius one about 0, 2 and 4. The first two meet. So do the last two. No reading serves both the first and last. I cannot make sharing a possible reading mean belonging to the same box.

Here I can. Through day four put each pin by itself. Afterwards group by the unsigned count. The two dial settings now share a midpoint, so any two pins with the same count can leave exactly the same report. The readings keep changing. No two pins in a box can ever be separated into different boxes under these terms.

**Last call.** Suppose the maker kept one clause covered. Either she keeps the stated allowances forever or from day six she cuts them to $1-x^2$. That would be less than the half separation $3(1-x^2)$ at every later visit. In both contracts the fourth visit works and the fifth can fail.

Start a fresh diary. Pick 76 and let the gauge happen to read exactly every day. Hand the reader the entire diary, including the answers the attendants gave. They can all have put my finger on 76. Even now the reader cannot decide whether there was a last day on which every pin could be restored. That depends on what else the gauge was allowed to say.

On day seven open the clause promising the original schedule forever. Now the reader can certify day four. Pass the fourth slip to the next attendant with the end reading and the station count and that date ceases to be final.

You have not moved a pin. What did you just let across the fold?

[^again_pin_late]: On every day from five onward the pins indexed by $1$ and $t-1$ are distinct, have equal counts at station $88-6t$ for $t=0,1$, and allow the same midpoint despite opposite labels. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_pin_late) · [Which Ten? p.121](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#which-day-did-you-lose-it) · [Other End p.52](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#may-i-see-the-terms-of-hire) · [How Deep? p.63](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-did-you-know-at-forty-five)

<!-- page -->

## 19. Will you take it taut?

I shall keep the lantern with sixteen places round a ring and the string nine units long. I have put away the ten pins. I can set a new pin **anywhere** on the line of altitudes, measured from the bottom on the unfolded paper. For the moment the string must stay on the paper.

One attendant takes the string taut. The other wants a little to spare, however little. I have engaged one of them for the whole run. I have sealed the name.

Here is what I pay for before you play. A dial makes $z=2-1/\log_2(3/2)$ turns between visits. Its initial reading is $x$ modulo one. I have set $e=7z-2$. At visit $j+1$, beginning with $j=0$, I put the pin at distance $10-e-\{x+jz\}$. The dial and the setting are exact. You can check my conversion for a dial reading $x$ and distance $y$.[^seam_string]

$$
\begin{gathered}
\forall e,x,y\in\mathbb R,\quad y=10-e-x\Rightarrow\\
((y\le9\iff1-e\le x)\land(y<9\iff1-e<x))
\end{gathered}
$$

My first slip says that by visit thirty-one the attendant has accepted a fraction **one** of all starts. I use length on the dial. You may ask for this fraction on every other visit too.

Make an early call. Write down which attendant I employed and whether you would send your friend round the dial on the strength of the slip. Can you make the other attendant sign it?

[^seam_string]: For $0<e<1$, the two strip tests at observation $j+1$ agree with testing the paper distance $10-e-\{x+jz\}$ against nine with the corresponding inequalities. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_string) · [Which Ten? p.125](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#the-slip-already-in-the-drawer) · [Other End p.53](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#37-how-much-of-the-tower-got-wet) · [How Deep? p.66](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#44-how-many-floors-shall-i-order)

<!-- page -->

## Would a lift help?

First check that I have room. On this lantern each strip rises $8/4096$. The radial change across a strip is between $27/256$ and $30/256$ by the bounds on page 11. So ninety-six strips give more than ten units on the paper. The path over the altitudes develops straight.

Every pin in the game lies in those first ninety-six strips. On the fold the path goes in and out in the same radial plane. The radial shortfall $a$ never exceeds one strip's, and the rise $h$ is at most $96/512$.[^seam_fold]

$$
\begin{gathered}
\forall a,h\in\mathbb R,\quad
(0\le a\land256a\le30\land0\le h\land512h\le96)\\
\Rightarrow a^2+h^2<1
\end{gathered}
$$

Give me leave to lift the string clear of the paper on this fold and both attendants accept every pin on the first visit. You have just lost a way of telling them apart.

Put the string down again. The only possible dispute on visit $j+1$ is a pin exactly nine away. That fixes one starting point modulo one. However many visits you order, finitely many individual points will cost nothing in your fraction. Your rival can sign **every** fraction you receive.

Here is a hint you may decline. Set the dial so that you will see zero on visit thirty-one. Count back seven places. Keep going after you have seen zero. Ask the attendant to save the first receipt for that start.

[^seam_fold]: If the radial and vertical displacements lie between zero and $30/256$, $96/512$ respectively, their squared lengths sum to less than one. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_fold) · [Which Ten? p.126](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#the-two-dates-on-each-complaint) · [Other End p.54](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#keep-the-little-interval-still) · [How Deep? p.67](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#take-the-top-floor-off)

<!-- page -->

## A receipt for a single pin

Take the hint. I agree to use $x=-30z$. You may check the following three entries before opening the receipt.[^seam_named]

$$
\begin{gathered}
\forall z,x,e,d\in\mathbb R,\quad
(x=-30z\land e=7z-2\land d=7-24z)\Rightarrow\\
(x+23z=-2-e\land x+30z=0\land x+54z=7-d)
\end{gathered}
$$

![Three visits from the same start. The tick marks nine. The break skips 0.95 units.](seam-pin.svg){width=96%}

Here $0<d<e<1$. Check $9/31<z<7/24$ by $3^{53}>2^{84}$ and $3^{41}<2^{65}$. The first of these three pins takes all nine. The middle pin is out of reach. At the last there is $e-d$ to spare.

I send you a receipt dated **55** for the first acceptance. Make your last call. Have I also shown you the last day on which anybody could still have been waiting?

You can identify my attendant already. Anyone accepting a taut string would have signed by visit 24. To check my honesty you still have some work. I have shown you three entries in a diary of fifty-five. Perhaps I tore out an earlier acceptance. Perhaps I had no right to issue the first slip at all.

[^seam_named]: For the stated step, the pin started at $-30z$ first permits contact at 24 and first permits slack at 55. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_named) · [Which Ten? p.127](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#did-eve-ever-join-the-queue) · [Other End p.55](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#start-with-the-dry-part) · [How Deep? p.68](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#buy-them-one-at-a-time)

<!-- page -->

## Lay the string along the gap

Mark $\{jz\}$ for $0\le j<31$ on a circle. Slide the interval from $1-e$ to one back by the starting phase. An accepted pin is a mark in this interval, the right end always excluded.

Add seven modulo thirty-one to walk the marks in order. From $j<24$ you advance $e$, otherwise $d$. This tour visits all the indices and $24e+7d=1$. There is room to miss every mark only by leaving **both** ends out and fitting exactly into one of the twenty-four gaps of length $e$.[^seam_calendar]

The rival takes taut strings. He catches everyone by visit 31. Remove mark 30 and a gap of length $e+d$ opens, so he needs that last visit. My first slip was honest too. The starts I missed were individual points.

A gap starting at mark $k<24$ ends at $i=k+7$. To fit it, start the dial at $-iz$. My rival accepts at visit $u=k+1$. Mark $31+k$ goes $e-d$ beyond $k$ and is the first new mark in this gap. I sign at $v=32+k$.

$$
\begin{gathered}
\forall i,u,v\in\mathbb Z,\quad
(7\le i\land i<31\land u=i-6\land v=i+25)\Rightarrow\\
(v-u=31\land(v=55\iff u=24))
\end{gathered}
$$

Your friend drew the last gap. She was still waiting after 54. Had I mailed the receipt a week late she would have got through just as soon.

Move the dial back by $0<t<d$. The zero wraps round and both sign at 31. Move it forward instead by the same amount and both sign at 24. No other mark can get there first. The neighbouring gaps are at least $d$ wide. Exactly between these trials I kept her waiting until 55.

[^seam_calendar]: Counting the initial placement, the two deadlines over all starts are 31 and 55. Moving $-30z$ back or forward by $0<t<d$ gives both tests first dates 31 or 24 respectively. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_calendar) · [Which Ten? p.124](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#25-which-twenty-four) · [Other End p.56](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-comes-with-the-measurement) · [How Deep? p.69](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#the-floor-on-which-you-got-the-bill)

<!-- page -->

## 20. How much calculation does the string need?

On p.11 I left a question mark in the [first record](https://github.com/Protonk/Dovetail/blob/main/reports/lantern/first.txt). At nine places and twelve strips our bounds gave $4\le ma\le40/9$. The string on the roll needed $ma\le\sqrt{17}$. The bounds were honest. I can give you a way to settle this comparison on every one of the author's sheets with rational dimensions.

Take radius $R>0$, height $H>0$, $n\ge3$ places, even $m>0$ strips and rational length $s\ge0$. On the roll the square of the price is

$H^2+[mR(1-\cos(\pi/n))]^2$.

If $s<H$ stop short. Otherwise put $D=(s^2-H^2)/(mR)^2$ and $x=1-\sqrt D$. We reach if $x\le\cos(\pi/n)$. At $x\le0$ sign for the string. At $x\ge1$ send it back.

**Count the turns.** For $0<x<1$ write $x=\cos\phi$. Start $U_0=1$, $U_1=2x$. Form $U_{j+1}=2xU_j-U_{j-1}$. Stop at the first $U_{k-1}\le0$ for $2\le k\le n$ and sign. If none occurs, the string is short.

Indeed $U_{k-1}=\sin(k\phi)/\sin\phi$ by the addition formulas. The first step reaching or passing $\pi$ lands before $2\pi$. It occurs by $n$ exactly when $\phi\ge\pi/n$.

Keep rational pairs $a+b\sqrt D$ throughout. To multiply by $x$ use the following identity at $r=\sqrt D$.[^exact_root]

$$
\forall a,b,r,D\in\mathbb R,\quad (r^2=D)\Rightarrow (1-r)(a+br)=(a-bD)+(b-a)r
$$

For $b>0$ accept $a+b\sqrt D\le0$ just when $a\le0$ and $a^2\ge b^2D$. For $b<0$ accept if $a\le0$ or $a^2\le b^2D$. For $b=0$ read $a$ alone.

At $(9,12)$ [this test](https://github.com/Protonk/Dovetail/blob/main/experiments/exact_string.py) gives short. With six and eight as before, give me ten units instead. At $(3,2)$ I reach by equality. At $(8,2)$ the very same $x=1/2$ gives $U_2=0$ and $U_7=1$. Reading just the last sign would send the string back.

[^exact_root]: If $r^2=D$, multiplying the pair $(a,b)$ by $1-r$ gives $(a-bD,b-a)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_root) · [Which Ten? p.129](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-many-of-the-eight-did-you-need) · [Other End p.57](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#38-can-the-unmeasured-part-do-that) · [How Deep? p.73](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#watch-the-two-shortened-gaps)

<!-- page -->

## The fifth appointment

Now take the sixteen places and 4096 strips of p.31. Keep the nine units on the paper. The maker has to put the pin at the nearest even strip $q$ to $64u$, ties earlier. Thus $q-1<64u\le q+1$.

I shall buy the following [calculation from the maker](https://github.com/Protonk/Dovetail/blob/main/reports/exact-cuts/README.md). She has three possible sheets. On day $m$ she interpolates at $i/m$, $-m\le i\le m$, in degree at most $2m$ and reads at $1-1/(2m)$. She wants the largest charge in magnitude. Add the weights in opposite pairs outwards from the centre and multiply each running sum by the drop to the next radius, including the probe with weight $-1$. Number the gaps from zero. At any winning gap $j$ she reads $u=2j^2/m$, numbering the cut at the probe $m$.

Try the rounding alone at $m=128,j=1$. Here $64u=1$, so the pin goes to zero. The price comparison below works even if I allow either pin at a tie.

| Sheet | Destination | All readings from day five |
|---|---:|---:|
| $1-t^2$ or $1/(1+25t^2)$ | 1 | $0\le u\le8/7$ |
| $1-t^4$ | 3 | $2\le u\le18/5$ |

These ranges cost a finite comparison through 99 and bounds on neighbouring charges thereafter. I need only the ranges. On the first row $q\le74$ since $q\le64u+1$. On the second $q\ge128$ since $q\ge127$ and the stop is even. No stop exceeds 232.

The squared price is $q^2L/256^2$ with $729\le L\le904$ as on p.29. Here is the space between the two bills.[^exact_pins]

$$
\begin{gathered}
\forall L\in\mathbb R,\quad \\
(729\le L \land L\le 904)\\
\Rightarrow 74^2L<81\cdot256^2 \land 81\cdot256^2<128^2L
\end{gathered}
$$

Five is the first day from which I can always name the destination from **one current reply**. At four the two powers both have $j=2$ and the pin is at 128 for both. Even uncovering the pin would not separate them. A diary is worth something here. On day three the stops were 42, 0 and 170 in sheet order. Had I kept that reply on a fixed sheet, I would already know the destination on day four.

The maker can certify today that the fourth power stays within a twelfth from day 3267 on, and fails at 3266. On day five she sent me $18/5$. She missed three by $3/5$ and the string gave me the right answer.

[^exact_pins]: A paper strip count at most 74 is within reach and one at least 128 is beyond it throughout $729\le L\le904$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_pins) · [Which Ten? p.130](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#how-much-of-the-winning-place-do-i-need) · [Other End p.58](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#charge-the-square-before-rounding) · [How Deep? p.72](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#46-the-last-time-a-twelfth-failed)

<!-- page -->

## The attendant hands back ten pins

Go back to station 82. Write $q=88-12j$, $-4\le j\le5$, as on p.33. I make two tickets, one for either side. For each hidden pin I give the attendant the unsigned distance in strips from 82. Run the same distance out on the side named by the ticket. Try both tickets on every pin.

Of the twenty returns I get two of each pin. Did she ever put my finger in the wrong place?

**I have saved one more count.** Charge one copy to each original pin below 82 and two copies to each original above. On the first account every trial cost one copy. The attendant receives the same request just once. I do the copying.

| | Original below | Returned below | Original above | Returned above |
|---|---:|---:|---:|---:|
| One copy | 10 | 10 | 10 | 10 |
| With the charge | 10 | 15 | 20 | 15 |

Let $s$ be the excess of returns below in the first account and $t$ the excess below in the second. A move up contributes $(-1,-1)$ and a move down contributes $(1,2)$. A correct return contributes nothing. So $2t-3s$ counts mistakes. I get ten.

**Mistakes about what?** I counted the wrong sides. If the attendant respected the distance, the side also specifies the pin. Let $x$ be my position relative to the station and $y$ hers.[^exact_side]

$$
\begin{gathered}
\forall x,y\in\mathbb Z,\quad \\
(x^2=y^2 \land ((x\le 0 \land y\le 0) \lor (0\le x \land 0\le y)))\\
\Rightarrow x=y
\end{gathered}
$$

Suppose instead she could move my finger from 76 to 64 without anyone reading the distance. Both pins are below 82. This move costs nothing in either account of sides. She could even interchange 76 and 64 on every trial of an otherwise faithful return. Both accounts would still pass.

I can afford to forget the distances after checking them. I cannot give her permission to forget them first.

[^exact_side]: Equal unsigned distances and the same side of the station recover the same signed position. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_side) · [Which Ten? p.131](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#two-visits-without-drawing-lots) · [Other End p.59](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#keep-the-totals-and-lose-the-pairings) · [How Deep? p.70](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#45-would-you-have-had-to-leave-a-message)

<!-- page -->

## May I lift the string off a joint?

Lay a string of length $1/2$ straight on a square of side one. Pass out through a side and come in at the same place on the opposite side. Keep the direction. I can choose the start and the direction after the carpenter has finished.

He rules sixteen equal squares, four each way. He wets twelve of them, **including their boundaries**. What fraction of the string is he sure of wetting?

Leave the four squares in a row dry. I lay the string down the middle of the row. He gets nothing.

**Make him move just two squares.** Number the rows and columns from zero. Leave dry the places having both numbers even. Start the previous drawing with row zero dry. The carpenter wets two of its squares and dries two in row two. The measurement of area has not moved at all.

On the repeated drawing any two distinct dry interiors are at least $1/4$ apart. If my string visits more than one, at least $1/4$ is wet between visits. In one dry square the most I can keep dry is the diagonal, of length $\sqrt2/4$. I attain this length by following a diagonal and carrying straight on into the next wet square. Endpoints have zero length.

Write $d=\sqrt2/4$ and $x$ for the dry length. This gives the carpenter his exact lower bound on the wet fraction.[^exact_diagonal]

$$
\begin{gathered}
\forall d,x\in\mathbb R,\quad \\
(0<d \land 8d^2=1 \land (x\le d \lor 4x\le 1))\\
\Rightarrow 1-2d\le 1-2x
\end{gathered}
$$

He gets $1-\sqrt2/2$. This guarantee covers every placement, including my choice after inspecting the drawing.

**Now lift the string.** I have him wipe the ruling dry before I put it down again. He can return the same measurement of area on every square. I follow one joint and the whole string stays dry.

Even if he writes down which twelve squares he chose, there is one more instruction I want him to keep. Who was to have the edges?

[^exact_diagonal]: If $d$ is the positive diagonal with $8d^2=1$ and $x\le d$ or $x\le1/4$, the wet fraction is at least $1-2d$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_diagonal) · [Which Ten? p.131](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#two-visits-without-drawing-lots) · [Other End p.60](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#a-drawing-with-a-price-for-every-ray) · [How Deep? p.71](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#may-i-have-the-equation-back)
