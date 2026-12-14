# Two primes near the core and two near twice the core

Let $m\ge10^8$ be a covered 105 prefix, at a failed first width lift for an abundant four-prime completion, with increasing tail primes $P,p_2,p_3,Q$ at arbitrary positive exponents. **If $p_3\ge2m-122$, the completion is pseudoperfect.** This ordinary proof identifies a pair of Taylor coefficients that cannot vanish simultaneously. It also applies when the tail has no prime in the interval required by the digit argument.

As usual $2m-\sigma(m)=6$, $P\ge m-40$ and $3/m<\sum 1/p_i$. From $3/m<2/P+2/(2m-122)$ we obtain $P<m(2m-122)/(2m-183)<m+31$. Further,
\[
 1/p_2>3/m-1/(m-40)-2/(2m-122)>(1-104/m)/m,
\quad
 1/Q>3/m-2/(m-40)-1/(2m-122)>(1/2-112/m)/m .
\]
Thus $p_2<m+105$ and $Q<2m+450$. Write the primes as $d_i m+c_i$, $d=(1,1,2,2)$, with $|c_i|\le450$. Write $a_i$ for their exponents, $k$ for the tail, $b_i=1_{a_i\ge2}$, $g_i=1_{a_i\ge3}$ and $w_i=c_i-b_i$. Define
\[
 F(z)=(1-3z)\prod_i\sum_{j=0}^{a_i}\left(\frac{z}{d_i+c_i z}\right)^j-1 .
\]
Then $e=2mkF(1/m)$. Its constant and linear coefficients vanish. Its quadratic coefficient is $A=-\sum w_i/d_i^2-23/4$: the first three single-factor coefficients are $1/d_i,-w_i/d_i^2,(w_i^2+g_i-b_i)/d_i^3$, and the elementary symmetric sums of degrees one, two and three of the $1/d_i$ are $3,13/4,3/2$. Its cubic coefficient, after collecting mixed terms, is
\[
 B=\sum_i\frac{w_i^2+w_i+g_i-b_i}{d_i^3}-33/4 .
\]

Put $M=\max(2,1+\max|c_i|)\le451$. At $r=1/(2M)$ the sum of the absolute coefficients of each nonconstant single-factor part, weighted by $r^j$, is at most $r/(1-(|c_i|+1)r)\le1/M$. The weighted absolute sum of the nonconstant coefficients of $F$ is therefore at most $(1+3/(2M))(1+1/M)^4-1\le16/M$ by expansion at $M\ge2$. Terms of degree four and above contribute at most $256M^3/m^4$ at $z=1/m$, uniformly in all exponents.

If $A\ne0$, then $|A|\ge1/4$. The unrestricted cubic coefficient has absolute value at most $6M^2+100$: it equals $3/2-3(13/4)+\sum_i(w_i^2+w_i+g_i-b_i)/d_i^3$, as the mixed quadratic terms cancel the quadratic single-factor terms from the prefactor. The cubic and remaining errors then give $|F(1/m)|>1/(8m^2)$.

If $A=0$ and $M\ge32$, at least one $|w_i|\ge M-2$. All $w_i(w_i+1)$ are nonnegative, hence $B\ge(M-2)(M-3)/8-4-33/4\ge M^2/12$. The remaining error is smaller than $(M^2/12-1/24)/m^3$. If $M<32$, the two necessary cancellation equations $-4\sum w_i/d_i^2=23$ and $8\sum_i(w_i^2+w_i+g_i-b_i)/d_i^3=66$ have no simultaneous solution. Indeed vanishing of the cubic bounds each far integer $w(w+1)$ by 84: all four such terms are nonnegative and the total exponent penalty is at most 18. Thus $-9\le w\le8$, so both far offsets lie in $[-9,9]$ and avoid $2,3,5,7$. Their ordered values must be $-1,1$. The quadratic cancellation would then require the sum of their two binary flags to equal 3 modulo 4, impossible. This argument is [kernel checked](BalancedFourCoefficients.lean), independently of the offset cutoff. For a numerical replay, the [short certificate](balanced_four.py) lists the possible coefficient pairs separately for the two slopes, taking all $|c_i|\le30$, ordered within each pair, with the necessary parity and $\gcd(c_i,105)=1$. Thus $|B|\ge1/8$ and $256\cdot31^3/10^8<1/8-1/24$. In all cases abundance gives $F(1/m)>1/(24m^3)$.

The four prime lower bounds give $2mk>7m^5$, so $e>7m^2/24$. The [predecessor theorem](four_tail_predecessors.md) applies since $Q<100P$ and its radius $R\le P^2/8+70P<0.126m^2$. This places the actual excess inside the represented interval. Complementation gives a representation of $mk$.
