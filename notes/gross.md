# How three points prove a derivative vanishes

18 December 2026 · [What kind of problem?](zero.md) · [Calculation](../experiments/zero.py) · [Ledger](../CLAIMS.md)

Take $E:y^2=x^3+10x^2-20x+8$ of conductor 37 and its twist $E^d:dy^2=x^3+10x^2-20x+8$ for $d=-139$. The target is $L'(E^d,1)=0$. The sign of the twist is $-1$. Proving that the derivative vanishes raises the lower bound on the order from one to three.

## What the arithmetic gives

[Zagier, p.741, (10)](https://people.mpim-bonn.mpg.de/zagier/files/scanned/LseriesBSDandClassNumberGauss/fulltext.pdf#page=3) [ZAGIER@3] specializes the Gross–Zagier formula. Here the base has sign $+1$ and $L(E,1)\ne0$. For the indicated Heegner sum $P_d$,

$$
L(E,1)L'(E^d,1)=c\,\Omega_{E^d}\Omega_E\,\widehat h_{E^d}(2P_d)
$$

with nonzero factors outside the height. If the sum is zero the derivative is zero. **The nonvanishing of the other factor on the left matters.** A vanishing product with a vanishing companion would leave the derivative undecided.

Here is how Gross proves $P_d=0$. Let $\phi:X_0(37)\to E$ be the modular map taking the cusp $\infty$ to the identity. The sum is $\sum_j\phi(z_j)$ for the three points below. Put $v=\sqrt{-139}$ with positive imaginary part and $\lambda=(3+v)/2$. The meromorphic function

$$
g(z)=\frac{\eta(z)^2}{\eta(37z)^2}-\lambda
$$

has those three distinct zeros and only one pole, at infinity, of order three. Its divisor is therefore exactly $\sum_j(z_j)-3(\infty)$. A divisor of a function represents zero in the Jacobian. Mapping to $E$ gives the required sum. See [Zagier p.743](https://people.mpim-bonn.mpg.de/zagier/files/scanned/LseriesBSDandClassNumberGauss/fulltext.pdf#page=5) [ZAGIER@5] and [Bruinier–Ono p.2176](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n3-p15-p.pdf#page=43) [BRUON@43].

This proves **at least** three given the arithmetic inputs. Exact order three also requires a nonzero cubic term. [Gross–Zagier, Proposition 7.4, p.231](https://math.bu.edu/people/svh/GZ1.pdf#page=7) [GZ@7] states the exact order and rational rank three. We use that result externally. We have not recomputed the cubic term, the base central value or the rank.

## Replay the three zeros

For each form $(A,B,C)$ put $z=(-B+v)/(2A)$. The forms have discriminant $-139$, $37\mid A$ and $B\equiv3\bmod74$. Their identification as the three distinct Heegner classes is external [BRUON@43]. Use the point order on p.743.

Form | Matrix $\gamma$ by rows | Position in the printed matrix list
---|---|---
$(37,3,1)$ | $(-3,-1), (1,0)$ | 1
$(185,-71,7)$ | $(34,-7), (5,-1)$ | 3
$(185,151,31)$ | $(-77,-31), (5,2)$ | 2

Two details of the 1984 scan matter in a literal replay. For $\gamma$ with rows $(a,b),(c,d)$, the equation $37z=\gamma z$ gives the form $(37c,37d-a,-b)$. The last two matrices match in the opposite order to the printed pairing. Also $cz+d=(-3+v)/74$, so its inverse is **$-\lambda$** for these representatives. The twelfth power in the transformation law for $\Delta$ loses the sign.

To fix the root, use $H=\eta^2=e^{\pi iz/6}\prod_{n\ge1}(1-e^{2\pi inz})^2$. Put $\zeta=e^{\pi i/6}$. Then
$$
H(\gamma z)=\zeta^{e(\gamma)}(cz+d)H(z).
$$
The product gives $e(T)=1$ for $Tz=z+1$. Since $H^{12}=\Delta$, the ratio $H(-1/z)/(zH(z))$ is a constant twelfth root of unity on the upper half-plane. Evaluating at $i$ gives $-i$, so $e(S)=-3$ for $Sz=-1/z$. Exponents add modulo 12 under composition. For instance the first matrix is $T^{-3}S$. **All three exponents are 6**. Thus $H(z)/H(37z)=-1/(cz+d)=\lambda$ at every point. Negating a matrix changes both signs and gives the same value.

## Check the pole count

Write $R=H(z)/H(37z)$. For $\gamma\in\Gamma_0(37)$ compare its multiplier to that for the matrix with rows $(a,37b),(c/37,d)$. The weight factors cancel. The [replay](../experiments/zero.py) verifies equality of multipliers on 76 coset transitions. Representatives $I,ST^j$ for $0\le j<37$ cover the right cosets by the projective bottom row modulo 37. For each representative $r$ and $s=S,T$, test $rs(r')^{-1}$ where $r'$ represents the resulting coset. Reverse steps give inverses. Multiplying along a word returning to the identity coset gives every element of the subgroup.

There are two cusps. The representative $I$ takes infinity to infinity and every $ST^j$ takes it to zero. They are inequivalent by the lower left entry condition. The product for $R$ starts with $q^{-3}$ at infinity, $q=e^{2\pi iz}$. At the other cusp $R(-1/(37z))=37/R(z)$ tends to zero. The eta product has no zeros in the upper half-plane. Subtracting the constant leaves just the triple pole. No numerical truncation or omitted series tail enters these identities.

Run `python3 -B experiments/zero.py`. The [controls](../experiments/test_zero.py) include the printed order, changes of matrix sign and a failed multiplier comparison with 2 in place of 37.
