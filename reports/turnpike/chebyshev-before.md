# What would a jump cost?

22 December 2026, Pacific time. Before running this comparison.

Work on $[-1,1]$. Take an increasing unit jump at zero. Put $x=\cos\theta$ and use the cosine projection up to degree $n-1$ for even $n$. Compare the value at $x=\sin(\pi/n)$ with the average of all truncations ending at degrees zero through $n-1$. Expect the first to overshoot one by about .09 and the second to stay inside. Use a rational enclosure and state the omitted tail.

Keep $1/(1+25x^2)$ fixed next. Interpolate at $n+1$ equally spaced abscissas and at $n+1$ cosine extrema. Probe both at $1-1/n$, off the equally spaced grid. Predict growth of the former error and decay of the latter along $n=8,16,32,64$. These are single-point tests. Compute with rational arithmetic, no random selection or floating point.

Test a stronger link. Order the samples and insert the probe as well. Write a function on this ordered list as a constant plus a sum of steps. The signed error of each step ought to price the corresponding increment of the smooth function *exactly*. Measure the largest price, the price of a fixed step at zero, and the sum of absolute interpolation weights separately. Would a large unsigned allowance alone force a wrong answer for a monotone reader? Try weights $3/4,-1/2,3/4$. Keep the two experiments out of the papers until the comparison earns its place.
