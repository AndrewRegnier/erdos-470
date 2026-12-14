# Four close tail primes after a covered 105 prefix

**Every abundant completion of a covered 105 prefix by four distinct larger primes $P=p_1<p_2<p_3<p_4=P+H$, to arbitrary positive exponents, is pseudoperfect if $p_4\le5P/4$.** A covered prefix means precisely the increasing prime-power construction in [the three-tail theorem](anchor105_three_gaps.md), including the empty prefix 105. There is no upper cutoff on the core, primes, exponents, or the diameter $H$. The proof combines a lower bound on the actual excess with a central interval constructed across different tail layers. The complete result is an ordinary proof; the linked Lean lemmas certify reusable steps.

## Uniform lower bound on positive excess

This step applies to any deficient core $m$ coprime to the four primes. Put $D=2m-\sigma(m)>0$, $k=\prod p_i^{a_i}$, $S=\sigma(k)$ and $e=\sigma(mk)-2mk>0$. Write $U=H+1$. If
\[
 P\ge10000U,\qquad P\ge10DU^2,
\]
then $128e\ge D U^2P^2$. Only the four primes need be odd.

Write $p_i=P+c_i$, $c_1=0$, $c_4=H$, and let $b_i,g_i$ indicate $a_i\ge2, a_i\ge3$. For $z=1/P$ put $J=S/k-1$. Multiplication of the four finite geometric sums gives
\[
 J=4z+Bz^2+Cz^3+R_0,\quad
 B=6+\sum(b_i-c_i),\quad C=4+3\sum(b_i-c_i)+\sum(c_i^2-2b_ic_i+g_i).
\]
For $P\ge4U$ one has $|R_0|\le128U^3 z^4$ uniformly in the exponents. Indeed the single-factor nonconstant part $u_i$ has coefficients $1,b_i-c_i,c_i^2-2b_ic_i+g_i$ in degrees one to three. For $v=(P+c_i)^{-1}$ the three truncated expansions of $v,v^2,v^3$ have respective error bounds $c_i^3 z^4,3c_i^2z^4,3c_i z^4$ by Taylor's theorem or the geometric identity. The remaining power tail is at most $2z^4$. Hence the single remainder is at most $2U^3 z^4$, $|u_i-z-(b_i-c_i)z^2|\le2U^2z^3$, $|u_i-z|\le2Uz^2$, and $u_i\le2z$. In the product, each pair contributes at most $8U^2z^4$ in error, each triple at most $14Uz^4$, and the quadruple at most $16z^4$. Summing proves the bound.

The sign comes from the spread of the four primes. With $d_i=c_i-b_i$,
\[
 V=4C-B^2=\sum_{i<j}(d_i-d_j)^2-20-4\#\{i:a_i=2\}.
\]
The sum of squares is at least $2(d_4-d_1)^2$, by grouping each interior point with the two endpoints. Since $H\ge6$ and $d_4-d_1\ge H-1$, this gives $U^2/4\le V\le6U^2$. [Kernel-checked identity and lower bound](CloseSpreadVariance.lean)

Now put $A=4P-B$, $E=AJ-16$. We have $|B|\le10U$, $|C|\le20U^2$. The expansion gives $|E-V/P^2|\le840U^3/P^3$ since $|4P-B|\le5P$. Thus $U^2/(8P^2)\le E\le9U^2/P^2$. Also $J\ge4/(P+H)\ge2/P$, so $0<DE<J$. The integer $G=kE=A(S-k)-16k$ satisfies $0<DG<S-k$. The exact identity
\[
 16e=[32m-D(16+A)](S-k)+DG
\]
forces the integral bracket to be nonnegative, because $e>0$. Consequently $16e\ge DkE\ge D U^2 P^2/8$. [Checked short-residue lemma](ClosePrimeSpread.lean)

## A continuous interval from two high digits

