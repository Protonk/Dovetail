# Mira's first account

The endpoints must be 0 and 17. The bill is the minimum of max(p,17-p) over marks p, so nine suffices exactly when 8 or 9 is a mark.

I checked every seven-element subset of 1 through 16 with endpoints adjoined, counting all 36 positive pair distances. Exactly four rulers fit. Up to reflection they are A = (0,1,3,4,5,10,12,14,17), bill 10, and B = (0,1,3,8,10,12,13,14,17), bill 9. Both have the advertised distances, so there is no unique bill yet.

For each strip length j I counted the lexicographically smaller of each binary substring and its reverse. A and B have identical counts at lengths one through four. At length five the strip 00011 up to reversal occurs once in A and never in B. Thus allowance five is necessary and sufficient, and the report will always leave two reflected rulers consistent while determining the bill.

A short completeness proof is available by peeling largest unused distances. Keep a set of placed marks including the endpoints and subtract exactly the distances among those marks from the original multiset. The largest positive remainder m must be the distance of some unplaced mark from an endpoint: any distance involving an unplaced mark is at most the greater endpoint distance of that mark, which itself remains in the remainder. Thus branch on adding m or 17-m, discarding branches when the distances from that mark to the placed marks overdraw any multiplicity. Since the first remainder maximum is 16, orient by reflection to put 1 in the set. Here are all surviving placements after that, suppressing the common 0,17,1:

- 3,14 or 14,3 (same set).
- From that set, 4 or 13.
- From 4, add 5 then 12 or 12 then 5 (same set), then 10, giving A.
- From 13, add 5 (dead end) or 12, then 10, then 8, giving B.

A finite checker needs to verify the residual multiplicities at each branch, including every rejected candidate, the terminal residuals, the bill on each complete set, and the strip histograms. It can instead enumerate all choose(16,7) subsets.

Test question: does the report contain a length-five strip equivalent to 00011? Yes gives bill 10; no gives bill 9.
