# After two exchanges

20 December 2026. Start from §13 of *Which Ten?* at `5225d77`. In the primed coordinates use

$$
d=118081,\qquad Y'^2=X'^3-3dX'^2-1264d^2X'+18496d^3.
$$

The request is $O,O,(4,0)$ at $5,19,13$ in order. Retain actual Selmer classes. The only readings initially available are their three local cosets. An additional test at 113 takes the multiple by 15 of a representative. Keep the cover signs on p.31. Put

$$
a=Y_3-X_3,\quad b=2X_3,\quad p=p_{4,3},\quad i=\iota_{3,4}.
$$

Use $S_n$ for the test through $2^n$. Test the following separately.

* Fix $X_4$ before seeing a matching entry $e$ through 8. Send $e$ to $X_4-i(e)$. Count distinct classes retained, projections and genuine continuations. Iterate projection after this operation three times. Also try allowing the fixed class to change unseen.
* Choose lifts $u,v$ through 16 projecting to $a,b$. Compare adding $v-u$ with reflecting $z$ to $u+v-z$. Start at $u$ and apply each move twice. Determine what is independent of the chosen pair. As a control, try to continue the old translation by a translation of order two.
* The predicted difference after two additions is $\iota_{1,4}(P_2)$. Check the places already used. Search in increasing order among good odd primes below 500 where $d$ is a square and $h$ has just one root. Use the smaller square root of $d$. Test $8N$ modulo $16G_q$ on the transported $P_2$. Save the first detection. No minimality claim among other places.

The finite group calculation takes the Kummer sequence, absence of rational 2-torsion, the two rational generators modulo doubles and the two coordinates on $\mathcal X[4]$ from the paper. No estimates or analytic inputs. Keep the two calculations independent of the global identification of any chosen lifts.

## After the first run

All 21 primes tried below 500 have group order indivisible by 16. Keep that search. Now try good odd primes below 5000 where $h$ has one root. Count points by summing the quadratic character of the twist cubic. Test divisibility of the order by 16 and the bit on $P_2$ first. Record the first success for each square class of $d$ and check by addition. A nonsquare requires a local representative on the twist with the prescribed bit. It cannot use the coordinate change with a square root in the ground field.

## After checking the third move

The two possible third moves coincide from every class over $b$. Drop the requirement to repeat a fixed instruction, keeping $x,y$ fixed. Start at any of the sixteen classes over $b$. Keep only the projections to the two rows and the abscissa at 263 after each move, with a separate value for $O$. Run all sixteen four-letter words in translation and reflection. Count words, sequences of actual classes and records separately. Take one more step, then try to reconstruct the full class sequence from the resulting record and one known class. Try the same reconstruction with that class covered. For longer walks require a proof.

## After counting the eight remaining journeys

Can extra abscissae replace the one uncovered class? Among the primes already recorded in `next.txt`, use those with 2-part of order exactly 16. Keep the same fixed known anchors $x,y$ and their local marks. Multiply a representative by the odd part of the local group order. Determine which of the sixteen offsets each abscissa can separate at a visit over $a$, at one over $b$, then at the first two visits together. Track the obstruction at a single visit even if other unlabelled signs are available. Keep $O$ distinct.
