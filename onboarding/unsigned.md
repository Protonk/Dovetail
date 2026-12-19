# An old entry and three later reports

## Slip

Add a new dated proof to Stein's file. Alice has a rank cap of four. Bob's enclosure still includes zero. What can the clerk now date?

On a separate sheet four integers obey $T_{i+2}=-4T_{i+1}-5T_i$ for $i=0,1$. Someone covered the oldest entry, the sign of the next and the whole last entry. You receive $|T_1|=10$ and $T_2=-40$.

Can you tell whether $T_0$ was zero? Can you tell how far it was from 8? Write down the possible rows. Keep the two sheets separate.

## Later

Give back even the sign of $T_2$. The three later magnitudes are $10,40,110$. Keep the question about $T_0$.

What does the new report settle? Try $210$ in place of $110$. Can three later magnitudes always tell you whether the first entry was zero? Give an argument that works with no table of possible rows. If you can, describe when the first two magnitudes already settle it.

## Paths

Here are real arithmetic inputs for the exercise. On either curve $z_m(a)$ is the normalized real modular symbol of the path at $a/m$. It is periodic in $a$ modulo $m$, with $z_m(-a)=z_m(a)$. At the denominators below the entries are certified integers. Use $a=9,11,12$ in that order.

Curve | $z_{25}$ | $z_{125}$
---|---|---
Stein | $-16,-14,8$ | $4,12,-8$
Conductor 53771 | $0,-2,-8$ | $-2,0,6$

Give the three paths weights $3,1,1$. Let $T_0$ be their weighted sum at 125. To get the next entry, replace every path by its five lifts, keeping the weight. For $5\mid m$ their symbols sum to

$$
\sum_{j=0}^{4} z_{5m}(a+jm)=-4z_m(a)-z_{m/5}(a).
$$

Compute both rows. Explain where the coefficient 5 first enters. The reader of the slip got no label or earlier table. What has this example proved about Bob's coefficient?

## Heights

Replace $z_m(a)$ by the entire function
$$
I_{m,a}(t)=\frac{4\pi}{\Omega^+}\int_0^\infty
\operatorname{Re} f(a/m+iy)(m\sqrt N y)^t\,dy .
$$
Here $N$ is the conductor, $\Omega^+$ the least positive real period and $f$ the normalized newform with real coefficients. At zero this gives $z_m(a)$. The second derivative inserts a squared logarithm. The lift equation at 5 still holds.

For $m=125\cdot5^n$ keep all descendants of the three paths. At an additional good prime $q$ coprime to $m$, take all lifts with $q\nmid a+jm$. You may use the following identity, with $\bar q$ the inverse modulo $m$.

$$
\sum_{\substack{0\le j<q\\q\nmid a+jm}} I_{qm,a+jm}(t)
= a_q I_{m,a}(t)-q^{-t}I_{m,qa}(t)-q^t I_{m,\bar q a}(t).
$$

Prime | $a_q$ on Stein | $a_q$ on 53771 | Copies
---|---:|---:|---:
251 | 6 | −6 | 111
499 | −7 | 17 | 56
751 | 32 | 26 | 2

For each prime start from the same paths. Add the lifted lists with these multiplicities. What can you compute exactly about their combined second derivative using only $T_n$? Is the magnitude enough for the old question? State where the congruences of these primes matter.

## Balance

Use the identical list of primes and copies on the single path $12/25$. Its second derivative after lifting and adding is $C=-2Kz_{25}(12)$ with $K=111\log^2 251+56\log^2 499+2\log^2 751$. Both curves give $|C|=16K$.

Now let $S_m$ be the sum of $I''_{m,a}(0)$ over **all** units modulo $m$. Put $x=L''(E,1)/4$. The sign and the lower zeros give $S_{25}=160x/\Omega^+$ and $S_{125}=-400x/\Omega^+$. On both files $|800x/\Omega^+|<16K$. On 53771 we know $x>0$.

Define two magnitudes

$$
A=|C+5S_{25}|,\qquad B=|C+2S_{125}|.
$$

The clerk sees only $A+B$, with neither individual value. What can the clerk certify? Suppose a witness proves $A\ge16K$ on Stein. Which signs of $x$, including zero, do these bounds alone leave open? A second witness later proves $B\ge16K$ on the same file. What can you now sign for Bob?

Name one yes/no question whose answer would settle the case on Stein. Separately, propose a way to obtain evidence for that answer. Say what it measures, when it could stop, and how you would test it on 53771. Flag any step that already requires knowing the answer.

Revisit your first dated account. Identify an inference you can now defend and one that remains open.
