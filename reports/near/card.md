# Have we reached the same place?

Give one page at a time. Keep your first answer, one rival and the date of any revision.

## First page

I chose one even polynomial on $[-1,1]$. From zero outwards it decreases strictly from one to zero. You know its degree is at most **fourteen**. Here are its readings.

| Radius | 0 | $1/2$ | $3/4$ | 1 |
|---|---:|---:|---:|---:|
| Reading | 1 | $15/16$ | $175/256$ | 0 |

You also have the first six Chebyshev coefficients. I write the polynomial as $\sum a_k T_k(t)$, so the constant below is the actual constant.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| $a_k$ | $5/8$ | 0 | $-1/2$ | 0 | $-1/8$ | 0 |

At degree $2m$ I interpolate on the sites $i/m$ for $-m\le i\le m$ and read at $1-1/(2m)$. I subtract the true reading. Give each sample its interpolation weight and the probe weight $-1$. Add the weights in order of increasing radius, pairing equal radii. Each running sum prices one step. Its signed charge is that price times the drop to the next reading. Keep the probe in the list.

The most expensive unit will be the first, at radius zero, once $m\ge3$. Look instead for the largest charge in magnitude. Keep every tie. If its step includes all the radii through $j/m$, before the probe, measure its distance from the centre on the ruler $s=1-2t^2$. Multiply the distance by $m$. This gives $2j^2/m$. At the probe itself use its actual radius.

**Early call.** Where will this magnified distance settle? What in your evidence entitles you to say so? Give one polynomial that fits. The four readings include every site and probe through degree four.

<!-- page -->

## A hint if you want one

Write $z=t^2$. Compare two surviving sheets by subtracting. Which four factors must the difference contain? Once you have removed them, how many coefficients do you have left to spend? Ask the same question with a degree limit of twelve.

<!-- page -->

## Last call

Give me a second possible sheet or a reason there cannot be one. I will sell one exact bit about a coefficient. Name the question before I show you my sheet.

How much would you charge to estimate the eventual distance from the original packet alone? How much if I insist on an answer realized by some possible sheet?

Suppose I had given you no degree limit. You may buy any finite number of additional coefficients and any finite number of point readings. Announce the stopping rule you would trust on the sheet $1-t^4$.
