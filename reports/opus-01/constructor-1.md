I have read the paper in full (markdown, 1,816 lines; PDF pages 1–3, 44–46, 53–54 confirm the PDF is the same document; `chords.svg` matches its caption: residual abscissas 4, 38 and −7, 27, both separations 34). Here is my assessment.

---

# Signed-off assessment of *Which Ten?*

## 0. What I could not read

Per instruction I followed **no links**. That leaves genuinely unaudited: all ~45 external citations (Wiles/Clay, Stein ×2, Cremona ×2, Mazur–Rubin, Lemmermeyer, Shastri, Fisher, Bruin–Stoll ×2, Morgan–Smith, Tunnell, Castella–Hsieh, Radziwiłł, Kato/Iwasawa, Vogt, LMFDB, OEIS, the two `open-math-agents` submissions, the `rstation.ai` manuscript), and the entire **Dovetail repository** — every Lean file, report, note and `experiments/*.py`. I ran none of §"Verification and provenance".

Python was unavailable in this sandbox; I verified arithmetic by hand and with 64-bit shell integer expansion. Three further things I could **not** check even in principle here:

- **The analytic inputs.** $b_2(d)$ intervals for the six twists and for 23689; $g^{(4)}(0)/4!>8$; $|L''(E,1)/2!|<3.02\cdot10^{-268}$; "four zeros with multiplicity within $10^{-134}$." These carry $\rho\le4$ and all six "complex order two" claims. They are the paper's largest unaudited load.
- **$\mathrm{Cl}(K)\simeq C_4\times C_2$** as an independent fact. I verified the logic and sampled witness norms; I have no class-group software.
- **Irreducibility of $h$ modulo 118081** (and the other twisting primes) — §10's admissibility hypothesis. Taken from the paper.

## 1. Verdict on correctness

**I found no error.** I checked roughly sixty independent numerical and logical claims; every one is right. A representative sample, all confirmed:

| Claim | Status |
|---|---|
| $Z=4x-1$, $Y=8y+4x$ gives exactly $h(X)=X^3-3X^2-1264X+18496$ after $Z=X-1$ | ✓ |
| $\operatorname{disc}h=2^{10}\!\cdot\!117223$, $\operatorname{disc}f=4\!\cdot\!117223$, index 16 | ✓ |
| $\mathrm N(2t{+}15)=-5^3\!\cdot\!11$, $\mathrm N(2t{+}17)=-13\!\cdot\!17$ (via $-8f(-15/2)$, $-8f(-17/2)$) | ✓ |
| $f(27/4)=-1/64$, $f(35/12)=-625/1728$, so $\mathrm N\delta=5^4$ | ✓ |
| All four sign rows $s_5=+{-}{-}+$, $s_{11}=++{-}{-}$, $s_{13}=++{-}+$, $s_{17}=+{-}{-}{-}$, and $a=1001$, $a{+}b=1110$ at roots 0, 8 | ✓ (recomputed from $\chi_p(4x-\theta_p)$) |
| $\#E(\mathbb F_{11})=18$, $\#E(\mathbb F_{13})=20$, 2-torsion at $4x\equiv10,2$ | ✓ (full enumeration) |
| $m=8\cdot3\cdot5\cdot11\cdot117223=154734360$; $h(873)\equiv169 \bmod 13^3$; $h(1211)/169\equiv8$ (nonsquare) | ✓ |
| $h(63)\equiv0$, $f(32)=f(43)=f(63)\equiv0 \bmod 137$; $\beta\equiv40$ (nonsquare), $\beta\equiv9$ (square) | ✓ |
| Witness norms: $(-6,-5)\!\to\!-110$; $(-6,10)\!\to\!2080$; $(4,6)\!\to\!95000$; $(-6,26)\!\to\!80800$; $(-1,30)\!\to\!278000$; $(-5,10),(-6,-10)\!\to\!10960$ at roots 43, 32; $(3,-48)\!\to\!-548$ at root 63 | ✓ |
| $\delta(42)\equiv164 \bmod 167$, $\delta(455)\equiv349\bmod 467$, $\delta(30)\equiv31\bmod487$; $\mathrm N(t^2{+}9t{-}36)=8\!\cdot\!467$, $\mathrm N(t^2{+}3t{-}16)=4\!\cdot\!487$ | ✓ |
| $F(6)=34^2$; $F(24925)\equiv0$, $10995^2\equiv6-24925 \bmod 118081$; $F(49637)\equiv0$, $19871^2\equiv6-49637\bmod132697$; $F(41)\equiv0 \bmod 67$ | ✓ |
| The abscissas $3073803620/247^2$, $726084106992/481^2$ reduce to $(16,\cdot),(35,\cdot)$ at 47 and $(93,\cdot),(83,\cdot)$ at 113 | ✓ |
| $118081$ prime (trial division to 343; $343^2<118081<344^2$) | ✓ |
| $e=\mathrm{lcm}(10,30,154,492)=189420$; $46200\cdot492=22{,}730{,}400$; $24\cdot10\cdot180=43200$; Sturm $2\cdot3\cdot117224/48=14653$ | ✓ |
| $118081/1281\equiv4\bmod13$ and $(4\cdot9,8\cdot11)\equiv(10,10)$ | ✓ |

