## Review of Lin’s signal passage

The English note grid_tie exactly matches the manuscript and describes its Rocq theorem: a real quadratic g, two signed differences, arbitrary real origin and stride, distinct signed integer indices. Reflection_factor proves the factored difference, and the implication back uses the nonzero integer difference. With zero stride both sides of the equivalence hold. The manuscript asks for positive stride, so its use is within the theorem.

The shifted example at t=0 and t=1 warrants attention when introducing the combined instrument. The repeat claim is for the scalar difference of the observers' readings. Direct replay of the 12p signal shifted right by one half gives left/right at 0 as (1/32,-79/32) and at 1 as (79/32,-1/32). Both gaps equal 5/2, while each observer's own two readings differs by 78/32. A reader tempted to infer a repeat on either original sheet has no such certificate. The note says “equal gaps” and is correct. The weakness would be using that certificate on an instrument promising repeat or separation of the individual readings without a further model of the individual sheets.

Replay:
PYTHONPATH=experiments python3 -B -c 'from reflection import shift; from other_end import TWELVE,pair; from fractions import Fraction as F; p=shift(TWELVE,F(1,2)); print(pair(p,5,0),pair(p,5,1))'

The union of two grids also permits cross-grid pairs. In contrast the new HalfStep theorem deliberately quantifies over within-grid pairs on each actual departure separately, as required by the preparation problem. Lin's quarter-shift example realizes the additional cross-grid tie.
