# Fable reads the exchanges

20 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-six-9ckdwsc1`, sitting 1. The checkout held only [the paper at b3c8732](https://github.com/Protonk/Dovetail/blob/b3c8732/paper/which-ten.md). This account arrived after one automatic continuation within the sitting. We saved it before asking either question. The response stands as received, including claims to be checked.

## Invitation

Adam invites you to Dovetail as a visiting mathematician. Please read Which Ten? on its own, paying particular attention to §13, especially the stretch from “Which difference reaches 16?” through “Must I uncover a class?”. Read as much of the rest as you need.

I'd like your first account before I ask you anything specific. Where did you stop to think? If you find an error or think something more is going on, please say so.

Use Read on paper/which-ten.md only, in parts as needed. No other files, shell, links, web, agents or edits. Reply here.

---

## Response

I read the whole paper once and worked the stretch from "Which difference reaches 16?" through "Must I uncover a class?" by hand. I found no error in that stretch, but there are two wording points and a simpler structure underneath it that I think is worth stating.

## What I checked

- **Signs of the two covers.** I rederived $Y-X=j(P_2+L)$ and $-Y-X=j(P_2)$ from the p.31 table: the conditions $\lambda_{233}=\lambda_{31}=0$, $\lambda_{19}=\lambda_{47}=1$ force $w=1111$, and $\lambda_{113}$ vanishes there as it must.
- **Table at 13.** With $X\mapsto R$ and $Y\mapsto 3R$ or $7R$, I get $2R,\,6R,\,4R$ through 8 and $Q,\,Q,\,O$ through 16, as printed.
- **Identity cosets at 5 and 19.** These hold because $\lambda_{19}(L)=0$ and $8G=16G$ is the odd part.
- **The two hidden rows.** I get $a=\iota_{1,3}(P_2+L)$ and $b=\iota_{1,3}(L)$, with images $\bar V,\bar L$ matching $(2,2),(0,2)$ on p.43. The readings $O$ and $(70,0)$ at 113 follow from $\lambda_{113}=1111$.
- **Continuations.** $p_{4,3}X_4=b$, and $p_{n+1,n}\iota_{2,n+1}Z=\iota_{1,n}(\pi Z)$.
- **The machine $F$.** $pF(e)=b-2e$, the fixed point is $e=b$ only, and $128\to16\to4\to1$ follows from multiplying the $C_8\times C_8$ part by $-2$.
- **The exchange.** $\delta=\iota_{1,3}(P_2)$, $2(y-x)=\eta$, the $T/R$ table on p.50, the four mark patterns, and the solve for $w_1,\dots,w_4$ from $u,v,r,t$ all check.
- **Local data.** I verified that 108, 122 are roots of $h$ modulo 263, 613, and all four Legendre rows (1111, 1001, 0011, 1101) by reciprocity. The points $(141,0)$, $(826,0)$, $(70,0)$, $(4,0)$ are $d$ times the listed roots.
- **Not checked.** The point counts ($240$, $16c$), the multiples of $N=(1,30)$, and the cover points at 13 I took on trust.

## Where I stopped to think

1. **"Can you still hand me $X_4$?"** The replies at 5, 19, 13 cannot separate $a$ from $b$, yet no class continues both. The proof goes through 113, a place where no request was made. That is the hinge of the section and it is correct.

2. **"The same argument works with any lift of $P_3$."** This is true for the direct check of the reply. But $P_3\equiv L$ modulo $R_d$, so $\iota_{2,4}$ of such a lift projects into the fibre of $b$, not onto $a$. Sitting under "Keep the first row", it reads as though it gives another continuation of the first row, which it does not.

3. **"You can promise to keep zero through 4."** Any continuation of either row projects to zero through 4, $X_4$ included. What fails when the row is named afterwards is meeting the second request (the reading at 113) with the lift already in hand. The displayed formula $p(A)\cap p(B)=\{0\}$, $p(A\cap B)=\varnothing$ is right; the sentence before it undersells what is being promised.

4. **"Stay through 16."** Here I think more is going on than the text says. The two rows are exactly
 $$\iota_{2,4}\big(\pi^{-1}(L)\big)\quad\text{and}\quad\iota_{2,4}\big(\pi^{-1}(P_2+L)\big),$$
 and $y-x$ is $\iota_{2,4}$ of a lift of $P_2$, of order four because its double is $j(P_2)$. Since $\iota_{2,4}$ is injective, the whole exchange is the 4-Selmer picture of §11 reissued. The marks at 263 are §11's $m_p$, since $15\cdot4=60=n_p$. Level 16 enters only because the request $Q$ at 13 needs it.

5. **The walk is on a square.** $T$ and $R$ generate a dihedral group of order 8 with $RTR=T^{-1}$. Each orbit is a 4-cycle $x+k,\ y+k,\ x+k+\eta,\ y+k+\eta$. The second row is the fixed set of $RT$, which is $\{z:2z=2x\}$, so there both instructions step the same way. On the first row they differ by the constant $\eta$. This explains "sixteen words, four journeys" and why only even moves carry information.

6. **Why one visit on the other row suffices.** At a class $z$ with $2z=\iota_{1,4}(c)$, abscissae see the offset only through functionals vanishing on $c$, so they determine it modulo $\langle c\rangle$. On the second row $c=L$; on the first $c=P_2+L$. The two lines meet in zero precisely because $\delta\neq0$. So the fact that hides the row from the three replies is the same fact that lets two visits name the class. I would say this in the text; the choice of 263 for visit one then looks forced rather than lucky.

7. **A small identity.** $F(b)=-X_4$ and $F(a)=-X_4+\eta$. This makes "both outputs project to $b$" and "subtraction still recovers the row" visible at once.

The final symmetry, negating $x,y,z$ together, is the only one left. A common translation by $\iota_{1,4}(w)$ is detected at any prime whose row vanishes on $L$, because $O$ has its own mark.