The structural arguments I stress-tested also hold: the Cremona-style proposition (Burnside count in the transitive case, the two index-2 kernels in the $2{+}2$ case), the §7 chain forcing $D\equiv1\bmod 8$ and $\chi_d(-N)=+1$, the §10 radical/alternating-rank argument, and §"Must a multiplier exist?" (including the $e$ from $\mathrm N(\mathfrak n)\bmod 4$). The paper is unusually self-aware about its own limits: it flags the root-at-17 dependence twice, the twist-by-409 counterexample to §10's hypothesis, and the fact that $\rho\in\{2,4\}$ is unresolved.

One pleasant identity worth stating explicitly, which the paper leaves implicit: **Theorem 1 is the single linear relation**
$$\lambda_5+\lambda_{11}+\lambda_{13}+b \;=\; 0110\oplus0011\oplus0010\oplus0111 \;=\; 0000 \quad\text{on }W.$$
So a *permitted* record determines a **unique** class $w\in W$ (five bits, one relation, four unknowns). That observation is the hinge of what follows.

---

# 2. The adversarial construction

**What I can make the paper believe about a rational point that is false: that it exists.**

I keep everything except one hypothesis, and I use only curves the paper has itself certified.

### 2.1 The transport lemma (I verified this; the paper asserts the first half)

