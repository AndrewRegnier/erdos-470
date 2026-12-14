# Bounding the shared divisor-sum prime independently of multiplicity

Let an odd abundant integer have divisor sum $2^Aq^h$, where $q$ is an odd prime and $h>0$. Then
\[
                         \log q<10^{24}.
\]
Here and throughout this note log denotes the natural logarithm. This is an ordinary proof using two published Diophantine theorems. A local spacing lemma is kernel-checked. For $q>10000$, at least 176 **different** odd primes $\ell\mid q-1$ occur as $\ell=a+1$ at full powers $p^a\parallel n$ with positive even exponent. In the excess-two sector $q\le10000$ is independently excluded. Thus $q>10^{442}$ there, with no assumption on $h$. [Small primes](smooth_divisor_sums.md) · [Arithmetic replay](length_leaders.py) · [Pair replay](local_fifth_cost.py)

## One smallest base per length

Write $G_\ell(p)=1+p+\cdots+p^{\ell-1}$. At every positive even exponent, the local length is an odd prime $\ell\mid q-1$ and $G_\ell(p)=q^j$, $j>0$. The order of $p$ modulo $q$ is $\ell$. A base equal to $q$ cannot have even exponent since its local sum is one modulo $q$. Its only possible full power is exponent one with dyadic successor, already counted below. [Exponent classification](prime_oddpart_lengths.md)

Suppose $p<r$ are two prime bases at the same length. Their local costs $j<k$ increase strictly. The $\ell$ roots of $x^\ell=1$ modulo $q^j$ are represented by the distinct integers $1,p,\ldots,p^{\ell-1}$, each smaller than $q^j$. Indeed the residues are distinct modulo $q$, and every root lifts uniquely since $q\nmid\ell$. The prime $r$ represents one such root and equals none of these integers, hence $r>q^j$. Summing over all bases after the smallest, charging each to the exponent at its immediate predecessor, bounds their reciprocal sum by $\sum_{j\ge1}q^{-j}=1/(q-1)$. [Checked spacing theorem](RepunitLengthSpacing.lean)

Let $t$ count the different lengths realized and keep the smallest base at each. The product of the saturated indices at the other even-exponent bases is at most $(1-t/(q-1))^{-1}$, by the product inequality. At the smallest bases use $U(p)=p/(p-1)$, with $U(p)=p^2/(p^2-1)$ for Mersenne bases whose exponent-one factor is included in the baseline. Each $U(p)\le5/4$.

At $q>10000$ the odd exponents consist of exponent-one factors and possible cubic Mersenne factors. The non-Mersenne exponent-one contribution is at most $(1-1/(q-1))^{-1}$, by summing reciprocal successors $2^{-i}q^{-j}$ over $i,j\ge1$. For the Mersenne exponent-one contribution take the exact factors through 8191 and multiply by $65536/65535$: all further successor exponents are at least 17 and $\sum_{i\ge17}2^{-i}=2^{-16}$. A cubic upgrade contributes $1+p^{-2}$, and is impossible for $p\in\{3,7,31,127\}$ since $(p^2+1)/2<10000$. At the remaining Mersenne bases $\sum p^{-2}\le\sum_{i\ge13}4^{1-i}=1/(3\cdot4^{11})$. These bounds permit overcounting.

For $t\ge6$, $q-1$ is divisible by twice the product of the $t$ distinct odd length primes. Hence $1/(q-1)\le1/510510$ and $t/(q-1)\le6/510510$, since each extra prime at least triples the denominator. The product of the preceding allowances is strictly less than the baseline $M=8796093022208/5547005051637$ of the older saturation checker. Consequently any exclusion with $K\ge t$ slots using baseline $M$ and a common-repunit screen below the Nagell–Ljunggren base cutoff applies to these $t$ smallest bases. For $t\le5$ the larger baseline from $q>10000$ still gives an index below two at zero or one retained base. It leaves 100 possible pairs at two or more bases, all included in the older six-slot certificate. [Exact rational comparisons](length_leaders.py)

