

## 3. Twenty-five answers each

Start me at a dot of your choosing. Which dots can I now visit?

On the first sheet the two remainders of your dot modulo five stay fixed. Every such pair occurs, and by taking steps of five I can reach every dot with those two remainders.

On the second sheet the one remainder modulo 25 stays fixed. Every value occurs since $3\cdot(-8)=1-25$. I can reach every dot with the same remainder. Apply the test of §2 to the difference of the two dots.

There are 25 possible sets of stops on each sheet. Within each set, the difference of any two dots is an allowed journey. Call such a set a **class**. Add classes by adding representative dots. Changing either representative adds an allowed journey, so this is well defined.

| | Class of a dot | Number of classes | Least multiplier sending every class to zero |
|---|---|---:|---:|
| First | $(x,y)\bmod 5$ | 25 | 5 |
| Second | $3x+4y\bmod25$ | 25 | 25 |

We have just computed two quotients of the same group of dots, $\mathbb Z^2$. They are $(\mathbb Z/5)^2$ and $\mathbb Z/25$. Their common size is the **index** of the allowed movements in the full grid. The last column is the **exponent** of the quotient. It answers a question about every possible departure, including ones we did not make.

**Did we need to know where east was to count?** Suppose our arrows are $(a,b),(c,d)$ with $ad-bc\ne0$. Interchange the arrows, reverse one, or add a multiple of one to the other. Each operation can be undone. We retain the same possible journeys and the same absolute determinant $|ad-bc|$.

Use division with remainder on the north coordinates until one is zero. Reverse arrows as needed to get $(u,0),(v,w)$ with $u,w>0$. First bring the north coordinate into $0,\ldots,w-1$ using the second arrow. Then bring the east coordinate into $0,\ldots,u-1$ using the first. Two different dots in this rectangle cannot differ by a journey. Their vertical difference would have to be zero, then so would their horizontal difference.

There are $uw=|ad-bc|$ classes. On both sheets the area of the square counted them exactly.





## 4. Let a prime tell the sheets apart

Use $K$ for one step east and $T$ for one step north. On the twist of [*Which Ten?*, §11](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#11-can-we-keep-47-fixed) they are rational points. Put $d=118081$. The equation and the points are
$$
\begin{aligned}
 Y'^2&=X'^3-3dX'^2-1264d^2X'+18496d^3,\\
 K&=(3073803620/247^2,\ 81934764268439308/247^3),\\
 T&=(726084106992/481^2,\ 178143960147476552/481^3).
\end{aligned}
$$
Use the group law. $O$ is the point at infinity and $-P$ reverses the ordinate of $P$. A pair of counts $(i,j)$ now gives $iK+jT$. Our two choices of arrows are
$$
 (5K,5T),\qquad (3K+4T,-4K+3T).
$$

**Try to recognize the pair.** A reduction at a good prime respects addition. In the following table you can take the first two columns of points as given. Take $m$ times each of them before making your comparisons.

| Prime | $K$ | $T$ | $m$ | $mK$ | $mT$ |
|---:|---|---|---:|---|---|
| 5 | $(0,1)$ | $(2,2)$ | 1 | $(0,1)$ | $(2,2)$ |
| 43 | $(37,29)$ | $(18,25)$ | 8 | $(42,41)$ | $(25,4)$ |

In each row $U=mT$ has order five. At 5 we have $mK=2U$. Thus the second sheet gives $(6+4)U$ and $(-8+3)U$. Both arrows disappear. So do the arrows on the first sheet.

At 43 we have $mK=3U$. Now the same instructions give $13U$ and $-9U$. Which pair did we get back?

To check the table, put $f(X)=X^3-3dX^2-1264d^2X+18496d^3$. With two distinct abscissas use the slope of the chord. To double use $f'(X)/(2Y)$. A vertical line gives $O$. Otherwise for slope $l$ and first point $(X,Y)$ the sum has coordinates
$$
 Z=l^2+3d-X-X_2,\qquad l(X-Z)-Y .
$$
For instance, at 43, doubling $U$ gives $(42,2)=-mK$. Doubling again gives $-U$. So the second sheet returns exactly $(mK,mT)$ while the first gives $(O,O)$.

How do we know there really is a full grid of rational points underneath our arrows?





## 7. Lay the tracing down again

The two arrows on a sheet are perpendicular for the ordinary grid ruler. Are they perpendicular for the height ruler?

Put $p=H(K)$, $r=H(T)$, $z=H(K+T)$ and $q=(z-p-r)/2$. The squared length of $iK+jT$ is $p i^2+2qij+rj^2$. The next page gives the error bound used in this [calculation](https://github.com/Protonk/Dovetail/blob/main/reports/fable-07/enclosures.txt).

| Point | Lower squared length | Upper squared length |
|---|---:|---:|
| $K$ | 24.789799 | 24.805425 |
| $T$ | 25.225112 | 25.240738 |
| $K+T$ | 44.386796 | 44.402422 |

Even the upper endpoint for $z$ is less than the sum of the two lower endpoints for $p,r$. The angle between $K$ and $T$ is obtuse. On the second sheet the inner product is $12(r-p)-7q>0$. The angle is acute.

**Give me just the first move $A$.** The two squared lengths are
$$
 25p>619,\qquad 9p+24q+16r=12z-3p+4r<560.
$$
On the first page I let you have all the distances. Now one will do.

**Can we still use the areas?** Drop a perpendicular from the tip of $T$ to the line of $K$. Its squared length is $r-q^2/p$. Multiplying by $p$ gives the squared area
$$
 D=pr-q^2 .
$$
Changing the two arrows by the columns $(a,b),(c,d)$ of an integer matrix multiplies area by $|ad-bc|$ and hence $D$ by $(ad-bc)^2$. This also follows by expanding the three inner products. Try [`Dovetail.Depth.area`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Depth.lean). Both of our pairs give $625D$.

For $K,T$ themselves the enclosures give $617<D<619$. In particular no nontrivial integer combination is torsion. So the two sheets of §4 do sit on a grid with independent axes $K,T$. They each have index 25 in *that grid*.

**Is there more paper between the lines?** If $K,T$ have index $I$ in the whole free group of rank two, the squared area on a basis is $D/I^2$. This last quantity is the **regulator**. Before calling $D$ the regulator we owe the reader $I=1$.