Suppose $D=6$ and the proper-divisor subset sums of $m$ include $[18,T-18]$ for $T=m-6$, with gaps of at most two between consecutive attainable sums. Abundance requires $3/m<\sum 1/p_i\le4/P$, hence $m>3P/4$. The following interval construction requires only $P\ge10000(H+1)$. Put $W=T-36$ and
\[
 J_0=\left\lceil\frac{\max(0,P-W-1)}{H}\right\rceil,\qquad
 R=18(1+2P+H)+PJ_0.
\]
Use disjoint proper-core divisor layers at scales $1,P,P+H$. With the digits translated by 18 each, these realize $u+Pv+(P+H)w$ for $0\le u,v,w\le W$. At a fixed total $t=v+w\le W$, the interval is $[Pt,(P+H)t+W]$ because $H\le W+1$. Rows touch from $J_0$ onward. Reflection gives the upper half. Upon restoring the translations, every integer from $R$ to $T(1+2P+H)-R$ is attained. Indeed $J_0\le P/24+8<W$ and $R\le P^2/24+45P\le P^2/16$. [Checked two-digit interval lemma](CloseDigitLayers.lean)

For every divisor scale $t\mid k$, use only the proper core divisors multiplied by $t$. All these weights are proper divisors of $mk$ and are distinct by coprimality. Adding a layer preserves radius $R$ whenever the current interval length is at least $2t$: its translations by attainable scaled digits then touch, since successive digits differ by at most two. The initial interval length exceeds $2(P+H)$, so attach the other two individual prime scales. Add all remaining scales in increasing order.

For each remaining scale $t$ there are three distinct smaller scales, each at least $tP/(P+H)^2$. If $t$ contains three distinct primes, delete one of each in turn. Otherwise remove any two prime factors with multiplicity, then multiply this smaller scale by either of two absent primes or by one of the removed primes. These three scales divide $k$ and are strictly smaller than $t$. All have already been processed. Since $t\ge P^2$, the length available before attaching its layer is at least
\[
 3TtP/(P+H)^2-2R+1> (11/5-1/8)t>2t .
\]
Here $T>3P/4-6$ and $P\ge70000$. This argument handles repeated prime powers without truncating exponent layers. The final interval is $[R,T S-R]$. Its upper endpoint is at least $e$ since $TS-e=m(2k-S)>mk/2>R$, using $S/k<(P/(P-1))^4<3/2$.

It already follows, for every core with the stated deficit and digit conditions, that $P\ge\max(10000U,60U^2)$ excludes weirdness: the lower bound on $e$ exceeds $R$. Complementing an excess representation among the proper divisors represents $mk$. Primitivity has not been used.

## Extending the diameter to a fixed fraction of P

For the covered 105 prefix, a first prime within the coverage width can be appended and the remaining three primes are settled by the earlier theorem. For a nonempty still-deficient covered prefix at its first failed width, $P>T(m)-35$, $m\le3(T(m)-35)/2$, and $6\mid D$. Abundance gives $DP<8m$, hence $D<12$, forcing $D=6$. The empty prefix 105 is handled separately below. A nondeficient covered prefix is already pseudoperfect. [Prefix and width hypotheses](anchor105_three_gaps.md)

The stronger fringe information now matters. The proper digits miss at most $2,14,17$ and their reflections in $T$. Since $m\equiv3\pmod{12}$ and $e\equiv6\pmod{12}$, every positive such $e<2m$ is already attained by full core divisors. Indeed neither the lower holes nor their reflections have residues 6 or 3 modulo 12, and the gap from $m-5$ through $m-1$ has neither a residue 6 nor an endpoint needed for this claim. The full digit set contains $[18,m-24]$ and $[m+18,2m-24]$. [Known fringe facts](anchor105_four_fringe.md)

