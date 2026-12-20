# Second sitting — the entry through 16

I would return X₄. It passes the requested record through 16, but it fails to continue your specified Δ₃.

I first looked at the table on p.41. X₄ does indeed give (4,0) at 13. Both records also admit O at 5 and 19. If I were only checking the successive records, I would accept it; even forgetting the precision of the local replies cannot distinguish the two classes at 8. The test I must perform instead is equality under the Selmer projection p₄,₃.

Write w=P₂+L. The paper gives Δ₃=ι₁,₃(w), because Y−X=j(w). It also gives π(X)=L since the two covers lift L. Inclusion followed by projection multiplies the included coefficient by two. Thus
[
p_{4,3}(X_4)=p_{4,3}(\iota_{2,4}X)=\iota_{1,3}(L),
\qquad
\Delta_3=\iota_{1,3}(P_2+L).
]
These cannot be equal. One check is that inclusion ι₁,₃ is injective by the torsion sequence (there is no rational 4-torsion since there is no rational 2-torsion). Alternatively, project their images to Sha. The former image is bar L and the latter is bar V, distinct since bar U, bar V are independent and bar L=bar U+bar V. This is an actual difference between the classes, even when their three local replies coincide.

Keep Δ₃ exactly as written. Choose Z in S₂ with π(Z)=P₂+L, which exists because W₂=W by §10. My replacement entry is
[
Z_4=\iota_{2,4}(Z).
]
The paper's projection formula with n=3 gives
[
p_{4,3}(Z_4)=\iota_{1,3}(P_2+L)=\Delta_3.
]
At the larger level, inclusion multiplies the local representatives of Z by four. This kills the 2-primary components at 5 and 19; O is an allowed full reply at both places because the odd components lie in the coset ambiguity. At 13 the bit of P₂+L is one, so a local representative of Z has order eight, and four times it is (4,0). Therefore Z₄ continues the first entry and passes precisely the three requested replies.

The stumbling point was that the table's row through 16 seems to suggest taking either of the two original included endpoints, since both have the required replies, whereas the row through 8 has the difference. But taking an endpoint is a change of class, and inclusion of the difference again would also fail: Δ₄ projects to zero and its reply at 13 is O. A lift of w through 4 is what the paper supplies for the corrected entry. This describes the corrected entry by a choice from a nonempty fibre, and every such choice works. I have not constructed explicit coordinates of an individual cover for Z from the paper; I used its supplied surjectivity and Kummer maps.
