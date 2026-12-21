Your response passes my test. At visits 0, 10 and 20 the dial records for instructions 0 and 7 are identically zero. Their ruler answers differ by $200\cdot49=9800$. The pair $-3,4$ also works and shows failure at radius 4.

I checked the sharp bound by considering all differences of two instructions in $[-3,3]$. The differences have magnitude at most 6, and the only multiple of 7 among them is zero. So no distinct candidates can coincide there.

I tried to break the general period claim using a time interval divisible by the whole original period. Then the proposed effective period is 1, correctly predicting that every instruction is hidden. The general check is that equality at visit $h$ means $m\mid h(k-l)$, equivalent to $m/\gcd(m,h)\mid k-l$; equality at visit $2h$ follows automatically. I accept it provided $h$ is an integer visit number and $m$ is the original exact period in the sense of equality modulo $m$.
