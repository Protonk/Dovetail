# Sol — measuring the separation of distinct zeros

22 December 2026 · [First guess](first/orbits.md)

## What the zero desk can buy

Input is Stein's curve $y^2+xy=x^3-x^2-79x+289$, $N=234446$. Use $g(z)=c^{-z}\Gamma(1+z)L(E,1+z)$, $c=2\pi/\sqrt N$. Its sign is positive and $g(0)=0$. Thus $x=g''(0)/4=L''(1)/4$, and $g(z)=2xz^2+Bz^4+T(z)$.

The [saved disc proof](../../notes/disc.md) gives $8.153676\le B\le9.776442$ (twice the fourth Taylor interval in the [first run](../../notes/four-run.txt)), with $|T(z)|\le25920|z|^6$ for $|z|\le1$. The [strip proof](../../notes/strip.md) puts exactly four zeros, counted with multiplicity, in $|z|<10^{-134}$. It uses positive sign, 960 nodes of spacing 1/80, fixed point units $2^{-1024}$, the Fourier and mesh tail bounds recorded there, and yields $|x|<1.51\cdot10^{-268}$.

If $x\ne0$, delete the two central zeros. The other pair is $\pm\zeta$ for $\zeta\ne0$, and conjugation forces $\zeta^2$ real. Substituting at a residual zero gives
$$
 2x=-B\zeta^2-T(\zeta)/\zeta^2.
$$
Dividing the absolute bounds by $|\zeta|^2$ gives
$$
 4|\zeta|^2<|x|<5|\zeta|^2.
$$
Both constants follow even with the older radius $1/30000$, since $25920/30000^2=0.0000288$.

Moreover $x>0$ places the pair on the imaginary axis and $x<0$ on the real axis, by the positive coefficient dominating the remainder after division by $\zeta^4$. This test treats both branches equally.

**Conditional measurement.** Certify that the distance from the known central zero to every distinct zero in the small disc is at least $\delta$ for some specified positive rational $\delta$. On the nonzero branch $m/h=|x|$, so $4\delta^2 h\le m$. Unlike an upper bound on the radius, this forbids the scale direction. A gap for distinct zeros is meaningful if all four coincide too.

For example a certificate at $\delta=10^{-134}$ would suffice. With $d=10^{268}$ the existing interval implies $3d m\le5h$. The conditional measurement gives $4h\le d m$. Multiply these by four and five respectively and add to obtain $7d m\le0$. The measurement is missing. Smaller positive gaps could also be used if a sufficiently strong subsequent interval were available.

## What a separated pair actually looks like

For 53771 the saved [disc calculation](../../notes/disc.md) has the same normalization but radius 7/5, four zeros, and an imaginary pair with $1.23<t<1.24$. Thus a distance-from-center lower bound of 1 is genuinely available in that disc, using the sign changes of the real polynomial enclosure and the count. It buys a positive lower bound on the quadratic coefficient only with the corresponding zero-to-coefficient factor for that curve. Stein's constants are local to Stein. The independent [strip enclosure](../../notes/strip.md) gives $2.9996<x<2.9997$ for 53771 and rules out tightening to $|x|\le1$. On this control the separated pair and the nonzero coefficient coexist.

## Exact negative controls

Given any rational $r$ with $0<r<10^{-134}$, the entire even real polynomials
$$
 g_+(z)=9z^2(z^2+r^2),\qquad
 g_-(z)=9z^2(z^2-r^2)
$$
have the central zero, quartic coefficient 9, zero remainder and four zeros in the saved disc. The quadratic readings are $x=\pm9r^2/2$. For example $r=10^{-140}$ fits the entire saved coefficient interval. Every prescribed smaller positive interval about zero can be met by decreasing $r$. The pair is distinct and the new measurement ultimately fails for every positive fixed gap. At $r=0$ all four coincide. The positive branch also obeys critical-line confinement of all its zeros. Therefore that confinement alone cannot pay for the gap. These are models of the supplied local analytic data.

A contour count on any *fixed* circle centered at zero retains all four zeros when $r$ is sufficiently small. A finite collection of such counts cannot separate these models. Even observing the sum of squares of the residual zeros as an interval containing zero in its interior cannot help, since that sum is $\mp2r^2$. An upper bound on the inverse squared distance of **distinct** zeros from the center would suffice, with the empty sum interpreted as zero in case of coincidence, but it is an extra observation, not a consequence of the ordinary count. The local data cannot certify it by continuity at the collision.

## Replay

The integer certificate for the hypothetical radius measurement can be run from the repository root as follows.

~~~sh
tmp=$(mktemp -d)
python3 - "$tmp/table.json" <<'PY'
import json,sys
d=10**268
with open(sys.argv[1],"w") as f:
    json.dump({"columns":["magnitude","scale"],
               "rows":[[3*d,-5],[-d,4]]}, f)
PY
printf '%s\n' '{"weights":[4,5]}' | ./scripts/certify check "$tmp/table.json" -
~~~

This is an elementary real/complex argument using the external arithmetic and analytic estimates in the cited saved runs. The polynomial controls have no omitted tail. The conclusion about the actual separation on Stein is unresolved. Neither a rank assumption nor an averaging formula has been imported.
