# Four tail primes between $5P/4$ and $3P/2$

Let $m\ge1155$ be a deficient covered 105 prefix with deficiency six. Every abundant completion by four distinct fresh prime powers is pseudoperfect in the failed-width range $P>m-41$ when the smallest and largest tail primes $P,Q$ satisfy
\[
\frac54P<Q\le\frac32P.
\]
The low-fringe argument uses only two prime layers, so it also applies if a suitable interior prime is available and the largest prime exceeds $3P/2$. [Prefix and width hypotheses](anchor105_three_gaps.md) · [Exact core fringe](anchor105_four_fringe.md)

## Low fringe with a selected prime layer

Suppose the tail includes two distinct fresh primes $P<L$, with $H=L-P$, and
\[
L+17\le2m-24,\qquad H>40,\qquad m-H\ge41,\qquad
P-H\ge41,\qquad m-(P-H)\ge41.
\]
Then every integer target $2m\le e\le P(m-23)+17$ is attained. The conditions concern $L$ alone, regardless of any larger tail primes.

Write $T=m-6$. The exact proper core digit set is
\[
\mathcal D=[0,T]\setminus(\mathcal H\cup(T-\mathcal H)),\qquad \mathcal H\subseteq\{2,14,17\}.
\]
The full core digits are $\mathcal A=\mathcal D\cup(m+\mathcal D)$. In particular they include $[18,m-24]$ and $[m+18,2m-24]$. Inside $[18,2m-24]$, all possible failures are in $[m-23,m+17]$, a band of diameter 40. In $[0,m-24]$ the only possible failures are $2,14,17$. The preceding two digits are attained for each of these three values. All scaled full core divisors at $1,P,L$ are proper and those layers are disjoint by freshness, so any identity $e=u+Pv+Lw$ with $u,v,w\in\mathcal A$ is a legitimate representation.

For $2m\le e\le P(m-23)+17$, put $t=\lfloor(e-18)/P\rfloor$ and $r=e-Pt$. Thus $1\le t\le m-24$ and $18\le r\le P+17$. Allocating one unit of a total digit to $L$ in place of $P$ reduces the unit-layer residual by $H$.

- If $t\in\mathcal A$ and $r\in\mathcal A$, use $Pt+r$. If $r\notin\mathcal A$, then $m-23\le r\le m+17$. When $t-1\in\mathcal A$, use $P(t-1)+L+(r-H)$, with $18\le r-H\le m-24$. When $t-1\notin\mathcal A$, its predecessor $t-2$ is attained. Use $P(t-2)+L+(r+P-H)$, with $m+18\le r+P-H\le2m-24$.
- If $t\notin\mathcal A$, then $t-1,t-2\in\mathcal A$. For $r\ge H+18$, use $P(t-1)+L+(r-H)$, with $18\le r-H\le(P-H)+17\le m-24$. For $r<H+18$, try $P(t-1)+(r+P)$ and $P(t-2)+L+(r+P-H)$. Both residuals are between 18 and $L+17\le2m-24$. Their difference is $H>40$, so at least one lies outside the only possible missing band and gives a representation.

For an actual excess of an odd completion, $m\equiv3\pmod{12}$ and $e\equiv6\pmod{12}$. In the first core interval $[0,T]$ neither $\mathcal H$ nor $T-\mathcal H$ contains a residue 6. In the second interval $[m,m+T]$, neither hole set contains a residue 3 after subtracting $m$. The intervening gap $[m-5,m-1]$ contains no residue 6, and the largest residue-6 integer below $2m$ is $2m-12\le m+T$. This covers the remaining positive actual excesses below $2m$ with the unit layer alone.

## Central interval for $5P/4<Q\le3P/2$

Abundance supplies the reciprocal bound $3/m<3/P+1/Q$. Since $Q>5P/4$, it gives $m>15P/19$. The first width failure gives $P\ge m-40\ge1115$. Together with $P/4<H\le P/2$ for $H=Q-P$, these bounds imply all the low-fringe hypotheses with $L=Q$. In particular $2m-Q>3P/38>41$ and $m-(P-H)>3P/76>41$.

