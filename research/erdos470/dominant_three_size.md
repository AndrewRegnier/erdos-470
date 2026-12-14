# A size bound in the dominant fourth-power case

Suppose $n=x^2p^{2a}$ is odd and weird with excess three, $p$ is a prime coprime to $x$, and $p^{2a}>x^2$. Necessarily $3$ does not divide $n$, since otherwise its proper divisor 3 represents the excess. Write $S=1+p+\cdots+p^{2a}$. The unit-quotient identity gives

$$2x^2=S-3p,\qquad \sigma(x^2)=T(p)=p^{2a}-3p+3,\qquad
\frac{\sigma(x^2)}{x^2}=2-\frac2p+\frac1{px^2}.$$

The congruences and square-residue sieve exclude $p\le10^8$, for all exponents. To see why the initial prime progression suffices, every odd prime of $S$ splits for the quadratic character of $-6$, since $S\mid 2(xp^a)^2+3$ and $3\nmid S$. Thus $S$ lies in the multiplicative subgroup $1,5,7,11$ modulo 24. Modulo three, $p\equiv-1$ would give $S\equiv1$ and $2x^2+3p\equiv2$, so $p\equiv1$. The possibilities 7 and 13 modulo 24 contradict the subgroup restriction. If $p\equiv19\pmod{24}$, $S\equiv1+4a\pmod8$ whereas $2x^2+3p\equiv3$. This leaves $p\equiv1\pmod{24}$. The pinned Lean result gives $p\equiv1\pmod{48}$ and $a\equiv2\pmod{24}$ from the cofactor equation on this progression. The finite computation covered the weaker initial progression, using local periods dividing 720,720 and primes through 401. [Lean congruences](DominantThreeCongruence.lean) · [Periodic sieve](dominant_excess_three_periods.py)

For a prime $r\mid x$ the polynomial $S(z)-3z$ must have a nonzero root modulo $r$. For a prime $\ell$ dividing $T(p)$ there must be a local $z$ with $T(z)=0$ and $S(z)-3z$ twice a square modulo $\ell$. For $r^b\parallel x$, every prime of $1+r+\cdots+r^{2b}$ divides $T(p)$. Screening both kinds of conditions through 1,000 gives lower bounds $b_r$ on permissible exponents. At $a=2$ the check also branches on whether each of $5,7,31,79$ divides $x$. Whenever one divides $x$ it cannot divide $T(p)$ by the unit-quotient identity.

For any positive integer $K$, write $A=2-2/10^8$. Multiplicativity gives the exact lower bound

$$x>A^K\prod_{r\ {\rm permitted}}\min\left(1,\ r^{b_r}\left(\frac{r-1}{r}\right)^K\right).$$

For primes beyond the screening range use $b_r=1$. The checker verifies that their factors all equal one, by monotonicity. Floating-point logarithms choose $K$ only. The selected inequality and its right hand side use integer powers and exact rational arithmetic.

At $a=2$ the least lower bound across the 16 branches exceeds $8.19\cdot10^{59}$. Consequently $p>9\cdot10^{29}$ and $n>4\cdot10^{239}$ in the fourth-power case. The integral-point argument now excludes the fourth-power case altogether. Consequently every dominant exact prime power in an odd weird number of excess three has exponent at least 52, since its half exponent is 2 modulo 24. [Exact bound checker](dominant_three_size.py) · [Quartic proof](fourth_power_quartic.md)

The quartic also constrains a fourth power of any size in such a number. Put $S=1+p+p^2+p^3+p^4$ and $j=(2x^2+3p)/S$. This is a positive integer and $3$ divides neither $p$ nor $x$. Since $x^2$ and $p^2$ are 1 modulo 24, $2x^2$ and $2p^2$ are both 2 modulo 48. Also $p^5\equiv p\pmod{48}$ and $p^4\equiv1\pmod{48}$, since every unit of $\mathbb Z/48\mathbb Z$ has fourth power 1. It follows that $pS=p+p^2+p^3+p^4+p^5\equiv 2+3p\pmod{48}$: indeed its difference from $2+3p$ reduces to $(p+1)(p^2-1)$, divisible by 48. As $S$ is a unit modulo 48 (odd, and either 1 or 2 modulo 3), we have $j\equiv p\pmod{48}$. The quartic excludes $j=1$. Thus $j\ge5$ and $2x^2=jS-3p>5p^4$, even without assuming dominance.

Combining the exponent bound with the prime sieve, $p>10^8$ and $2x^2>p^{52}$ give $n=x^2p^{2a}>5\cdot10^{831}$ whenever an exact prime power exceeds its cofactor.
