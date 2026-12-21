# Rowan's first account

Write the pair (a,b), with a modulo 20 and b modulo 8. The possible joint records are exactly the pairs with a=b modulo 4. Necessity follows since both readings reduce to the number of joint turns modulo 4. For sufficiency, take n=a+20k; b-a divisible by 4 guarantees one can choose k in {0,1} with n=b modulo 8, since 20=4 modulo 8. Thus a joint record has difference d=b-a equal to zero modulo 4.

If d=0, advance the second dial by two. If d is any of 1,2,3, leave alone. In each case the resulting difference is nonzero modulo 4. Four-valued information d can be added across records: reducing dial sums first has no effect modulo 4, since 20 and 8 are both divisible by 4. Thus differences of added records equal sums of differences.

Perhaps the full difference is excessive for the actual move. I could keep only the flag d=0, and the answer would still work. But that flag cannot be added to determine the flag for the sum: two nonzero differences could be 1 and 3, resulting in zero, or 1 and 2, resulting in 3. In fact, I can merge odd differences for the move but not generally for addition. If the view loses a distinction between d=0 and d=2 (e.g. only sees parity), it fails: advancing helps the former and is forbidden for the latter. Examples (0,0) and (0,2) share parity and require opposite actions. If four-valued differences are regarded as additive, deleting any distinction fails: identify d and e with d≠e, then add -d to both and the resulting zero and nonzero have become indistinguishable, even though some nonzero differences may permit the same move as zero. More specifically, any additive quotient with nontrivial kernel in Z/4 contains the element 2: this follows because an odd element generates Z/4. This would identify 0 with 2 and therefore forbid a universal rule.

Question for the host: For two dials of arbitrary lengths m and n and a choice between leaving them or advancing the second by some fixed amount c, can an additive record that always permits a successful choice contain strictly fewer than gcd(m,n) distinct values?

My test of the host's answer is held back.
