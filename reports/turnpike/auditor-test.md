# Rechecking the test

The earlier Counter subtraction gives excess occurrences, not the absolute multiplicities. My first test was mistaken. Here are the length-five starts of 01010, indexed by the coordinate of the leftmost bit:

| Ruler | Starts | Bill |
|---|---|---|
| 0 1 3 4 5 10 12 14 17 | 9, 11 | 10 |
| 0 1 3 8 10 12 13 14 17 | 7 | 9 |
| 0 3 4 5 7 9 14 16 17 | 6 | 9 |
| 0 3 5 7 12 13 14 16 17 | 2, 4 | 10 |

The first two rulers have the same distance histogram and both contain 01010, yet their bills differ. Presence alone cannot decide. Count overlapping occurrences, and use the test “exactly two versus exactly one.” The length-five strip is a palindrome, so independent reversal cannot alter the count.

Exact integral pairwise distances imply integral relative coordinates: translate the leftmost mark to 0; every remaining coordinate is the distance from that mark, hence is an integer.

For any positive interval radius epsilon, take the second ruler and replace its mark at 8 by 8+h where 0<h<min(epsilon,1/2). Every pair involving that mark has distance changed by exactly h in absolute value, and every other distance is unchanged. The interval slips about the original integers therefore admit this real off-grid rival with endpoints unchanged. Its bill is 9-h, since the displaced mark is closer to 8.5 than any other mark. The resulting ruler satisfies the interval-distance observations but has a different bill from its integral counterpart. A binary strip observation over integer grid positions would also need clarification for off-grid marks: the described representation with a one at every mark cannot encode it.
