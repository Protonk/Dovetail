# Can we use the answer at 128?

20 December 2026. Inputs for the replay. The two examples and the scalar probes were tried in conversation before this record. Keep the original [height run](first.txt), [rounding run](labels.txt) and [follow-up](joint-first.txt) unchanged.

Use $y^2+xy=x^3-x^2-79x+289$, $u=P_1$, $v=P_2$, $w=P_4$, $Q_1=u+v+2w$. Use the positive distance $s$ of $w$ from the plane of $u,v$ in the [height normalization and tail estimate](calculation.md). At stage six use the printed enclosure of $s^2$ in millionths. Check the last coordinate $R/(2s)$ at $R=32,64,128$. Keep a tie distinct from an enclosure that permits more than one answer.

Try $x=32/s$ at the exact hundredths 3149, 3150, 3151 and 3163 divided by 100. Test membership by substituting $(32/x)^2$ into the scalar interval. Compare nearest integer, nearest half, nearest quarter and rounding to odd quarters. For the last rule keep an exact quarter and otherwise choose the adjacent quarter with odd numerator. Reuse the six heights behind the archived Gram line and the point $-7u-4v+16Q_1$ to bound the minimum from above. Retest the probes. No new height doublings.

For the separate walk use $D_b(x)=b^2+9+2bx$, $b=2^{55}$, $-3\le x\le3$. Take $x=2-2^{-52},2$ and test the exact midpoint separately. Use nearest with ties to even at 53 significant binary digits, directly and after nearest at 54 through 107 digits. Compare odd rounding at 54 and 55 digits as the first operation. Test both sides of the other rounding boundary near $-1$ and the endpoints. Change the baseline to one for $x=1,3/2$. Use rationals throughout. Only the indicated roundings discard information.