We now prove the larger interval $Q=P+H\le5P/4$. For $P\ge410000$ and $H\le40$, both spread hypotheses hold. For $P\ge410000$ and $H>40$, make the following improvements to the digit argument. The reciprocal bound retains the last prime and gives $m>3PQ/(3Q+P)$. We still have $H\le W+1$, and
\[
 R\le P^2/164+43P\le P^2/150 .
\]
This follows from $J_0\le1+(P/4+41)/H$, $H\ge41$ and $Q\le5P/4$. The initial interval can attach both other single primes. For every subsequent scale $t$ there are actually **four** earlier scales at least $tP/Q^2$. With four distinct factors delete one each. With exactly three, keep the three single deletions and add a fourth by deleting two distinct primes and attaching the absent prime. With exactly two delete one each, and with exactly one delete two copies, then in either case attach each of the four primes in turn. All constructed scales divide $k$, are distinct, and are smaller than $t$ since $Q<P^2$. The available width coefficient now satisfies
\[
 4TP/Q^2 > 12P^2/[Q(3Q+P)]-24/P\ge192/95-24/P>2+1/75.
\]
Since $2R\le t/75$, this again attaches every layer and bounds a missing actual excess by $e<R$.

If $2m\le e<R$, put $c=18+(Q-p_2)+(p_3-p_2)$ and $t=\lfloor(e-c)/p_2\rfloor$. Both $c+p_2$ and the later residual upper endpoint are at most $18+p_3+H<2m-24$. For $H\le P/5$ this follows from $p_3+H\le1.4P$ and $2m>1.5P$. Otherwise $2m>36P/23$ and $p_3+H\le1.5P$. Thus $1\le t<T$. If $t-1$ is attainable, put that digit on $p_2$ and 1 on either endpoint. If it is missing, $t\ge3$ and $t-2$ is attainable since the proper digits have maximum gap two. Put $t-2$ on $p_2$, one on $p_3$ and one on either endpoint. The remainders are at least 18 by the choice of $c$ and less than $18+p_3+H$. They differ by exactly $H>40$. The only possible missing band between $18$ and $2m-24$ is $[m-23,m+17]$, of diameter 40. One remainder is therefore attained, giving a representation.

For $P<410000$ at the first width failure, the nonempty deficient prefix has $D=6$ as above and $m<P+41$. Writing $m=105u$ gives $35u-32\sigma(u)=1$. A fresh elementary divisor-sum sieve through $\lfloor410040/105\rfloor$ gives only $m=1155$. Then $1115\le P<1540$ and the other three primes must lie in $(P,5P/4]$. The [finite checker](close_four_small.py) traverses every support and all positive exponent boxes. At a nondeficient minimum it certifies perfection or an actual subset representing the excess. Multiplying a pseudoperfect integer by any positive factor preserves pseudoperfectness, so all larger vectors in that box are settled. A box whose saturated index is at most two is deficient while any exponent is free, and fixed points are tested directly. The remaining boxes split an exponent at the smallest next power, with termination as in the three-tail analysis. For the empty prefix 105, a failed first width would need $31\le P<47$ by abundance. None of these prime intervals $[P,5P/4]$ contains four primes.

At the original five-quarter cutoff the primary checker visited 805,881 supports and 834,121 boxes, certifying 494,004 nondeficient minima with zero unresolved. An independent calculation restricted to 488,131 saturated-abundant supports gave the same 494,004 covered corners, 8,247 deficient leaves and 14,120 exponent splits. Its uniform radius was below 200,000, whereas the least positive excess at a covered corner was 49,015,554.

**Extended range.** The [endpoint and predecessor proof](far_low_digits.md) extends this conclusion to $Q\le3P/2$. The separate finite replay with `python3 close_four_small.py --wider` covered 5,418,593 supports and 5,525,855 exponent boxes in the added band, with 1,980,635 nondeficient minima and zero unresolved. For the complementary range, the [four-tail case split](four_tail_cases.md) uses the third prime and a different expansion about the two scales $m$ and $2m$.
