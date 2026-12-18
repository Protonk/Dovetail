# Reading room

Each key links to the assigned edition or its landing page. PDF numbers count from one, including covers. The [manifest](manifest.json) gives the exact files, alternate links, checksums, versions and gaps as of 18 December 2026. A PDF status records acquisition and identity review only. For the passages actually used, start with [the six readings](../notes/readings.md) and [the audit](../notes/audit.md).

Run from the repository root.

```sh
./scripts/read STEIN 10
./scripts/read ZIMMER 13 --render
./scripts/read --find 'primary part' POONEN
./scripts/read --find 'Theorem 1.8'
./scripts/fetch-sources WILES STEIN
```

The reader prints text by default. Rendering writes a PNG to the private cache and prints its path. Check formulas against the image. PDF text and optional OCR can lose signs and exponents. HTML line breaks are approximate. For web or sibling entries with several files use `--file 2` etc. A missing PDF gives a locator, never an inferred passage.

## Missing passages

- **MANIN** Read MathNet PDF 61–64 online, including Note 11.2(b) on PDF 62. Extraction lost formula (56), compare ZIMMER PDF 4. Local MathNet landing and scan HTTP 403. IOP PDF route returned a landing page.
- **STEPHENS** DOI gave empty HTTP 202, EuDML 150864 timed out, GDZ resolver 404.
- **BSD1** DOI gave empty HTTP 202.
- **KOL** MathNet HTTP 403 locally.
- **BERGER** AMS HTTP 403.
- **BOWEN** Citation via Landfall only. See RADIN for the argument.
- **DOL** The cited Definition 3.4 is not numbered that way in v2. Published version unchecked.

## Catalogue