For $6\le t\le20$, use the twenty-slot replay. Either of the first two bases is below 2123. By Bugeaud–Mihăilescu's Lemma 3, a perfect power $G_\ell(p)=q^j$ with $j\ge2$, $q>10000$ would require $p\ge10^6$. Thus both local sums equal $q$, and the all-length wheel excludes all 445 candidate pairs. This proves $t\ge21$. [Theorem and replay](local_fifth_cost.md)

For $t\le175$ the larger replay uses $M\cdot100000/99949$ and retains 4,798 pairs with largest base 19,759. This is below the same $10^6$ cutoff. The opposite-base congruences leave 3,922 pairs, the targeted prime moduli leave 13, and periods 360 and 1800 leave two and zero. Thus $t\ge176$ and $h\ge176$. Twice the product of the first 176 odd primes exceeds $10^{442}$. The lower bound permits any number of additional bases or local multiplicities. [Proof and replay command](cost_stratified.md)

## Upper bound on the prime

It suffices to assume $X=\log q\ge100$. The upper bound can be proved independently of the common-repunit wheels. For $t\le5$ the 100 saturation pairs already give $r<600<120X$. For $t\ge6$, let $p<r$ be the two smallest of the $t$ retained bases. The index bound gives
\[
 2<M(5/4)\big(r/(r-1)\big)^{t-1},\qquad t\le X/\log3 .
\]
Use $\log(2/(5M/4))\ge1-5M/8>1/115$, $\log(1+1/(r-1))\le1/(r-1)$ and $\log3>1$. In particular $r<120X$.

Write $G_u(p)=q^j$ and $G_v(r)=q^k$. For $j>1$, Bugeaud–Mignotte–Roy, Theorem 2, gives $j=\mathrm{ord}_p(q)$, so $j\le p-1$; the bound also holds for $j=1$. Likewise $k\le r-1$. This published theorem covers composite exponents. Also $u,v\le1+rX$ by the last summand of each geometric series. [Bugeaud, Mignotte and Roy, pp. 258, 266](https://doi.org/10.2140/pjm.2000.193.257)

Consider the positive rational
\[
 R=\frac{p^{uk}(r-1)^j}{r^{vj}(p-1)^k}
   =\frac{(1+1/((p-1)q^j))^k}{(1+1/((r-1)q^k))^j}.
\]
Its $r$-adic valuation is $-vj$, so $R\ne1$. The second expression gives $|\log R|\le2r/q<1$, whence $|R-1|\le4r/q$. The four rational bases in the first expression have logarithmic heights at most $L=\log(120X)$. The maximum absolute coefficient is at most $B=2r^2X$, with $\log B\le4L$.

The rational, real case of Matveev's lower bound, in the form of Bugeaud–Mignotte–Siksek, Theorem 9.4, for a nonzero product minus one yields
\[
 -\log|R-1| < 1.4\cdot30^7\cdot4^{4.5}(1+\log B)L^4 .
\]
Combining both inequalities gives $X<10^{14}L^5$. For $X\ge10^{24}$ the function $X/(\log(120X))^5$ is increasing, and already at $10^{24}$ we have $\log(120X)<61$ and $10^{14}\,61^5<10^{24}$. This proves the upper bound. [Theorem 9.4, p. 989](https://doi.org/10.4007/annals.2006.163.969) · [Matveev's original bound](https://doi.org/10.1070/IM2000v064n06ABEH000314)

## What can still vary

Even the higher-power part belongs to an effectively computable finite set independent of $h$. For each of the finitely many $q$ and each prime $\ell\mid q-1$, split $j=3b+i$ with $0\le i<3$. The polynomial $G_\ell(x)$ has degree at least two and simple complex roots. Apply Bérczes–Evertse–Győry, Theorem 2.1, to $G_\ell(x)=q^iY^3$ over the integers with $Y=q^b$. For cubic Mersenne exponents use $x^2+1=2q^iY^3$. Both bound the possible positive integer $x$ effectively. This bounds every full prime power of exponent at least two and hence their product. Exponent-one primes with successor $2^i q^j$ can still vary ($i\ge1,j\ge0$). Neither $h$ nor the product of those exponent-one primes has been bounded here. [Superelliptic bound](https://doi.org/10.5486/pmd.2013.5748)

Bounding the spread of the exponent-one successor pairs $(a,b)$ gives [finiteness even for lines of varying slope](successor_strips.md).
