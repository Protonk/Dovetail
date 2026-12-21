# Where did we meet?

21 December 2026 · Before the companion's first replay · [Starting state](https://github.com/Protonk/Dovetail/tree/43a4f7d)

Use the [opening walk](which-ten.md) on $y^2+xy=x^3-x^2-79x+289$ with the printed $P_i$ in order. Begin at $-5P_1-10P_3$ and add $2(P_3-3P_2)$. Read the full points at 5, 11, 13 and 17, including infinity. Number visits from zero. Compare the second forward differences of the first twelve visit numbers with those of the numbers assigned by first appearance at 13. Keep both crossings of the cut.

Use a unit impulse at each named position, multiplied by its weight. Test $p=(1,-2,1)$ centred at zero with spacing one. Compare $12p$ and $p*p$, where convolution adds the positions and multiplies the weights. On pass one assign an atom at the meeting position to the left. Start each pass at zero at its own end, with the right integral oriented from right to left. Report left minus right. Test the centre, then $-1,0,1$ on page five. Test a displaced copy and a change of total mass before attributing a cancellation to reflection or to lower vanishing. These are rational calculations.

Use $y^2+y=x^3+x^2-2x$ (389a1) for the drawing. Both this equation and the Stein equation have sign $+1$. Use the full Euler product with $c=2\pi/\sqrt N$, $t=c e^u$, $H(u)=t\sum a_n e^{-nt}$ and $g(z)=c^{-z}\Gamma(1+z)L(1+z)$. Use the previous [389 release](../notes/389.md), [Stein fourth coefficient](../notes/four.md) and [Stein second coefficient](../notes/strip.md), including their stated tails. Double the archived half-coefficients. For the twist by 118081 take the [previous completed coefficient](../reports/one/bounds.md) as printed. These are known inputs, not blind predictions. No new table lookup.

For the picture alone, reflect the positive half of the 389 signal, use 128 terms and integrate the two sides separately on $[-6,6]$ by composite Simpson quadrature with step $1/400$ in binary64. Display $[-2,2]$. Compare with a finer mesh and longer sum. No rounding, quadrature or tail certificate attaches to this drawing. In particular leave the two independently computed answers alone where theory predicts equality.

## The fifth page

The same enrolled Sol reader [Hazel](../reports/sol-18/sitting.md) proposed testing first and second differences on a cycle. Asked to defeat one exact comparison on every pass, Hazel instead removed the earlier pages and chose the centre on pass four. We then allowed the publisher to remove pages three and four after two certified agreements. Here is the reader's first answer on the fifth pass, before the finite pulse construction.

> My first thought is that the fifth gap remembers the third failure through its curvature, but a single reading can conceal that curvature.
>
> Let $\phi$ be the standard Gaussian density. Consider two possible signals,
>
> $$H_3=\phi'',\qquad H_5=\tfrac12\phi''''.$$
>
> Both are even, and both have zero zeroth and first moments. Their first gaps occur at passes three and five respectively.
>
> After two certified agreements, let each observer report only their exact fifth-trace value at $x=0$. The two signals give the same reports:
>
> $$A_5(0)=\tfrac14,\qquad B_5(0)=-\tfrac14.$$
>
> Thus even retaining both individual readings cannot distinguish these histories.
>
> **The smallest repair**
>
> Writing $m_j=\int u^jH(u)\,du$, the fifth gap for an even signal is
>
> $$D_5(x)=\frac{m_2x^2}{4}+\frac{m_4}{24}.$$
>
> Give the reader two exact gap readings, at zero and one. Their difference determines $m_2/4$, distinguishing a first failure at three from one at five.
>
> Without symmetry, the additional term $-m_3x/6$ can conceal curvature between two readings. Three readings at $-1,0,1$ recover the quadratic coefficient and the linear coefficient, also allowing detection of a first failure at four.
>
> I would slow down precisely here in the companion paper. A certificate that two traces agree everywhere, a comparison at one place, and enough retained comparisons to reconstruct the gap polynomial are three different kinds of evidence.

Check by integrating by parts. The transforms are $z^2e^{z^2/2}$ and $z^4 e^{z^2/2}/2$. Both fourth Taylor coefficients are $1/2$. Reflection splits each equally at zero with opposite signs on the fifth pass. The finite version permits a check using just five positions.

Adam Hyland, *The Watched Pot*, BIDDER, five-page working draft, §1 equation (2) and §2 (printed pp.1–2, PDF 1–2, read 21 December 2026), uses a second difference to tell a quadratic from a line. This suggested asking for the difference of the two observers' **own** second differences. The proof needs no sibling checkout. The consulted PDF has SHA-256 `9e9b2fe4a0a53bdd7dbae92c3e25e17f4035910e5ab87d6cd1a4ba709feaa225`.

## After the first draft

Hazel read the first fourteen-page draft. The question was “I have rubbed out the zero on page four. We can still put our sheets on top of one another and mark the same two places on both. Can we still tell whether we agreed on page three?” The response began as follows.

> My answer to the last question is yes, provided we can compare changes exactly.
>
> Mark two distinct positions $a,b$. Each observer subtracts their own reading at $a$ from their reading at $b$. The difference between their results is
>
> $$D_4(b)-D_4(a)=(b-a)C_2.$$
>
> The changes agree precisely when page three's graphs agreed everywhere. Symmetry is unnecessary for this test.

Hazel asked us to separate the information present in an exact page from a certificate available to a numerical reader. The revised ending makes both requests. For an interval control keep $K=9$ and set $C_2=0$ or $10^{-270}$ using linear combinations of the two finite signals. These are controls on the inference, with no claim about realizability by curves.

**A further question before testing.** Count common sites inspected, allowing the reader *both* totals there. Drop symmetry. For $j=3,d=2$ ask at $-1,1$ and use only impulses at $2,3,4,5,6$. Predict that weights $(6,-24,36,-24,6)$ and $(119,-416,546,-320,71)$ give fifth gaps $6$ and $6x^2$. Thus both pairs at the chosen sites should be $(0,-6)$ while the missing third reports differ. Then try arbitrary sites, including repetitions. Keep this trial separate from the original finite replay.

## Records

[First replay](other-end-first.txt) · [Plot samples](other-end-389.txt) · [Two positions](other-end-rivals.txt) · [Checks](../experiments/test_other_end.py) · [Commands](README.md#start-at-the-other-end).

The two pairs at the two sites are as predicted. The second gap on the fifth page vanishes at the unused position 0. The two probes also fail if we try to distinguish these inputs with either observer's individual readings instead of the gaps. For a fixed first input and a **new** choice of sites the conclusion can change. The construction in §12 supplies two inputs after the questions have been specified. Each alone would have elicited the questions in that order from a deterministic reader given only those replies.

The drawing check compares both integrals on passes one through four at $-2,-1,0,1,2$ with a second run on $[-7,7]$ at step $1/800$ with 160 terms. It also compares the third gap with the separate rigorous enclosure. The successful comparisons supply no certificate of equality. The final control in the draft slides one of the two sheets for $p*p$ by two units. See `test_misregistration` for the four changes.