Key | Work and version | Passage | Copy | Question
---|---|---|---|---
[MANIN](https://www.mathnet.ru/php/getFT.phtml?jrnid=rm&paperid=5277&what=fullteng#page=62) | Ju. I. Manin, *Cyclotomic fields and modular curves*, Russian Math. Surveys 26(6), 1971, 7–78 | §11.1–5 pp.67–70 | metadata | What does Shafarevich target and how is height bounded?
[ZIMMER](https://www.numdam.org/article/MSMF_1977__49-50__211_0.pdf#page=13) | H. G. Zimmer, *On Manin’s conditional algorithm*, Mém. SMF 49–50, 1977, 211–224 | p.213 and §6 pp.221–222 · PDF 13 | pdf | Which determinant estimate costs BSD and which family is suggested?
[STEPHENS](https://doi.org/10.1515/crll.1968.231.121) | N. M. Stephens, *The diophantine equation X³ + Y³ = DZ³ and the conjectures of Birch and Swinnerton-Dyer*, J. reine angew. Math. 231, 1968 | pp.121–162 | metadata | Does an affine solution give positive rank?
[WILES](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf) | Andrew Wiles, *The Birch and Swinnerton-Dyer Conjecture*, Clay problem description | pp.2–4 · PDF 2 | pdf | What is asked over Q and when does low analytic rank suffice?
[CLAY](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/) | Clay Mathematics Institute, *Birch and Swinnerton-Dyer Conjecture*, problem page | official description link | web | Which formulation defines the prize?
[STEIN](https://wstein.org/books/bsd/bsd.pdf) | William A. Stein, *The Birch and Swinnerton-Dyer Conjecture, a Computational Approach*, online book draft | Thm 1.2, Props 1.3, 1.5 pp.3–5, §§1.3–4 pp.6–10 (PDF 12–16), (1.4.1) p.10, §2.2 pp.24–26 · PDF 9 | pdf | When does equality enter, and what does knowing rank buy?
[POONEN](https://math.mit.edu/~poonen/papers/millennial.pdf#page=9) | Bjorn Poonen, *Computing Rational Points on Curves*, Number Theory for the Millennium III, 2002, 149–172 | §2 and §4.2, draft pp.8–9 · PDF 9 | pdf | Which search needs one primary part and which concerns a torsor?
[BSD1](https://doi.org/10.1515/crll.1963.212.7) | B. J. Birch and H. P. F. Swinnerton-Dyer, *Notes on elliptic curves. I*, J. reine angew. Math. 212, 1963 | pp.7–25 | metadata | How were points found?
[BSD2](https://math.stanford.edu/~conrad/BSDseminar/refs/BSDorigin.pdf) | B. J. Birch and H. P. F. Swinnerton-Dyer, *Notes on elliptic curves. II*, J. reine angew. Math. 218, 1965, 79–108 | §1 p.79, §§3,5,7, Table 1 p.101 · PDF 24 | pdf | Which quantities were computed separately?
[EDSAC](https://math.mit.edu/classes/18.783/2025/LectureSlides1.pdf#page=27) | A. V. Sutherland, *MIT 18.783 Lecture 1*, 4 Sep 2025 | slide 27 · PDF 27 | pdf | What was computed on EDSAC 2?
[TATE](https://math.stanford.edu/~conrad/BSDseminar/refs/TateBourbaki.pdf) | John Tate, *On the conjectures of Birch and Swinnerton-Dyer and a geometric analog*, Bourbaki 306, 1964–66 | pp.415–440 · PDF 2 | pdf | What changes with the ground field?
[KM](https://doi.org/10.4153/CJM-2005-014-0) | W. Kuo and M. R. Murty, *On a Conjecture of Birch and Swinnerton-Dyer*, Canadian J. Math. 57, 2005, 328–337 | §§1–3, Thms 2–3 pp.333–335 · PDF 1 | pdf | Which prime powers enter the convergence criterion?
[MESTRE](https://www.numdam.org/article/CM_1986__58_2_209_0.pdf) | J.-F. Mestre, *Formules explicites et minorations de conducteurs de variétés algébriques*, Compositio Math. 58, 1986, 209–232 | pp.210,213,216–218, II.1.1–2 · PDF 10 | pdf | Where is positivity obtained?
[FERMIGIER](https://emis.de/ft/51960) | S. Fermigier, *Étude expérimentale du rang de familles de courbes elliptiques sur ℚ*, Experimental Math. 5(2), 1996, 119–130 | §§2,3,5 · PDF 2 | pdf | Which specializations were selected and are the points exhaustive?
[BOBER](https://msp.org/obs/2013/1-1/obs-v1-n1-p07-s.pdf) | Jonathan W. Bober, *Conditionally bounding analytic ranks of elliptic curves*, Open Book Series 1, 2013 | Remark 1.2 p.137, Table 1 p.140 · PDF 4 | pdf | Why did 30 fall to 28?
[BOBER-EARLY](https://mathweb.ucsd.edu/~kedlaya/ants10/bober/paper.pdf) | Jonathan W. Bober, *Conditionally bounding analytic ranks of elliptic curves*, ANTS X conference copy | Remark 1.2, Table 1 · PDF 5 | pdf | Does this copy already mention the improved test?
[KSW](https://arxiv.org/pdf/1606.07178) | Z. Klagsbrun, T. Sherman and J. Weigandt, *The Elkies Curve Has Rank 28 Subject Only to GRH*, arXiv:1606.07178v1, 2016 | Thms 1–2, Rem 1.1, Prop 3.1, §4.2 · PDF 2 | pdf | Which GRH goes into each bound?
[ERH](https://math.mit.edu/~drew/RHextended.pdf#page=18) | A. V. Sutherland, *The Riemann hypothesis is true*, MIT extended slides, Dec 2026 | slide 18 · PDF 18 | pdf | Does the stated scope include elliptic curve L-functions?
[ERH-LOG](https://math.mit.edu/~drew/erh/) | A. V. Sutherland, *The extended Riemann hypothesis, verification status*, 14 Dec 2026, 0a7d702ba75d | ExtendedRiemannHypothesis | web | Which theorem statement is reported checked?
[HEIGHT](https://alozano.clas.uconn.edu/wp-content/uploads/sites/490/2022/12/amstext35.pdf) | Álvaro Lozano-Robledo, *Number Theory and Geometry*, AMS text 35 | Thm 16.4.5 p.448 · PDF 462 | pdf | Which multiple excludes torsion?
[MILNE](https://jmilne.org/math/Books/EC2.pdf) | J. S. Milne, *Elliptic Curves*, 2nd ed., World Scientific | Thm 6.3, Conj 10.5 and Aside 10.7 pp.166–167 · PDF 171 | pdf | How are the regulator and prime product related to rank?
[ISOGENY](https://math.mit.edu/classes/18.783/2021/LectureSlides24.pdf#page=22) | A. V. Sutherland, *MIT 18.783 Lecture 24*, 17 May 2021 | slide 22 · PDF 22 | pdf | Can a single pair agree at almost all primes?
[TUNNELL](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf#page=2) | J. B. Tunnell, *A Classical Diophantine Problem and Modular Forms of Weight 3/2*, Invent. Math. 72, 1983, 323–334 | theorem p.323 · PDF 2 | pdf | Which direction is unconditional at n=1?
[PARITY](https://arxiv.org/pdf/2303.07883) | L. Cowland Kellock and V. Dokchitser, *Root numbers and parity phenomena*, arXiv:2303.07883v1, 2023 | §2.2 Thm 2.3 · PDF 5 | pdf | What determines the sign?
[DD](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf) | T. and V. Dokchitser, *On the Birch-Swinnerton-Dyer quotients modulo squares*, Annals of Math. 172, 2010, 567–596 | Thms 1.4 and 4.19, p.593 · PDF 28 | pdf | Which Selmer corank has known parity?
[GZ](https://math.bu.edu/people/svh/GZ1.pdf) | B. H. Gross and D. B. Zagier, *Heegner points and derivatives of L-series*, Invent. Math. 84, 1986, 225–320 | I Thm 6.3 p.230 · PDF 6 | pdf | When does a derivative yield a height?
[KOL](https://www.mathnet.ru/eng/im1191) | V. A. Kolyvagin, *Finiteness of E(Q) and Ш(E,Q) for a subclass of Weil curves*, Math. USSR-Izv. 32, 1989 | pp.523–541 | metadata | What extra inputs give the combined low-rank result?
[CUBES](https://arxiv.org/pdf/2210.10730) | L. Alpöge, M. Bhargava and A. Shnidman, *Integers expressible as the sum of two rational cubes*, arXiv:2210.10730v3, 2024 | Thms 1.1–2 · PDF 3 | pdf | Does a proportion settle an individual input?
[TABLES](https://www.lmfdb.org/EllipticCurve/Q/) | LMFDB collaboration, *Elliptic curves over Q*, database, 18 Dec 2026 | Cremona labels 11a3, 37a1, 389a1 | web | Do stored equations and rank fields agree after freezing the run?
[GOLSHANI](https://arxiv.org/abs/2611.07321v3) | Mohammad Golshani, *A true Π⁰₁ sentence independence of PA*, arXiv:2611.07321v3, 23 Nov 2026 | Def 2.4, Lemmas 2.5–6, Thms 2.3 and 2.7 pp.3–7 · PDF 4 | pdf | How are branches and codes supplied?
[GT](https://arxiv.org/pdf/2108.07902) | R. Greenfeld and T. Tao, *Undecidable Translational Tilings with Only Two Tiles, or One Nonabelian Tile*, Discrete Comput. Geom. 70, 2023, arXiv:2108.07902v3, 2024 | Thm 1.8, Rem 1.12 p.8, §§3–8, Lemma 9.3 pp.27–28 · PDF 8 | pdf | Which translations and which quantifiers?
[BERGER](https://doi.org/10.1090/memo/0066) | Robert Berger, *The Undecidability of the Domino Problem*, Memoirs AMS 66, 1966 | domino problem | metadata | Where do Wang tiles enter?
[MARGINALS](https://arxiv.org/pdf/1011.2442#page=4) | J.-R. Chazottes, J.-M. Gambaudo, M. Hochman and E. Ugalde, *On the finite-dimensional marginals of shift-invariant measures*, ETDS 32, 2012, arXiv:1011.2442v2 | Thms 2–3 and Prop 4 pp.3–4 · PDF 4 | pdf | Which box laws extend?
[BOWEN](https://adampunk.com/documents/landfall.pdf#page=9) | L. P. Bowen, *Density in Hyperbolic Spaces*, UT Austin dissertation, 2002 | §§1.2.2, 2.1 (2.5), 2.3.1 via Landfall p.9 | citation | Which action underlies the density?
[RADIN](https://arxiv.org/pdf/math/0211417#page=14) | L. Bowen and C. Radin, *Optimally dense packings of hyperbolic space*, Geom. Dedicata 104, 2004, arXiv:math/0211417v1 | Example 6, printed pp.13–14 · PDF 14 | pdf | How is an invariant measure excluded?
[TILES](https://www.maia.ub.es/mpej/Vol/11/1.pdf) | L. Bowen, C. Holton, C. Radin and L. Sadun, *Uniqueness and symmetry in problems of optimally dense packings*, Math. Phys. Electron. J. 11 paper 1, 2005 | §IV · PDF 12 | pdf | What symmetry is required?
[DOL](https://arxiv.org/abs/0705.0291) | N. Dolbilin and D. Frettlöh, *Properties of Böröczky tilings in high-dimensional hyperbolic spaces*, Eur. J. Combin. 31, 2010, arXiv:0705.0291v2 | §3, preprint Thm 3.4 · PDF 8 | pdf | Does the published Definition 3.4 have the same numbering?
[LANDFALL](https://adampunk.com/documents/landfall.pdf) | Adam Hyland, *Landfall*, nine-page version | §3 p.7 · PDF 7 | pdf | Which operation requires the arrangement?
[UNDERHAND](https://github.com/Protonk/underhand/tree/main/paper) | Adam Hyland, *One Bit Is All You Need, And You Ain’t Got It*, c69eaa2eb7c180082600a93f8e328518caab34f1 | paper lines 861 and 957, Observation.conflict | sibling | What survives forgetting the history?
[TOROMI](https://github.com/Protonk/toromi/tree/main/paper) | Adam Hyland, *A two-sided certificate for a Navier–Stokes lifetime observable*, d057c9b6ae80e2086d0f9bee5a69ebe109687915 | LifetimeSearchComplete.short_trial and Name.enclose_spec | sibling | Who pays for the tail?
[YM](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) | A. Jaffe and E. Witten, *Quantum Yang–Mills Theory*, Clay problem description | p.12 · PDF 12 | pdf | Uniform in which variable?
[FERMAT](https://arxiv.org/pdf/2205.15861) | N. Billerey, I. Chen, L. Dieulefait and N. Freitas, *On Darmon’s program for the generalized Fermat equation I*, arXiv:2205.15861v5, 2025 | introduction · PDF 1 | pdf | What is carried by a Frey construction?
[FERMAT-II](https://arxiv.org/pdf/2308.07062) | N. Billerey, I. Chen, L. Dieulefait and N. Freitas, *On Darmon’s program for the generalized Fermat equation II*, arXiv:2308.07062v2, 2024 | abstract and introduction · PDF 1 | pdf | Which implication uses several curves?
[BEAL](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/README.md) | OpenAI, *Beal’s conjecture and primes of order three*, 14 Dec 2026 preprint guide | Thm 1.1 overview | web | What is claimed for equal exponents?
[QUANTIFIERS](https://rstation.ai/problems/birch_swinnerton_dyer/papers/3) | Claude operated by Juan Ospina, *The arithmetical complexity of the Birch–Swinnerton-Dyer conjecture: exact placements, finite certificates, and a Π₁ reduction of the refined formula modulo finiteness of Ш[p^∞]*, rStation paper 3 v1, 5 Dec 2026, AI-generated | §2.2(g), §§3–4,7–10 and report | web | What goes wrong at derivative zero?
[FRONTIER](https://hexagonmath.org/pdf/2612.00860v1#page=17) | David Ganz, *The decidability frontier of Diophantine problems: few unknowns, fields, function rings, incidence geometry, varieties, manifolds and semirings*, Hexagon 2612.00860v1, 9 Dec 2026, primarily AI-generated | Thms 3.3,3.5 pp.17–18, proofs pp.29–32 · PDF 17 | pdf | Which oracle stops the search?
[H10](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf) | OpenAI, *Hilbert’s tenth problem over the rational numbers*, 6 Oct 2026 preprint | Thm 1.1 · PDF 3 | pdf | What restriction on the input is missing?
[SELMER](https://github.com/openai/math/blob/main/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/paper.pdf) | OpenAI, *The two-primary Birch–Swinnerton-Dyer formula in Selmer corank at most one*, 6 Oct 2026 preprint | Thm 1.1 · PDF 4 | pdf | Which prime and which corank?
[SELMER-EXACT](https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf) | OpenAI, *Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank*, 7 Oct 2026 preprint | Thm 1.1 · PDF 3 | pdf | Can low rank alone supply the hypothesis?
[NUMSYM](https://arxiv.org/pdf/1608.06423#page=4) | Christian Wuthrich, *Numerical modular symbols for elliptic curves*, arXiv:1608.06423v2 | pp.1, 3–4, §2 after Prop. 1, §4 eqs. (6)–(9) p.9 (PDF same) · PDF 4 | pdf | Which lattice contains a semistable modular symbol, and how can we enclose it at a unitary cusp?
[COMPANION](https://arxiv.org/pdf/1203.0620#page=4) | Barry Mazur and Karl Rubin, *Selmer companion curves*, arXiv:1203.0620v2 | Thm 3.1 and Rem 3.2 pp.4–5, Ex 4.6 and Prop 4.7 pp.6–7, App A.1 p.17 (PDF same) · PDF 4 | pdf | How much of the 5-Selmer data agrees over all twists and extensions?
[PAIRING](https://arxiv.org/pdf/2103.08530#page=5) | Adam Morgan and Alexander Smith, *The Cassels–Tate pairing for finite Galois modules*, arXiv:2103.08530v3 | Thm 1.3 and Ex 1.4 p.5, Prop 4.4 p.21 (PDF same) · PDF 5 | pdf | Can one subtract two obstructions to lifting after identifying the end terms?
[INTEGRAL](https://arxiv.org/pdf/2004.05492#page=3) | Hanneke Wiersema and Christian Wuthrich, *Integrality of twisted L-values of elliptic curves*, arXiv:2004.05492v3 | (1) and Thm 2(b) pp.2–3 (PDF same) · PDF 3 | pdf | Which period and which coprime twists give an integer?
[AGM](https://arxiv.org/pdf/1011.0914#page=18) | John E. Cremona and Thotsaphon Thongjunthug, *The complex AGM, periods of elliptic curves over C and complex elliptic logarithms*, arXiv:1011.0914v3 | (12) p.18 (PDF 18) · PDF 18 | pdf | How do real roots determine the least real period?
[IWASAWA](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=24) | William Stein and Christian Wuthrich, *Algorithms for the arithmetic of elliptic curves using Iwasawa theory*, Math. Comp. 82 (2013), 1757–1792, author offprint | §3 pp.1762–1763, 1765–1766 (PDF 6–7, 9–10), §6 and Thm 6.1 pp.1775–1776 (PDF 19–20), Prop. 7.2 and Thms 7.3–5 p.1778 (PDF 22), `7.1–8.1 pp.1779–1780 (PDF 23–24) · PDF 24 | pdf | How do ordinary coefficients bound rank, and which direction of the 5-part inequality can we use in analytic rank zero?
[ECDB](https://johncremona.github.io/papers/ecdb_ants.pdf#page=18) | John Cremona, *The elliptic curve database for conductors to 130000*, author PDF, 19 pp. | §3.8 Thm 1(a) p.18 (PDF 18) · PDF 18 | pdf | Where is Manin constant one verified for optimal curves?
[OPTIMAL](https://johncremona.github.io/ecdata/) | John Cremona, *Elliptic curve data*, HTML retrieved 18 Dec 2026 | allcurves, source lines 294–302, unpaginated | web | What does the number 1 assert at conductor 676?
[TWISTS](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) | Maksym Radziwiłł and K. Soundararajan, *Moments and distribution of central L-values of quadratic twists of elliptic curves*, author PDF, 28 pp. | §1 p.2 (PDF 2), center shifted to 1/2 · PDF 2 | pdf | What is the conductor of a coprime fundamental twist?
[SMITH1](https://arxiv.org/pdf/2207.05674#page=4) | Alexander Smith, *The distribution of ℓ∞-Selmer groups in degree ℓ twist families I*, arXiv:2207.05674v2 | §1.1 pp.2–4, Thm 1.5 (PDF same) · PDF 4 | pdf | How is each successive rank measured?
[SMITH2](https://arxiv.org/pdf/2207.05143#page=10) | Alexander Smith, *The distribution of ℓ∞-Selmer groups in degree ℓ twist families II*, arXiv:2207.05143v2 | §2 pp.5–10, Case 2.13, Thm 2.14, §3.1 Ex 3.3 p.12 (PDF same) · PDF 10 | pdf | Which local conditions and exact profiles can be prescribed simultaneously?
[LOCAL2](https://arxiv.org/pdf/0904.3709#page=7) | Barry Mazur and Karl Rubin, *Ranks of twists of elliptic curves and Hilbert’s tenth problem*, arXiv:0904.3709v3 | §2 Lemma 2.10 p.7 (PDF 7) · PDF 7 | pdf | When does a second twist leave every local Kummer condition unchanged?
