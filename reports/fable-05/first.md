# Two readings

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-five-rpabvlcv-visit`, sitting 1. The checkout held just [the paper at beee1e8](https://github.com/Protonk/Dovetail/blob/beee1e8/paper/which-ten.md). This first account was saved before we supplied the other readings. The answers in this record stand as received.

## Invitation

Adam invites you to Dovetail as a visiting mathematician. Please read Which Ten? in paper/which-ten.md, especially the opening, the role of 19 and §10. We have an argument to bring into the paper. I will make all edits. Your role is to diagnose the reader's difficulty and offer tactical advice, without writing any paper prose.

First a small experiment. On the twist by 118081 consider two possible translations of a 4-Selmer lift above U+V. For now the reader sees just the following two readings on a local Kummer representative. At 47 multiply its reduction by 14. At 113 multiply by 30. The answers are (42, ±15) and (44, ±15), respectively. Both proposed translations keep the first answer and reverse the second. One is supplied by a known rational point. The other is specified by the two covers we wish to compare.

What is the reader entitled to say has been kept fixed? Where would the present paper first invite an unwarranted inference if I brought this comparison in? Give a short first account including any tactical advice. I'll supply the rest after that.

Use Read on paper/which-ten.md only, in parts as needed. No other files, shell, links, web, agents or edits. Reply here.

---

## Response

**Assumption.** I read "translation" as adding to the lift the image of a class of $W$ under $S_1\to S_2$. Everything below is derived from the paper's tables, not computed afresh.

## What has been kept fixed

- **The class underneath.** Any such translation leaves the lift above $U+V$. Its mod-2 bits at 47 and 113 are both 1 before and after, which is why both answers have order four.
- **Two bits of the translating class.** Adding a class shifts the order-four reading by the 2-torsion point exactly when that class is a non-double there. So "keep at 47, reverse at 113" says the translating class reads 0 in the row $c+a+b$ and 1 in the row $c+a$. That is $b=1$ and $a+c=1$, and nothing more.
- **Not the translation itself.** Four classes fit: $P_4$, $P_4+V$, $P_2$ and $P_2+V$. I take $P_4$ to be your rational one, since it is the only listed rational class on 118081 with these bits.
- **Not its rationality.** Modulo the known rational classes $\langle P_1,P_4\rangle$, those four are $0$, $V$, $U$ and $U+V$. The agreement therefore leaves open exactly the question §10 leaves open on 118081.

The reader may not say the lift, the cover, or the readings at 17, 5, 227 or 11 were kept.

## Where the paper invites the inference

1. **Page two is the first place.** "We chose these sums so that 'fixed' holds even for the points themselves" gives "fixed" two meanings, the class and the point. Your reading modulo 4 is a third, and the reader will pick one of the old two.
2. **The page on 19 is where it becomes a habit.** There, agreement on four points settles a sign for every point, because the four points fill $W$. Two readings on 118081 do not fill anything, but the reader has been trained to conclude "same readings, same class".
3. **"Keep all five local curves" is where it bites.** The rows at 5, 47, 113, 227 and both bits at 17 all vanish on $V$. Only 11, 13 or 19 see it, and the paper says so only in passing ("We use 11 to see the fourth direction").
4. **The ordinate.** The paper says three times that the ordinate is immaterial, ending with "Negation preserves every class modulo doubles". Modulo 4 the sign is the whole message, and $(44,\pm15)$ prints the same before and after "reversing".

## Tactical advice

- **State the two bits of the translation, not the answers.** If you show the points, give each a definite ordinate and drop the $\pm$.
- **Keep two layers of bits apart in words.** The bits of the class below are all 1; the bits of the translating class are 0 and 1. The reader will otherwise apply the "Bit on $W$" column to the wrong one.
- **List the four candidates before the comparison.** Say outright that they differ by $\langle U,V\rangle$ modulo known points.
- **Add separating readings if the argument needs them.** A reading at 5 or 17 separates the $U$ part; only 11, 13 or 19 separates $V$.
- **Defuse the coincidences.** The shared ordinate 15 and the multiplier 14 echo $P=(1,14)$ and $-P=(1,-15)$ on the slope-six page.
