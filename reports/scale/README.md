# What would stop the scale on Stein?

22 December 2026 · [Start with the checker](../machine/README.md) · [Predictions](before.md) · [First combined run](joint.txt) · [Ledger](../../CLAIMS.md)

The old question was whether a smaller interval could force a zero. Try a different question. **If we ever do get a proof, which of the measurements on our desk could have positive weight in it?**

Give three investigators Stein's equation $y^2+xy=x^3-x^2-79x+289$, conductor 234446. Keep the full local factors, sign $+1$ and known central zero. The observable is
$$
 x=L''(E,1)/4,\qquad g(z)=(2\pi/\sqrt{234446})^{-z}\Gamma(1+z)L(E,1+z).
$$
Then $g(z)=2xz^2+Bz^4+\cdots$ with $B>8$. If $x\ne0$ the order is two. If $x=0$ it is four. Suppose $x$ is nonzero, write $m/h=|x|$ with $m,h>0$ and keep both signs in play.

| Desk | What worked | What it left open |
|---|---|---|
| [Rational points](points.md) | The pair $(6,-1),(4,3)$ spans the unique subgroup of least positive height area $W$. We get $0.526<W<0.527$ without assuming a rank cap. The old four points generate a subgroup of index three in their saturation. | Even a sharp minimum for the rational points needs an inequality tying it to a nonzero complex reading. |
| [Modular paths](area.md) | Write $x=A-B_-$ as a difference of two positive areas. Both lie between $1.68501614674298$ and $1.68501614674305$. Their relative difference is less than $1.09\cdot10^{-271}$. | Only one area has been integrated independently. Its value and the strip enclosure give the other. The common part can absorb an increase of scale. |
| [Zeros](rings.md) | One split pair costs exactly two in an off-center annular count. Repricing the mesh error on the old 960 nodes extends the certified empty region from 446 to 451 annuli. | Two zeros can still fit in the unobserved part according to these inequalities. The control at 53771 pays two in the very first annulus. |

The improved interval is $[-3655355748,3655355747]10^{-280}$. We still have orders **two or four**. On the [paired timetable](../../notes/charles.md) the independent cap protects Alice's four. The new evidence cannot rule out Bob revising four down to two. It supplies no new date for the final pair.

## Throw away the inequalities with slack

For a table $M$ write each row as $u\cdot v\le0$. A rival needs $v_0>0$. Find **one common integer vector** $z$ satisfying every row with $z_0=0$. Mark a row if it attains equality there.