For the central interval, use proper core divisors at scales $1,P,Q$. Each digit set contains $[18,T-18]$. Put $W=T-36=m-42$. We have $H\le W+1$ and $P\le W+1+H$ since $m-(P-H)>41$. After translating each digit by 18, the fixed-total rows in the two prime digits touch from total one onward. The two-digit interval lemma with $J=1$ then gives every integer from $R$ through $T(1+P+Q)-R$, where
\[
R=18(1+P+Q)+P\le46P+18.
\]
Its number of entries is $T(1+P+Q)-2R+1\ge1149(1+2P)-92P-35>2Q$. The proper core digits have maximum gap two. Thus when the accumulated interval has at least $2t$ entries, adjoining the proper-core digit layer at scale $t$ extends the upper endpoint by $Tt$ and preserves the lower endpoint $R$. Attach the other two single-prime layers this way, then attach all remaining scales in increasing order. [Two-digit interval lemma](CloseDigitLayers.lean)

Write $k$ for the full tail and $t$ for any remaining scale. In particular $t\ge P^2$. The earlier scales dividing $k$ have sum at least $4t/Q$. This follows directly from the allowed prime exponents.

- If some $q>P$ divides $t$ and the exponent of $P$ in $t$ is less than in $k$, replace one $q$ by $P$. This yields a smaller scale at least $Pt/Q\ge4t/Q$.
- If $t$ is a pure power of $P$, remove two copies of $P$ and append each of the four primes. These four smaller scales are each at least $t/P\ge t/Q$.
- If $t$ contains just $P$ and one other prime $q$, remove one copy of each and append each of the four primes. All four scales are smaller than $t$ since $Q<P^2$, and each is at least $t/Q$.
- If $t$ contains $P$ and two other primes, use the three single deletions. Obtain a fourth smaller scale by removing $P$ and one other present prime and appending the absent prime. This scale is distinct from the single deletions and is at least $t/Q$.
- If $t$ contains all four primes, use the four single deletions, each at least $t/Q$.

The accumulated interval therefore has at least $4Tt/Q-2R+1$ entries. Since $T=m-6>15P/19-6$, the necessary comparison follows from
\[
\frac{4T}{Q}-2-\frac{2R}{P^2}
>\frac{2}{19}-\frac{108}{P}-\frac{36}{P^2}
\ge\frac{2}{19}-\frac{109}{P}>0
\quad(P\ge1115).
\]
Consequently every layer attaches, giving the interval $[R,T S-R]$ where $S=\sigma(k)$. Its upper endpoint is at least the actual excess $e$, since $TS-e=m(2k-S)>mk/2>R$ by $S/k<(P/(P-1))^4<3/2$. Its lower endpoint overlaps the low fringe since $R\le46P+18<P(m-23)+17$. Every positive actual excess is therefore attained. Removing the selected divisors from all proper divisors gives a representation of the completed integer itself.

## Empty prefix

For the empty prefix $105$, failed seed coverage requires $P\ge31$. Its deficiency is 18, so abundance gives $18P<8\cdot105$ and hence $P<47$. In the band $5P/4<Q\le3P/2$, there are 19 supports to check. Four are already pseudoperfect at the squarefree tail. Fourteen have saturated index below two. The remaining support $(37,43,47,53)$ has a deficient squarefree tail, and each of the four ways to raise a single tail exponent from one to two gives a pseudoperfect number. These checks therefore suffice for every exponent vector, by multiplicative preservation of pseudoperfectness. The finite checker visits 27 boxes with eight nondeficient minima in this empty-prefix branch. [Exact exponent and divisor-sum checks](close_four_small.py)

The generic low-target digit construction is [checked by the pinned Lean kernel](FarEndpointDigits.lean).
