# Five tail primes when the first pair cannot start the interval

For a nonempty covered 105 prefix $m\ge10^8$ with first failed prime $P=p_1$ and five distinct larger tail primes $P<p_2<\cdots<p_5$, suppose $p_2-P>W+1$, where $W=\sigma(m)-m-36$. **Every abundant completion in this child is pseudoperfect**, with arbitrary positive exponents. The five-prime case genuinely can fail this first-pair width at abundance. The following argument uses the pair $p_2,p_5$ as the initial interval instead.

The covered-prefix and reciprocal bounds give $m\le3(\sigma(m)-m-35)/2<3P/2$ and $P(2m-\sigma(m))<10m$. Since $m$ is an odd multiple of 3 and $192\mid\sigma(m)$, the positive deficiency is 6 modulo 12, hence is 6. Consequently $T=m-6$, $W=m-42$, $P\ge m-40$, and $3/m<\sum_i1/p_i$. At the failed pair $p_2>P+m-41$. If $P\ge m+42$ then $1/P+4/p_2<3/m$. Thus $m-40\le P<m+42$ and $p_2>2m-81$. The bound $1/p_5>3/m-1/(m-40)-3/(2m-81)>(1/2-104/m)/m$ gives $p_5<2m+420$.

Write $p_i=d_i m+c_i$, with $d=(1,2,2,2,2)$ and $|c_i|\le420$. For the geometric factors and normalized excess use the notation of the [two-plus-two proof](balanced_four.md). Now the first three elementary symmetric sums of the inverse slopes are $3,7/2,2$. Put $w_i=c_i-1_{a_i\ge2}$ and $h_i=1_{a_i=2}$. The first nontrivial normalized index coefficients are
\[
 A=-\sum w_i/d_i^2-11/2,\qquad B=\sum[w_i(w_i+1)-h_i]/d_i^3-17/2 .
\]
In fact $B\ne0$. Vanishing would force each of the four far integers $w_i(w_i+1)$ to be at most $68+12=80$, since $w(w+1)\ge0$ and the total weighted penalty is at most $8+4$. Thus each far shift $c_i$ lies in $[-9,9]$ and avoids $2,3,5,7$. There are only two available shifts, $-1,1$, for four distinct primes.

For clarity the uniform remainder is small enough to retain the cubic bound even at the stated cutoff. Set $M=\max(2,1+\max |c_i|)\le421$. At $1/(2M)$ the absolute weight of the nonconstant series is at most $(1+3/(2M))(1+1/M)^5-1\le25/M$, by expansion. The remainder at $1/m$ beyond the cubic is at most $400M^3/m^4$. If $A\ne0$, then $|A|\ge1/4$ and $|B|\le6(M+1)^2+20$, so the quadratic dominates. When $A=0$ and $M\ge20$, $B\ge(M-2)(M-3)/8-10\ge M^2/20$, which dominates the remainder. Otherwise $|B|\ge1/8$ and $400\cdot19^3/10^8<1/16$. Thus abundance gives normalized excess greater than $1/(16m^3)$. In particular the actual excess $e$ exceeds $m^3/2$, using $e=2mk$ times the normalized excess and $k\ge(m-40)(2m-81)^4$.

For the interval choose scales $1,p_2,p_5$, $H=p_5-p_2\ge6$, and $J=\lceil\max(0,p_2-W-1)/H\rceil$. Here $H<W$, $J\le(m+461)/6+1<W$. The [two-digit lemma](CloseDigitLayers.lean) gives radius $R=18(1+p_2+p_5)+p_2 J<0.335m^2$. The initial width $T(1+p_2+p_5)-2R$ attaches every other single prime. At composite scale $t\ge(m-40)^2$, we have $2R<0.68t$. As in the [full-core predecessor argument](four_tail_predecessors.md), a missing smaller prime can replace an included larger one to give a predecessor of size at least $0.49t$. Otherwise the support is an initial segment.

* With at least three primes take $t/P,t/p_2,t/p_3$.
* With two take $t/P,t/p_2,t p_3/(P p_2)$.
* With one take $t/P,t p_2/P^2,t p_3/P^2$.

These distinct earlier scales divide the actual tail. Their minimum is at least $t/(2m+420)$, their maximum is below $2.01t/m$, and their sum exceeds $1.99t/m$. The proper weight of the two smaller ones minus $2R$ exceeds $0.31t$ and hence exceeds six times the maximum. Thus the interval from their proper layers already lets us add all three top weights $ms$ greedily. With those weights its width exceeds $(2m-6)1.99t/m-2R>2t$. This attaches the proper-digit layer at $t$ and proves induction. For $S=\sigma(k)$, the represented interval extends from $R$ to at least $TS-R$, and $TS-e=m(2k-S)>mk/2>R$ since $S/k\le(P/(P-1))^5<3/2$. The actual excess is represented and so is its complement.

This child leaves the first-pair-fit case $p_2-P\le W+1$ open for five primes at a failed first width. A successful first width lift, with five primes originally remaining, reduces to the [four-tail finiteness result](four_tail_finiteness.md). The empty seed 105 has separate digit hypotheses.

For $1155\le m<10^8$ the earlier deficiency-six sieve leaves only 1155. The [five-tail checker](five_tail_small.py) covered all 56,852 potentially abundant supports and 119,790 exponent boxes there, with zero unresolved. It also records an abundant example that really fails the proposed first-pair interval width and an explicit representation of its excess. This completes the stated child for every nonempty covered prefix.
