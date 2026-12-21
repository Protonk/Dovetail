## Keep the date

I wrote three positive integers $I,s,k$ on a slip of paper. I will tell you the rules even if you start here.

* $I$ is less than eight.
* $s$ is odd.
* Square $2^k s$, then divide by $I^2$. The result lies between 13 and 19 inclusive.

The number I want you to recover is $2^{k+1}$. Call this the date. You may also like to recover the number I had just after squaring. Call this the order.

I offer four receipts. On each I have written one of 2, 3, 5 and 7. A receipt for 3, for example, certifies that 3 does not divide $I$. All four claims are true. You must be able to show your work to a stranger who will believe only the receipts you keep. A missing receipt tells the stranger nothing.

**Which receipts must go in the envelope if the stranger must recover the date?** Suppose you have to send the order as well.

Here is one way to try it on a laptop.

~~~sh
python3 -B depth.py 13 19 --below 8 --exclude 3
~~~

Each row gives $I,s,k$, the result of the division and the date. Try leaving off the last two words. You can put several numbers after `--exclude`. What permits the program to finish the list?
