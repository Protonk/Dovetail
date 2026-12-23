Positions are zero-based. A = 110111000010101001 costs 10. B = 110100001010111001 costs 9. Reflections have the same observations.

The length-five unoriented class 00011 appears at position 4 in A (as 11000), and nowhere in B. Hence it settles the bill. The palindrome 01010 begins at 9 and 11 in A and at 7 in B. Its multiplicity is 2 versus 1, so the prediction 1 versus 0 is false. The palindrome 11011 begins at 0 in A and nowhere in B. Even one yes/no question about the presence of that palindrome settles the bill.

For every positive integer separation d, count the triples x,x+d,x+2d with all marks present. The complete table of starting marks is:

| d | A | B |
|---|---|---|
| 1 | 3 | 12 |
| 2 | 1,10 | 8,10 |
| 3 | none | none |
| 4 | none | none |
| 5 | 0 | 3 |
| 6 | none | none |
| 7 | 3 | 3 |
| 8 | none | none |

For d>=9, the span 2d exceeds 17, so no triples fit. Hence the equidistant triple count agrees at every spacing. It does not determine the bill, even when combined with the complete distance file.

A tiny overlap example is 0101010. Its consecutive length-five strips are 01010,10101,01010. Counting occurrences includes both overlapping copies of 01010, while counting disjoint copies can include only one. A tiny example of the difference between exact strips and equidistant triples is 11111: its marks at 0,2,4 contribute one triple with separation 2, yet it contains no 10101 because the intervening positions are also marked. The consecutive strips in this sitting record zeros as well as ones.

Test question for the host: Is 11011 present under the given rule?
