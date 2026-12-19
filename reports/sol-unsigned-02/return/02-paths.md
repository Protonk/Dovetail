# A cut test

The new starting list gives Stein's integer sum -10-10+16+12=8, and 53771's sum 2+2+4+0=8. Hence the common signed offset is indeed C=-16K. Taking magnitudes only after addition is essential. In particular, a difference between the individual path signs cannot itself explain the two outcomes.

From the exact zeroth moment and evenness define the continuous tail function

$$
H(v)=\int_v^\infty D(u)\,du=-\int_0^v D(u)\,du,\quad v\ge0.
$$

It obeys H(0)=0. The Fourier coefficient premises prove that H is strictly positive for sufficiently large finite v. Indeed the sum of exponentials over units modulo 25 is 25 times the indicator of divisibility by 25, minus 5 times the indicator of divisibility by 5. Thus its first surviving Fourier term is 20 exp(-10 pi y). The remainder is bounded in absolute value by sum over n>=10 of 40n exp(-2 pi n y), since |a_n|<=2n and the root-of-unity sum has magnitude at most 20. The ratio of that tail bound to 20 exp(-10 pi y) tends to zero as y tends to infinity. The prefactor relating D to the Fourier sum is positive. This gives a concrete finite starting cut for its positive tail on either curve; the corresponding u depends on N.

Integrating by parts gives

$$
S_{25}=4\int_0^\infty v H(v)\,dv.
$$

Rapid decay justifies the integration and the boundary at infinity. Since H is strictly positive eventually, if the first witness holds then there exists v>0 with H(v)<0. Equivalently the unweighted signed integral from the center to the cut must be strictly positive at some cut. This is a necessary test, stronger than merely finding a negative value of D. That weaker test follows on both curves from their zero total and positive tail. The strict cut test can be checked by certified integration at a finite v and a strict sign, so a successful cut can be found by a rational-cut enumeration with increasingly tight enclosures if the first witness holds.

The converse of this cut test does not follow from the supplied moment relations and evenness. For example, on the positive half-line take D to be the sum of three identical nonnegative smooth compact bumps of mass 1 centered at 1, 2, 4, with coefficients 1,-2,1; use supports of radius less than 1/4 and extend evenly. The zeroth moment vanishes and the half-line second moment is 1-8+16=9, since the common bump variance cancels. The tail H is negative between the first and second bumps. It is positive between the second and third. For an example with strict positivity arbitrarily far out, extend the last positive bump by replacing it with a positive rapidly decreasing smooth function supported in (3.5,infinity), equal to an exponentially decreasing function sufficiently far out, with mass 1 and second moment >12. The conclusions persist. Such densities are controls for the moment inference only and I have not constructed modular forms realizing them.

To go further, finding a negative cut on Stein would satisfy a necessary condition and finding one on 53771 would falsify the converse in the real arithmetic control. The failure to find such a cut for a finite search proves little. A certificate that H is nonnegative for all cuts would imply S25>0 because of the Fourier tail, hence refute the witness. A certificate of the witness itself needs a quantitative area comparison: integrate v max(H,0) and v max(-H,0), and prove the second integral at least the first. The comparison can in principle prove strict negativity by certified quadrature, but an equality case would still need a new exact arithmetic relation. The four rational points, four path symbols, and shared offset furnish no such relation in the stated premises.
