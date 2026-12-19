# When may we accept every surviving reply?

19 December 2026 · [The twelve primes](../../paper/which-ten.md#12-which-of-twelve) · [Back to 13](../../paper/which-ten.md#13-back-to-13) · [Checks](../../experiments/test_back_to_13.py) · [Ledger](../../CLAIMS.md)

A ChatGPT web reader returned *Back to 13* and a Python program after [the version ending with the two covers](https://github.com/Protonk/Dovetail/blob/f911843/paper/which-ten.md#what-survives-a-change-of-choice). The reader supplied the request, projection and joint counts, comparison with 1281, twelve prime rows, a witness using $P_3$ and the formula for the date. The reader took the descent from §§10–11. The [first output](reader-first.txt) precedes our checks. The original inputs are identified below by SHA-256.

| Input | Digest |
|---|---|
| `Back-to-13.md` | `2f2a6248408055927e5c619767a5549bbd1a2a405da4a8f58f47ae837ce82efc` |
| `back_to_13.py` | `3477a5aec51a97bbbbaf18864191963820db1da6e1bfc66995911bdb5cbabc2a` |

## What the test sees

Keep $Y'^2=d^3 h(X'/d)$ of §10, $d=118081$, the positive ordinates for $K,T$ of p.28 and the signed maps $z=\mathrm N(v)/b^2$ of p.31. Each test takes a triple of actual reductions, in order $5,19,13$. It asks for **one** class of the global $2^n$-Selmer group giving all three specified cosets modulo $2^n$. A new test may use a new class. The record alone never specifies which class accounted for it. The rational answer requires a single rational point giving the exact reductions.

Our calculations use $1,2,4,8$ for $P_1,P_2,P_3,P_4$ respectively. The reader's bit order starts with the high bit. Our labels for $K,T,U,V,L$ are $8,9,11,6,13$. Use the [descent](../keep47/pairing.md) for the rational plane, the surjection through 4 and the two cyclic factors of order four in the 2-primary Tate–Shafarevich group. Use [PAIRING@2](../../sources/README.md) for the maps in the Kummer sequences and [LOCAL2@7](../../sources/README.md) for the local conditions on the twists. These are exact calculations with no series, precision choice or omitted tail. The rank and complex order comparison reuses [the earlier bounds](../../paper/README.md#checking-the-six-twists).

## Which replies were still impossible?

At 8 the zero class admits precisely the fifteen records realized by multiples of $T$. To discard the other 105 passing records we need to know that every rational record belongs to $8G$. The descent supplies that inclusion. Trying the same shortcut on 1281 would discard seven genuine replies at 13.

At 16 the last fifteen impossible records form **one coset** of the fifteen rational records. The request $(O,O,(4,0))$ is one representative. At 32 that entire coset disappears. For a surviving record, match the first reply with a multiple of $T$ to determine the coefficient modulo five and the second to determine it modulo three, as on [p.43](../../paper/which-ten.md#what-may-we-do-with-the-fifteen-replies). Even a complete list of the records says nothing about which rational class modulo $2^k$ supplied a record. Every such class occurs over each record.

The original question can also be asked of a smaller stock of points. If we had found only $K$, the same table through 32 would leave ten unexplained records. We could not infer from those ten that a later test must remove something. At these three primes the multiples of $T$ settle the question. On restoring 17 they give only 60 of the 360 records.

## Replay

From a flat checkout with Python 3.9 or later run

~~~sh
python3 -B -m unittest discover -s experiments -p test_back_to_13.py -v
./scripts/check.sh
~~~

The first command uses the repository's arithmetic. It needs neither of the original inputs. The second also runs the preceding controls for the descent and the Lean checks for the separate results on finite observations.

* **Twelve primes.** Read the table from the paper. Check every root and mask and count the vanishing forms for all 29 subspaces among 67 that fill 17. On 1281 the three surviving primes are $5,11,379$. On 118081 they are $5,19,13$. The two local curves at 13 are isomorphic. The exhibited point on 1281 maps to a generator while $K,T$ map to the identity on 118081.
* **Signs.** The [first cover calculation](cover-first.txt) includes the four earlier signed points at 47 and 113 and every projective vector on the two covers at 13. Normalize the first nonzero entry to one and enumerate lexicographically. The replay checks the two displayed minors, the ordinate formula and the chord computed separately over $\mathbb F_{13}(\sqrt2)$ at all sixteen local points. Keeping 113 gives $(4,0)$ for the difference through 8. Keeping 47 gives $O$.
* **Records.** The [local audit](audit-first.txt) takes the full preimage in the 960 triples, through 64. Compare the result with repeated doubling of the parity subgroup in the actual reduced groups. Check the printed counts, the conditional column with both other replies fixed, the last coset and the failure of the endpoints to lift. An auxiliary cyclic group of order 24 shows how an unrealized odd part can persist even when the obstruction map is zero. This is a finite group example.
* **Putting 17 back.** The [first calculation](restore-first.txt) tests $K-12T$ and $15T$ above the zero triple, then adds the fifteen chosen representatives. The replay checks each of the 360 records, all four rational classes modulo doubles over each triple, and the action of every power of two on the cyclic group of order fifteen. Multiplication by three fails the same test.

The stabilization argument for arbitrary depth and the exact criterion for accepting all records are [proved on p.42](../../paper/which-ten.md#what-permits-us-to-stop). The finite computations check their consequences. The implication from a nonzero complex coefficient in §12 remains open.
