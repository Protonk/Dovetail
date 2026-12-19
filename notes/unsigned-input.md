# A return with its signs covered

18 December 2026 · Inputs for the first weighted experiment

Use the existing minimal equations and their normalized real symbols $z_m(a)$ from [Stein and 53771](row.md). Both signs are $+1$, both traces at 5 are $-4$. No new equation search.

* Start at denominator 125. Give numerators $9,11,12$ weights $3,1,1$ and all others zero. These were **selected after inspecting** the saved [tables](quadratic-run.txt) to make the first two unsigned reports agree while the earlier zero verdicts differ. At step $n$ keep all descendants of each numerator modulo $125\cdot5^n$, with its weight. Check the historical integers and the first three lift totals. Keep the public sum at denominator 25 for the recurrence separate from the reader's information.
* For the new test take good primes $l\equiv\pm1\bmod125$ common to the two curves. First record the first three, in increasing order, and both traces by point counts. Seek a positive lift with $a_l=2$. Also look for a common linear combination of the three lists of lifts that kills the coefficient of the old second moment on **both** curves. If needed continue in prime order. A negative control should leave such a coefficient alive.
* At each new prime include only the lifts prime to it. Use $4\pi/\Omega^+$, the real part of the normalized newform, and the square of the logarithm centered at $1/(m\sqrt N)$ for the **actual** path denominator $m$. Use the full vertical integrals. Seek a symbolic value, including the exact factor needed to compare the two curves. Do not assign any law to the signs.
* Apply the same operation to the full row at 25 and check what happens to the coefficient of Bob's unknown. Compare with the known nonzero value on 53771.