Let $d>0$ be squarefree, $d\equiv1\bmod 8$, prime to $234446$, with $h$ irreducible mod every $p\mid d$ (§10's hypotheses). Then for **every rational point** of $E^d\colon Y'^2=h_d(X'):=d^3h(X'/d)$,
$$\prod_{p\in I}s_p^{(d)}(Q_p)=+1,\qquad s_p^{(d)}=\chi_p\big(X'-d\theta_p\big)\ \text{(derivative rule at the root)}.$$

*Proof sketch I checked.* The Kummer representative is $\alpha'=X'-db$, with $\mathrm N(\alpha')=h_d(X')=Y'^2$, a square. Even finite valuations: for $p\nmid 2d$, $\operatorname{index}(\mathbb Z[db])=16d^3$ so $\mathbb Z_p[db]=\mathcal O_{K,p}$ and §2 runs verbatim; at 2, $db\equiv b$; at $p\mid d$ (inert, $f=3$), $3v_{\mathfrak P}(\alpha')=2v_p(Y')$ forces $3\mid v_p(Y')$ and $v_{\mathfrak P}(\alpha')$ even automatically. So $[\alpha']\in W$, and §3's product formula with the **same** $\beta$ applies — $\beta$ is a unit at every $\mathfrak P\mid d$ (since $d$ is prime to $5\cdot11\cdot13\cdot17$: those primes have roots of $h$). ∎

So **the exclusion half of Theorem 1 transports verbatim.** The paper says as much ("Reciprocity … will follow the sign to a twist"). The attainment half does not, and nothing in the paper flags the asymmetry.

### 2.2 The curve: $A=E^{118081}$

The paper's own twist. $d=118081$ is prime (verified), $\equiv1\bmod8$, $\mathrm{Sel}_2(A)=W$ (the same sixteen classes), and §11 proves
$$W_3=\operatorname{rad}B_2=R_d=\langle K,T\rangle=\langle P_1,P_4\rangle,\qquad \operatorname{rank}A=2,\qquad \mathcal X[2^\infty]\simeq(\mathbb Z/4)^2 .$$

Local data at $I$, all recomputed by me from $h_d(X')=X'^3-3dX'^2-1264d^2X'+18496d^3$:

| $p$ | $d\bmod p$ | reduced cubic | root $d\theta_p$ | $\#A(\mathbb F_p)$ | $\ker s_p$ |
|---:|---:|---|---:|---:|---:|
| 5 | 1 | $X^3+2X^2+X+1$ | 1 | 10 | 5 |
| 11 | 7 | $X^3+X^2+5X+10$ | 4 | 6 | 3 |
| 13 | 2 | $X^3+7X^2+X+2$ | 4 | 8 | 4 |
| 17 | 16 | $X^3+3X^2+11X$ | 5 (also 0, 9) | 24 | 12 |

$A(\mathbb F_{13})=\{O,(2,\pm1),(3,\pm2),(4,0),(10,\pm3)\}\simeq C_8$, generated by $(10,3)$; $\ker s_{13}=\{O,(3,\pm2),(4,0)\}$.

**Key fact (the paper's, re-derived):** $K$ and $T$ have abscissas $3073803620/247^2$ and $726084106992/481^2$ with $247=13\cdot19$, $481=13\cdot37$, and numerators $\equiv4,10\bmod13$. So both reduce to $O$ at 13. Since $A(\mathbb Q)/2A(\mathbb Q)=\langle K,T\rangle$, any $P=iK+jT+2N$ gives $\bar P=2\bar N$ at 13; iterating three times puts $\bar P\in 8\,A(\mathbb F_{13})=\{O\}$. **Every rational point of $A$ reduces to the point at infinity modulo 13.**

### 2.3 Record **R2** — the one that defeats the entire sign calculus

$$\boxed{\;\big(\,O \text{ at }5,\quad O\text{ at }11,\quad (3,2)\text{ at }13,\quad O\text{ at }17\,\big)\;}$$

Arithmetic to check:
- $(3,2)$ is on $A/\mathbb F_{13}$: $27+7\cdot9+3+2=95\equiv4=2^2$. ✓
- $s_5=s_{11}=s_{17}=+1$ ($O$); $s_{13}=\chi_{13}(3-4)=\chi_{13}(12)=12^6\equiv1=+1$. ✓
- **Product $=+1$: permitted.**
- Bits $(\lambda_5,\lambda_{11},\lambda_{13},a,b)=(0,0,0,0,0)$, so the class is $w=0$ — **a rational class**, the class of $O$ itself. It lies in $R_d$.
- $(3,2)$ is a *double* in $A(\mathbb F_{13})$ ($=6R$ where $R=(10,3)$), so it survives every double/non-double test anywhere.
- **No rational point attains it**, because every rational point of $A$ gives $O\neq(3,2)$ at 13.

This is the sharp one. The obstruction is **not a class at all.** Theorem 1's sign product passes; §10's four-row test passes; §12's twelve-functional calculus passes (the class is in $R_d$, so *no* functional detects it); and the record is still impossible. Only a point-level descent — the paper's own $H_n$ machinery of §13 — ever rejects it. Reciprocity never can.

### 2.4 Record **R1** — the one that survives descent through 4

$$\big(\,(3,2)_5,\quad (5,3)_{11},\quad (3,2)_{13},\quad (2,5)_{17}\,\big)$$

On the curve (verified): RHS values $4=2^2$, $9=3^2$, $4=2^2$, $8=5^2$ at $p=5,11,13,17$.

Signs: $s_5=\chi_5(3-1)=\chi_5(2)=-1$; $s_{11}=\chi_{11}(5-4)=+1$; $s_{13}=\chi_{13}(3-4)=+1$; $s_{17}=\chi_{17}(2-5)=\chi_{17}(14)$, and $14^8\equiv16\equiv-1$, so $-1$. **Product $=+1$: permitted.** Also $a=\chi_{17}(2)=+1\Rightarrow a=0$.

Solving $w_2+w_3=1,\ w_3+w_4=0,\ w_3=0,\ w_1+w_4=0$ gives $w=P_2$. So R1 is realized by a genuine **2-Selmer class**, and since $W_2=W$ on this twist (the slope-six product is $+$, which I verified: $10995^2\equiv6-24925$), also by a **4-Selmer class**. It is killed exactly at $W_3=R_d$: no 8-Selmer lift. R1 therefore **survives the 2-descent and the 4-descent and dies at the 8-descent** — one level past where reciprocity stops.

### 2.5 The headline, re-run

| | $E$ (the paper) | $A=E^{118081}$ |
|---|---:|---:|
| records at $I$ | $10\cdot18\cdot20\cdot24=86{,}400$ | $10\cdot6\cdot8\cdot24=11{,}520$ |
| permitted by the four signs | $43{,}200$ | $5{,}760$ |
| attained by rational points | $43{,}200$ **(all)** | $\le 360$ |
| gap | $0$ | $\ge 5{,}400$ (**15/16**) |

The bound: an attained record needs class in $R_d$ ($4$ of $16$ classes, $360$ records each $=1440$) **and** $O$ at 13 (cutting the four kernel-points at 13 to one): $1440/4=360$.

And the title question itself. *At 5 and 11 I want the point at infinity. Which points modulo 13 can occur?*

> On $E$: **ten**, and the sign at 17 says which ten.
> On $A$: the four signs still say **four** (half of eight, selected by the sign at 17).
> The truth is **one**: $O$.

---

# 3. Exactly what I kept and what I surrendered

**Kept, unchanged:** the curve $E$ and its equation; $h$, $f$, $b$, $K$, $\mathcal O_K=\mathbb Z[t]$; the multiplier $\beta$ and the whole of §§2–3; the four primes $I=\{5,11,13,17\}$; the four roots $\theta_p$, including the delicate choice $\theta_{17}=12$ (scaled by $d$ exactly as §10 prescribes); **Theorem 1's exclusion half in full force**; $\mathrm{Sel}_2=W$ with all sixteen classes; the entire bit calculus of §§10 and 12; and §11's conclusion. I did not weaken a single hypothesis of §10, and the twist is the paper's own.

**Surrendered: exactly one thing — $r=4$**, equivalently $R_d=W$, equivalently $\mathcal X[2]=0$. Nothing else. This is precisely the hypothesis the abstract advertises as dispensable.

**Does the paper fail, or an inference?** *An inference.* Theorem 1 as stated is true, and I could not dent it. What fails is the reading the paper's framing invites — "A product of four local signs tells us which ten", "we … construct a rational point for every permitted record **without first determining the rank**". The sign product is the obstruction on $E$ only because the rank *was* determined, in §§5–7 of the descent. Stated sharply:

> On the family of §10, the "if" half of Theorem 1 requires $R_d=W$, i.e. $\mathcal X(E^d)[2]=0$. The "which ten" phenomenon is a $\mathcal X[2]$-statement wearing a reciprocity costume. The costume travels to every admissible twist; the statement does not.

R2 shows the damage is worse than $\mathcal X[2]$: even on classes that *are* rational, the record can fail, because the paper's entire apparatus — §1's signs, §10's four rows, §12's twelve primes — reads only classes modulo doubles, while "which ten?" is a question about points.

**What I would ask the author to add:** one paragraph after Theorem 1 saying that its two halves have different transport properties, with 118081 as the witness. Every ingredient is already in §§10–13; the paper never assembles them into that sentence.

---

# 4. Closest attempts that failed, and why

1. **Wrong root at 17.** Using $\theta_{17}=0$ or $8$ makes the four-sign product $-1$ on $P_1$ ($a=1001$, $a{+}b=1110$). The paper is immune: it flags this in §3, again in §"Must a multiplier exist?", and names Submission 140030 as having done it.
2. **The exceptional-abscissa convention.** Attacking $\chi_p(h'(\theta_p))$, or lifting only to $p^2$. The paper proves the $p^3$ lift is necessary and exhibits the failure; I confirmed $h(1211)/169\equiv8$, a nonsquare mod 13, and $h(873)\equiv169\bmod2197$.
3. **Breaking attainment on $E$ itself.** Impossible: $12\cdot2\cdot10\cdot180=43{,}200$ exactly equals the permitted count, and the recipe's triangularity is forced by $V\mapsto O$ at 5 and 17, $U\mapsto O$ at 17, and the orders $12,10,18,20$ — all of which I verified.
4. **Making the §5/§7 twists carry the sign law.** Those $d$ have prime factors at which $h$ *has* a root (§7 constructs them that way), so §10's hypotheses fail and §6's transfer formula explicitly changes the law. The paper keeps the two twist families disjoint on purpose; this is deliberate, not luck.
5. **Finding an arithmetic error.** Sixty checks, none failed.

**The construction I could not complete.** I wanted a twist $d$ that is a square modulo all four of 5, 11, 13, 17 — then the *literal* opening record "$O$ at 5 and 11, $(5,10)$ at 13, $(8,2)$ at 17" would transport verbatim and the failure would land on the paper's own first sentence. For 118081, $d\equiv1,7,2,16$: a square at 5 and 17 only, so the reductions at 11 and 13 are genuine quadratic twists (orders 6 and 8 instead of 18 and 20) and only the *signs*, not the coordinates, transport. Constructing such a $d$ is easy; certifying that its rank drops is a descent I cannot run here. So I state R1/R2 in the canonical bit language plus explicit points in $A$'s own primed coordinates, which is honest and loses nothing mathematically.

**The residual soft spot I could not probe.** If the analytic work is wrong and $\rho=2$ while $r=4$, BSD fails for this curve and §9's whole comparison inverts. The paper says $\rho\in\{2,4\}$ and does not oversell it — but that interval, and the six $b_2(d)$ intervals, are the only places where I had to take the author's word on a number rather than check it.
