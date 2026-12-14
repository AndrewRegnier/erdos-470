# Explicit prime-product bounds in eight classes modulo 60

For any eight reduced residue classes modulo 60, the product of $p/(p-1)$ over primes in those classes satisfies the bounds below.

| Range of $p$ | Strict product bound |
| --- | ---: |
| $[10^6,10^{23}]$ | $1.968$ |
| $[10^{10},10^{23}]$ | $1.518$ |
| $[10^6,10^{21}]$ | $1.881$ |

The condition $\left(\frac{15}{p}\right)=1$ gives the eight classes $1,7,11,17,43,49,53,59\pmod{60}$. Indeed the signs of $(3/p)$ and $(5/p)$ agree precisely in those classes, with the first sign positive at $p\equiv\pm1\pmod{12}$ and the second positive at $p\equiv\pm1\pmod5$.

For any set of eight reduced classes, let $\Theta(t)$ sum $\log p$ over the primes in the set up to $t$, and put $E(t)=\Theta(t)-t/2$. Theorem 1.9 of Bennett, Martin, O'Bryant and Rechnitzer gives $|\theta(t;60,a)-t/16|\le2.072\sqrt t$ for $t\le10^{13}$, taking their $y=x=t$. Theorem 1.2 gives $|\theta(t;60,a)-t/16|<t/(840\log t)$ for $t\ge8\cdot10^9$, using their small-modulus constants (1.10) and (1.11). With $C=8\cdot10^9$, summing the bounds over eight classes gives

\[
 |E(t)|\le17\sqrt t\quad(1\le t\le C),\qquad
 |E(t)|\le \frac{t}{100\log t}\quad(t\ge C).
\]

These are unconditional estimates. [Published paper, Theorems 1.2 and 1.9](https://doi.org/10.1215/ijm/1552442669) · [Full text](https://arxiv.org/html/1802.00085)

With $f(t)=1/(t\log t)$ and endpoints $A=10^m$, $B=10^n$, partial summation gives

\[
\sum_{A<p\le B}\frac1p
 =\frac12\log\frac{n}{m}+f(B)E(B)-f(A)E(A)-\int_A^B E(t)f'(t)\,dt,
\]

where the sum is over the eight classes. Here $-f'(t)=t^{-2}((\log t)^{-1}+(\log t)^{-2})$. To pass from the reciprocal sum to the logarithm of the product, use $-\log(1-1/p)\le 1/p+1/(p(p-1))$. The latter corrections sum to at most $1/A$ by telescoping over all integers greater than $A$, and $A$ is composite.

For $A=10^6$ and $B\ge10^{21}$, use $\log t>12$ on $[A,C]$ and bound the remaining integral of $t^{-3/2}$ by $2/\sqrt A$. On $[C,B]$ integrate $t^{-1}((\log t)^{-2}+(\log t)^{-3})$ up to infinity and use $\log C>18$. Also $\log B>42$. The resulting upper bound on the log-product error is

\[
 \frac{17}{1000\cdot12}
 +\frac{34}{1000}\left(\frac1{12}+\frac1{144}\right)
 +\frac1{100\cdot42^2}
 +\frac1{100}\left(\frac1{18}+\frac1{2\cdot18^2}\right)
 +\frac1{10^6}<\frac{507}{100000}.
\]

For $A=10^{10}$ and $B=10^{23}$, the entire interval uses the second estimate on $E(t)$. Here $\log A>20$ and $\log B>46$, so the upper bound on the log-product error is

\[
 \frac1{100\cdot20^2}+\frac1{100\cdot46^2}
 +\frac1{100}\left(\frac1{20}+\frac1{2\cdot20^2}\right)
 +\frac1{10^{10}}<\frac{543}{10^6}.
\]

Both estimates use $\log 10>2$. In each case, for the corresponding error bound $z$, the product is less than $\sqrt{n/m}/(1-z)$ by $\exp(z)\le1/(1-z)$. The rational comparisons for the three rows are

| $n/m$ | Upper bound on $\sqrt{n/m}$ | Upper bound on $z$ | Upper bound on the product |
| ---: | ---: | ---: | ---: |
| $23/6$ | $979/500$ | $507/100000$ | $195800/99493<1.968$ |
| $23/10$ | $1517/1000$ | $543/10^6$ | $1517000/999457<1.518$ |
| $21/6$ | $1871/1000$ | $507/100000$ | $187100/99493<1.881$ |
