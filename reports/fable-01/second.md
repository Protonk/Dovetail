# A second digit at 7

18 December 2026 · After the first run at `df410d4`. That run did not decide the fourth coefficient at 7. The equation, sign, normalization, component and generator stay as [fixed](plan.md). I have since seen the LMFDB rank listing and a published table of regulators for this curve. I have not consulted a table of these series. The regulator at 7 makes an additional digit interesting.

Before computing, fix the test. Use units modulo $7^3$, compute the weights modulo 49 and expand through degree six. Check reduction to the first run and check the sum over each group of lifts. Increase the Fourier cutoff to 380,000, charge $2q^{380001}/(1-q)$ on each half of the path, and include the bad prime 117223 now inside the cutoff. Verify its trace by counting the special fibre. A fourth coefficient divisible by 49 would leave its vanishing unresolved. A failed unique rounding must keep the interval.
