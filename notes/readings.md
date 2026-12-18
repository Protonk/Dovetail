# Six stopping rules

Numbers after @ are one-based PDF pages in the [catalogue](../sources/README.md). Quotation marks indicate source wording. The stop tests below state precisely what I would allow a program to return.

## Manin

[MANIN] [English scan, printed pp.67–70, PDF 61–64](https://www.mathnet.ru/php/getFT.phtml?jrnid=rm&paperid=5277&what=fullteng#page=62), read online. Theorem 11.1 assumes the Hecke equation with effective level and BSD over Q, including the leading term. Outputs are a basis and the order of Sha. Note 11.2(a) mentions descent with Cassels–Tate for a principal homogeneous space B and explicitly cautions about effectiveness.

In 11.2(b) it is **Shafarevich** who proposes algorithmic impossibility of finding a basis, alternatively of deciding emptiness of B(Q). Manin qualifies the target with “or rather the conjecture on the finiteness of” Sha. He allows a modified BSD without finiteness and regards the functional equation as particularly resistant. This is more qualified than Zimmer's retelling. Neither author supplies the impossibility proof.

In 11.3 the analytic estimate and leading coefficient give an upper bound on the height determinant using $|\mathrm{Sha}|\ge1$. A positive lower bound on nontorsion height and Minkowski successive minima bound the last needed independent direction. **Stop the finite enumeration once every point within the Weil height ceiling (56) of Lemma 11.4 has been considered.** Section 11.5 still requires descent from finite index. In 11.6 stop approximating the Sha order only when the predicted integer is unique. The online extraction loses the displayed (56), so use Zimmer's legible version below for constants.

## Zimmer

[ZIMMER@13] §6 p.222 names Stephens and proposes combining methods. The preceding paragraph on p.221 [ZIMMER@12] says “It is because of this portion of Manin's algorithm that it must be termed ‘conditional’.” In his notation $H\le H'=|T|^2 A/\lambda$ uses the leading coefficient, with A an upper bound for the absolute normalized derivative and $\lambda>0$ a lower bound for the local and infinite factor. **Given the estimates, stop the search at the bound in the theorem on p.213** [ZIMMER@4], transcribed in his conventions,
$$d(P)\le\delta+\frac{2^{2r'}}{c_{r'}^2}(H')^2\max(1,(h')^{2(1-r')}).$$
Here $r'$ bounds rank, $h'$ bounds nontorsion height from below, $\delta$ bounds the deviation, and $c_i$ is unit ball volume. The subgroup modulo torsion has index at most $r'!$. The cube witnesses use none of these conjectural estimates.

## Stein

[STEIN@9]–[STEIN@11], pp.3–5. Start with an equation. Search simultaneously for independent points and derivative exclusions. Proposition 1.3 says “At this point, by Conjecture 1.1, we know the true value of r.” **At equal reports k return k if the opposite inequality $a\le b$ is already secured.** Equality of the actual ranks ensures that such a stage arrives. The limit in §1.4.1 [STEIN@15] gives no permission to round without error control.

Proposition 1.5 uses only r after that. A detail worth protecting in Lemma 1.4 is the passage from spanning classes to *representatives of every class* of bounded height. A sum of chosen generators need not have their maximum height. Use this repair. Compute $s=r+\dim E(\mathbb Q)[2]$. Enumerate all points and keep distinct classes by solving $2X=P-Q$ exactly. Stop at $2^s$ classes, including any coming from higher 2-power torsion. Take a strict rational upper bound B for **all** representative heights, and C for the absolute height discrepancy. Enumerate through naive height $B+C$ with a safe integer coordinate cutoff. This covers every point of canonical height ≤ B. If Q of least height outside the generated group remained, write $Q=P+2R$ using its representative. Then R is also outside, whereas the triangle inequality for the square root of height gives $2\sqrt{H(R)}\le\sqrt{H(Q)}+\sqrt{H(P)}<2\sqrt{H(Q)}$. Contradiction. Torsion has height zero. From generators, enumerate true integer relations until their rational span has dimension number of generators minus r. Saturating this relation lattice over the integers kills exactly the torsion ambiguity. Smith normal form gives a basis of the free quotient and the finite torsion can be computed separately.

## Poonen

[POONEN@9], draft §4.2 pp.8–9, and §2 for the Turing convention. Descent needs “at least that the p-primary part of X(E) is finite for some prime p.” **Stop on equality of point count and a descent cap**, as derived in [arithmetic](arithmetic.md). Search primes in parallel. This condition suffices for rank. It need not give a numerical order for the whole of Sha.

For an unpointed smooth genus-one curve X, Poonen instead assumes finite Sha of its Jacobian for the stated total procedure. Dovetail the following tests. Return yes upon finding a rational point. Return no upon local failure anywhere, including the real place, or upon verifying a nonzero Cassels–Tate pairing of the everywhere locally soluble class with another such class. Under finiteness the pairing detects every nonzero class. Local success everywhere alone gives no stop. See also the distinct finite-fibre reduction in [the audit](audit.md).

## Mestre

[MESTRE@3] p.210 distinguishes the conjectural arithmetic reading in 1986. In [MESTRE@6] p.213 the zero sum counts multiplicity with a symmetric limiting prescription. On pp.216–218 [MESTRE@9]–[MESTRE@11] one seeks an upper bound on central multiplicity from chosen test functions and the known coefficients.

| Original, p.217 | Translation |
|---|---|
| « une partie réelle positive dans la bande critique » | a nonnegative real part throughout the critical strip |
| « les seuls zéros de L situés dans la bande critique ont une partie réelle égale à k/2 » | every zero of L in the critical strip has real part k/2 |

In II.1.1 use an even compactly supported profile with nonnegative Fourier transform and divide its dilation by $\cosh(x/2)$ to secure the strip condition. In II.1.2 assume GRH **for this L-function** and use the dilation alone. On the center line Fourier positivity suffices. **Discard other zeros only once their contributions have nonnegative real part and divide by a positive central weight.** An integer interval or the sign may then settle b. For $x=m\log p$ the damped multiplier is $p^{-m/2}/\cosh(x/2)=2/(p^m+1)$, versus $p^{-m/2}$, both before multiplying by the profile. [Exact check](../experiments/controls.py) compares squares with known signs.

## Golshani

[GOLSHANI@4]–[GOLSHANI@6], supplied v3. Fix finite data in $\mathbb Z^2\times G_0$. For radius n, enumerate two sets of centers in the box of radius $n+r$ times the full finite group, where r bounds every tile offset. Require unique coverage of the inner target, disjointness even of the overhangs, and no coverage outside the infinite target. **Stop negatively when a level is empty.** A successful finite level alone gives no positive stop.

Definition 2.4 and Lemma 2.5 work because every possible center for an inner point lies within that margin. Restriction preserves validity. Every level finite and nonempty gives an infinite compatible branch by weak König's lemma in ZFC. The union tiles, since every coverage requirement is eventually imposed and collisions have finite witnesses. Unrelated choices at each level need not glue.

Lemma 2.6 uses $N=|G_0|(2(n+r)+1)^2$ and $2N$ bits. Universally bound by w a candidate β-code for successive doublings up to $t=2^{2N}$. If valid, require a working $s<t$. The doubling checks, bit extraction by remainder and finite coverage tests are bounded. Quantifying over every w eventually includes a real code. A false instance has specific n,w whose bounded failure PA can prove. Only now use Thms 2.3 and 2.7. If the fixed tiling sentence is independent of ZFC and ZFC proves the coding equivalence, neither PA direction is provable because ZFC interprets PA. Falsity would give a finite refutation, so this particular $\Pi^0_1$ sentence is true externally. The independent-instance input and its attribution require the [separate audit](audit.md).
