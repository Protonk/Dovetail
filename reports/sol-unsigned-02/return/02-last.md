# What the cuts suggest

The certified Stein cuts give a strict change of sign in the base tail between k=24 and k=25 and in the units tail between k=25 and k=125. The latter already passes my necessary cut test, for example at k=2. All displayed control cuts are positive. At k=125 the units tail on Stein is even larger than the positive tail on the control. These finite observations leave open further changes between cuts or beyond them.

There is a useful exact simplification of the proposed area comparison. Put h=log 5 and U(v)=4T(v-h)+12T(v)+4T(v+h). Over the whole real line, the integral of vT(v-h) equals that of vT(v), since translating the variable introduces h times the integral of the odd function T, which vanishes. The same holds for the opposite translation. As both U and T are odd, halving the full-line integrals gives

$$
\int_0^\infty vU(v)\,dv=20\int_0^\infty vT(v)\,dv.
$$

This reduces the weighted area question to the base tail without a change of sign or normalization. The positive factor relating U to H also preserves the desired inequality. I would pursue a certified base-tail area comparison, specifically whether the negative part on Stein has v-weighted area at least that of the entire positive part. The finite cut data give a useful candidate split near v=log 24 but a proof of a unique split would still leave the two areas to compare.

For a simple control against a one-sign-change inference, consider odd rapidly decreasing model tails T(v)=v(v²-r²) exp(-a v²), a>0, r>0. Each has exactly one sign switch for v>0, is strictly positive at sufficiently large v and comes from the even continuous density -T' of total mass zero. Yet its weighted integral over the positive line has the sign of 3/(2a)-r², by the Gaussian moment recurrence. Holding the cut r fixed and changing a makes the weighted integral positive, zero or negative. Thus even an exact single sign switch in the base tail does not determine the first witness. This is an abstract moment control, without a claim that any such tail comes from either of the curves. The translated odd unit tail obeys the same weighted area identity on this control.

A sharper arithmetic question is whether the Fourier coefficients or another exact description of the base tail on Stein imply a pairing of positive and negative weighted areas with a certified ordering. A proof of sign or a certified enclosure on intervals between cuts would be useful for strict area inequalities. If the two areas are equal, arbitrarily refined quadrature can still leave the weak witness unresolved; a separate exact identity or bound would be needed. No such relation follows from the signs at the displayed cuts.

For the school I would put the transformed area identity immediately after the first cut exercise, then ask readers to construct two odd model tails with the same single switch and opposite weighted integrals before seeing the numerical curves. This would distinguish the real arithmetic hurdle from the easier work of locating a sign switch.