* Every exclusion combines the rows with nonnegative integer weights to leave just a positive coefficient on magnitude. At $z$ its value must be zero. Any strictly negative row must therefore get weight zero. [Rocq](../../Dovetail/ActiveRows.v#L36)
* If $v$ survives the marked rows, take $k=\max(\{0\}\cup\{u\cdot v:u\in M\})$. Then $v+kz$ survives the original table. Every unmarked row improves by at least one unit per copy. Magnitude stays fixed. [Construction](../../Dovetail/ActiveRows.v#L66) · [Equivalence](../../Dovetail/ActiveRows.v#L85)

When $z_1>0$ every new precision row $d m\le h$ is strict at $z$, for every finite $d$. It cannot help an exclusion on this table. [Precision theorem](../../Dovetail/ActiveRows.v#L99). This criterion also explains a success on [389a1](../machine/arithmetic.md#buying-the-constant-on-389a1). The independently proved period implication gives $h\le144m$ **on the nonzero branch**. It fails at zero magnitude and positive scale. The deletion argument is unavailable there.

There are two possibilities worth pursuing. One is a comparison justified specifically on the nonzero branch, as on 389. The other is an equality or a sharp inequality which rules out every positive-magnitude witness on the marked rows themselves. Merely excluding one candidate $z$ leaves the possibility of another.

## Put everything on the same table

Use the [row definitions](../../experiments/scale_joint.py) in order $(m,h,j,p,n,s,w,k)$. At scale one, $j$ is the [oriented fourth joined reading](../machine/arithmetic.md#can-a-fourth-moment-do-the-same-job), $p=A$, $n=B_-$, $s=|\zeta|^2$ for a split pair $\pm\zeta$, $w=W$ and $k$ is the outstanding count. Multiply all readings by $h$.

The table gives the strip bound, $j=m$, $p-n=\pm m$, intervals for both areas, $4s\le m\le5s$ from [the quartic remainder](orbits.md), the new upper radius bound, both bounds on $w$ and $k=2h$ on the nonzero branch. The last equality uses all the empty annuli. A split pair has to be somewhere.

Here is a common direction in this order, displayed after dividing by $10^{15}$.
$$
 z=(0,1,0,1.685016146743017,1.685016146743017,0,0.5265,2).
$$
Only rows 2–5, 10–11 and 14–15 are tight. On the positive branch start with $v=(9,0,9,9,0,2,0,0)$ on those rows. On the negative branch exchange the two path entries. Clear the denominator of $z$ before applying the construction. The [checked witnesses](joint.txt) allow arbitrarily large scale at fixed positive magnitude. An independent search agrees.

In particular $s=0$ and $k=2$ in the displayed direction. No actual coincident pair has this count. The direction belongs to the linear inequalities. Split pairs with radius tending to zero retain the charge of two all the way down. This is the distinction the [annulus experiment](orbits-next.md) was designed to expose.

## How much would one extra comparison buy?

We [chose this test after seeing the intervals](joint-before.md). **It is a loan.** Suppose that whenever $x\ne0$ there exists an independent pair of rational points with area at most $10^{270}|x|$. Then $w\le10^{270}m$ for the minimum. No such comparison has been established.

The old interval still allows a nonzero answer with the loan. The new interval excludes. To replay it by hand write $U=10^{280}$ and let $L$ be 3655355747 or 3655355748 according to the sign. Add 526 copies of the strip row, $L$ copies of the height minimum and $1000L$ copies of the loan.
$$
 526(Um-Lh)+L(526h-1000w)+1000L(w-10^{270}m)
 =(526U-1000L\,10^{270})m.
$$
The coefficient is positive on both signs. Allow ten times as much and a rival survives. Remove the minimum or pay from the sum of the path areas and scale is unbounded again. No borrowed row is included in the exported witnesses.

**A next move.** Can a construction on the equation send an actual split pair to two independent rational directions with a controlled area? It must account for a pair as close as desired to the center, and keep track of division by three if it uses the original four points. The experiment gives a price at which such a construction would already be useful. The price is a sensitivity test, with no conjectured universal constant.

## Who saw what

This was an open investigation with three fresh Sol agents at 95b4bec. They could read existing Dovetail material and had separate assignments. They received no other desk's answers before their first accounts. Here are the original [zero](first/orbits.md), [path](first/periods.md) and [lattice](first/lattice.md) proposals. Their reports are [separation](orbits.md), [off-center observation](orbits-next.md), [primitive](periods.md) and [area bound on the old generators](lattice.md). The host handled the full point search, closer area measurement, strip improvement, joint controls and Rocq proofs after the first proposals. No averaging law, rank-to-complex implication, BSD or GRH is used to justify the rows. The arithmetic and analysis supplying the rows are external to the integer checker.

## Replay

~~~sh
python3 -B experiments/scale_points.py --first
python3 -B experiments/scale_points.py
python3 -B experiments/scale_area.py
python3 -B experiments/scale_rings.py
python3 -B experiments/scale_joint.py
python3 -B -m unittest discover -s experiments -p test_scale.py
~~~

Export an individual table and its proof for the independent checker. Repeat with `sign=-1` for the other orientation. Omitting `--rocq` gives the integer replay in Python alone.

~~~sh
work=$(mktemp -d)
sign=1
python3 -B experiments/scale_joint.py --sign "$sign" --emit table > "$work/t.json"
python3 -B experiments/scale_joint.py --sign "$sign" --emit witness > "$work/w.json"
./scripts/certify check "$work/t.json" "$work/w.json" --scale --rocq
~~~

[Claim ledger](../../CLAIMS.md) · [The missing bit](../machine/universal.md) · [The two dates](../../notes/finality.md)
