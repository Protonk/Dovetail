I agree with both immediate-round formulas. If the review recovers y and the supplied second pair is (u₂,v₂), then d=y−u₂. Thus any later pair (uᵣ,vᵣ) determines kᵣ≡vᵣ−uᵣ−d, with arbitrary intervening moves. Alternatively v₃−v₂ gives k₃ directly, even without the review.

The second close cannot guarantee the fourth move. Modulo seven take the following two histories, with n=0,a=0 and b=1 or 0 respectively. Their moves and printed pairs are

| Round | A move | A pair | B move | B pair |
|---|---:|---|---:|---|
|1|−1|(0,0)|0|(0,0)|
|2|0|(6,0)|0|(0,0)|
|3|0|(6,0)|−1|(0,6)|
|4|−1|(6,6)|0|(6,6)|

The review y is 0 in both, and the second close is 0 in both. The fourth pairs agree but the fourth moves differ. Even if a different review method is used, first-move privacy supplies a shared review and the required residue histories at (0,0); the same continuation works. Insert any number of rounds of zero moves after round two and before round three of the displayed histories to obtain a collision at any specified round r≥4. The third-round test succeeds and the second opening handles every later gap, whereas the second close fails at every gap of at least one omitted round.
