## 1. How expensive can ignorance of the prime be?

**Claim.** For every integer k ≥ 1 we can mark 6k rational points on the same unit circle and choose two odd primes so that either named prime costs exactly one degree and the unannounced choice costs exactly 2k. The primes and marked population can depend on k. No bound on the heights of these points is imposed.

For a fixed prime join two distinct points when they reduce to the same point. These are exactly the pairs the extra bit must separate. For a whole menu take the union of the edges. The permitted answers are precisely the proper two-colourings of this graph. If a colouring exists, its price on the circle is half the number of changes of colour in cyclic order.

To see this, subtract a sufficiently small positive constant from a polynomial if any marked value vanishes. This keeps all labels and makes all values at the marks nonzero. Each change requires a distinct zero in the intervening open arc. A polynomial of total degree d restricts to a trigonometric polynomial of degree at most d. Substitute z = exp(iθ) and multiply by z^d. The result has degree at most 2d in z and is nonzero unless the original restriction vanishes identically. Conversely, pick one rational circle point inside each changing gap. Pair them and multiply the equations of the joining lines. Each line changes sign at its two transverse intersections and nowhere else on the circle. Choose the overall sign at one mark. For no changes, use a constant.

### Put the same points in two different orders

Number the points from 0 to 6k−1. Write these signs of (x,y) in **number order**, repeating the row k times.

| Index modulo six | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Quadrant | −− | +− | ++ | −− | −+ | ++ |

Within each quadrant put the points in increasing number order counterclockwise. Start each quadrant at its axis.

At p insist that the pairs with equal readings be exactly (0,1), (2,3), …, (6k−2,6k−1). At q use (1,2), (3,4), …, (6k−1,0). The x signs separate the first pairs and the y signs separate the second. Each prime actually has collisions, so degree zero fails.

Together these edges form one cycle. The only permissible markings are even versus odd and their reverse. Around the circle, starting at the positive x-axis, parity runs as follows.

| Quadrant | Parities in angular order |
|---|---|
| ++ | even, odd repeated k times |
| −+ | k evens |
| −− | even, odd repeated k times |
| +− | k odds |

There are 2(2k−1) changes inside quadrants and two more across their boundaries. Thus 4k changes force degree 2k, which the line construction attains.

### Can we really put the points there?

Use (x,y) = ((1−t²)/(1+t²), 2t/(1+t²)). Choose distinct primes p,q greater than (3k)²+1. Number the pairs for each prime separately from 0 to 3k−1. Prescribe t modulo each prime to be the number of the pair containing this point. The two prescriptions specify a single residue modulo pq. The denominators 1+t² are nonzero at both primes. The inverse t = y/(1+x) shows that the coincidences are exactly the prescribed ones.

Choose pairwise disjoint open angular intervals in the desired order and quadrants. They give real open intervals for t. Take D sufficiently large and congruent to 1 modulo pq. For each point some a/D with a in the prescribed residue class lies in its interval, since these choices have spacing pq/D. This realizes the two matchings and the real order simultaneously. It also explains why throwing in all rational points destroys the game. Even a single prescribed parameter residue at both primes has infinitely many rational lifts.

### Twelve actual points

The smaller primes 7 and 11 also work for k = 2 since −1 is a nonsquare at both. The parameters in number order are

    −35/4, −77/104, 11/74, −57/20, 29/18, 13/45,
    −5/3, −5/24, 24/41, −17/15, 27/4, 31/37.

The counterclockwise order is 2, 5, 8, 11, 4, 10, 0, 3, 6, 9, 1, 7. On these twelve points

    (x−2y)(x−y)(3x−y)(x+y−1) > 0

holds precisely at the even numbers. The first three lines pass through the centre. The last passes through (1,0) and (0,1). With either prime alone 64 markings work. With both allowed two work. The OCaml client tries all 4,096 markings using each installed solver and checks every answer. The proof of the general family above is independent of those runs.
