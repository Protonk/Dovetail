The first instruction exposes $k$ modulo both ten and fourteen. Two instructions yield identical complete dial records exactly when their difference is a multiple of $\operatorname{lcm}(10,14)=70$. Later visits only multiply those residues by the visit number.

From the ruler page I have $(q(x)+q(x+20k)-2q(x+10k))/c=200k^2$, now also valid for $k=0$. For each observed pair of residues, try the 70 integers $0,\ldots,69$ and retain the unique integer $r$ matching both. List the integers $r+70n$ in $[-B,B]$. For the desired ruler number, return $200$ times the square of any candidate if all candidates have equal squares. For the instruction itself, return the sole candidate if the list is a singleton.

For $B\le34$, every record has a singleton candidate list when it comes from an allowed instruction. At $B=35$, the only collision is between $-35$ and $35$. These give the same square, so the ruler number remains recoverable, but their directions are hidden. At $B=36$, $-34$ and $36$ have identical records and different squares. These two candidates remain present for every larger bound. Thus the largest bounds are 35 for the ruler number and 34 for the instruction.

I treat a negative instruction as movement backwards modulo each dial, and the observer as knowing the bound.

**Exam question.** Could someone who sees only visits 0, 10 and 20 on both dials still recover the desired ruler number throughout $[-35,35]$? Justify your answer with an argument or an explicit pair of instructions.
