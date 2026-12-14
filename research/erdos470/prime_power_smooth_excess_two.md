# Restrictions on the odd part of n+1 for excess two

Let \(n\) be odd and suppose \(\sigma(n)=2(n+1)\). The odd part of \(n+1\) has at least three prime factors counted with multiplicity. It also cannot be a positive power of a Fermat prime. The argument allows all exponents in the prime factorization of \(n\). The case of two distinct odd prime factors uses the exact arithmetic checker linked below.

## Prime powers with a power-of-two divisor sum

For an odd prime \(p\), write \(G_t(p)=1+p+\cdots+p^{t-1}\), so \(G_t(p)=\sigma(p^{t-1})\). If \(t\) has an odd prime factor \(L\), then \(G_L(p)>1\) is odd and divides \(G_t(p)\). If \(4\mid t\), then \(p^2+1\) divides \(G_t(p)\) and has odd part greater than one. Hence a positive exact exponent with power-of-two divisor sum must equal one, and its prime must have the form \(2^k-1\).

For any collection of such primes, the product of their exponent-one abundancy factors is at most

\[
 M=\frac43\frac87\frac{32}{31}\frac{64}{63}
  =\frac{65536}{41013}<\frac85.
\]

The primes with successor at most 64 are 3, 7 and 31. For the successors beyond 64, the sum of their reciprocals is at most \(\sum_{k\ge7}2^{-k}=1/64\). The product bound follows from \(\prod_i(1-x_i)\ge1-\sum_i x_i\) for \(0\le x_i\le1\), applied to the reciprocal of the abundancy product. The factor \(4/3\) can be dropped if 3 is unavailable.

If the odd part of \(n+1\) is one, the bound \(M<2\) suffices. If it is an odd prime, at most one exact prime power of \(n\) has divisor sum with odd part greater than one. If its prime is at least five, its abundancy factor is bounded by \(5/4\), and \((5/4)M<2\). If its prime is three, the bound is \((3/2)(3/4)M<2\).

## When the only odd prime factor of n+1 is Fermat

Suppose \(n+1=2^A q^B\), where \(q\) is odd, \(q-1\) is a power of two and \(B\ge1\). If \(L\) is an odd prime divisor of \(t=a+1\) for an exact power \(p^a\mid n\), then \(G_L(p)\) must be a positive power of \(q\). In particular \(p^L\equiv1\pmod q\). Since the order of \(p\) modulo \(q\) also divides the power of two \(q-1\), it equals one. Now \(G_L(p)\equiv L\pmod q\), so \(L=q\). Writing \(p=1+qz\) and expanding each term modulo \(q^2\) yields

\[
 G_q(p)\equiv q+qz\frac{q(q-1)}{2}\equiv q\pmod{q^2}.
\]

This forces \(G_q(p)=q\), whereas the sum of its \(q\) positive terms exceeds \(q\). Thus \(t\) is a power of two. The factorization of \(G_{2^k}(p)\) is \(\prod_{j=0}^{k-1}(p^{2^j}+1)\). The odd parts of its factors are pairwise coprime, since a factor at a later index is two modulo a factor at an earlier index. Each factor with \(j\ge1\) has odd part greater than one. Consequently \(a\) is either one or three, and in the latter case \(p+1\) must be a power of two. For \(q=3\), exponent three is impossible because \(3\nmid p^2+1\).

Replace every exponent with one to bound the product in two steps. The ratio required to restore an exponent from one to three is \(1+p^{-2}\). For the allowed primes \(p=2^k-1\) the product of these ratios is at most

\[
 U=\frac{10}{9}\frac{50}{49}\frac{192}{191}
  =\frac{32000}{28077}<\frac{57}{50}.
\]

Here \(k=2,3\) give the first two factors, \(k=1,4\) give no prime, and the sum of \(p^{-2}\) for \(k\ge5\) is at most \(\sum_{k\ge5}4^{1-k}=1/192\). Use \(1+x\le1/(1-x)\) and the same product inequality for these remaining factors.

An exponent-one prime has successor \(2^i q^j\) with \(i\ge1\), \(j\ge0\). For \(q\ge17\), the successors with \(j=0\) contribute at most \(M\), and the reciprocal sum of all successors with \(j\ge1\) is at most

\[
 \sum_{i\ge1}\sum_{j\ge1}2^{-i}q^{-j}=\frac1{q-1}\le\frac1{16}.
\]

The exponent-one bound is therefore \(16M/15\), and \((16M/15)U<2\). The only primes below 17 with \(q-1\) a power of two are 3 and 5. For those, the table gives the list of eligible primes \(p\) with \(p+1\) at most the cutoff. A prime dividing \(n\) cannot equal \(q\) because \(q\mid n+1\). The reciprocal tail bound is \(q/(q-1)\) minus the sum of \(1/v\) over **all** successors \(v=2^i q^j\) at most the cutoff, including those with \(v-1\) composite.

| \(q\) | Cutoff | Eligible primes | Reciprocal tail bound | Exponent-one index bound |
| -- | -- | -- | -- | -- |
| 3 | 100 | 5, 7, 11, 17, 23, 31, 47, 53, 71 | \(133/1728\) | \(<2\) |
| 5 | 200 | 3, 7, 19, 31, 79, 127, 199 | \(93/3200\) | \(<7/4\) |

The last column multiplies the factors \((p+1)/p\) in the row and divides by one minus its tail bound. The first row requires no exponent upgrades. For the second, \((7/4)U<(7/4)(57/50)<2\). Every case contradicts \(\sigma(n)/n=2+2/n\).

## When the odd part of n+1 is the square of a prime

Suppose \(n+1=2^A q^2\). If there is only one exact prime power whose divisor sum has odd part greater than one, the same bound as for odd part \(q\) applies. Otherwise there are two such prime powers and the divisor sum of each has odd part exactly \(q\).

For either of these exponents \(a\), if \(a\) is odd and an odd prime \(L\) divides \(a+1\), then \(G_{2L}(p)=G_L(p)(p^L+1)\) divides \(G_{a+1}(p)\). Both \(G_L(p)\) and \((p^L+1)/(p+1)\) are odd integers greater than one. This would give at least two odd prime factors with multiplicity. Hence an odd exponent has \(a+1\) a power of two. As above, its only possibilities are \(a=1\) with \(p+1=2^i q\) for some \(i\ge1\), and \(a=3\) with \(p+1\) a power of two and \((p^2+1)/2=q\). For an even exponent the entire divisor sum is \(q\).

Taking the Mersenne successor cutoff to be 8192 improves the bound \(M\) to

\[
 M_1=\frac{8192}{8191}\prod_{p\in\{3,7,31,127,8191\}}\frac{p+1}{p}
    =\frac{8796093022208}{5547005051637}.
\]

The extra factor accounts for the reciprocal tail \(\sum_{k\ge14}2^{-k}=1/8192\). For a contribution at base three or seven, replace its exponent-one factor in this bound by at most \(3/2\) or \(7/6\), giving ratios \(9/8\) and \(49/48\). Any base at least eleven contributes a ratio at most \(11/10\). Thus if neither of the two bases is five, \(M_1(9/8)(11/10)<2\) rules out abundance. The same bound applies when both bases are at least eleven since \(11/10<9/8\).

If one base is five, exponent one would force \(q=3\), already excluded, and exponent three would require 6 to be a power of two. Its exponent \(a\) is therefore even and \(q=G_{a+1}(5)\). If the second exponent is one, the second base is at least \(2q-1\). When \(a=2\), the index is at most \(M_1(31/25)(62/61)<2\). When \(a\ge4\), we have \(q\ge781\), giving the bound \(M_1(5/4)(1562/1561)<2\). If the second exponent is three, its base \(p\) is Mersenne and \((p^2+1)/2=q\ge31\), so \(p\ge31\). The bound is then \(M_1(5/4)(1+31^{-2})<2\).

It remains to consider a second even exponent \(b\) at base \(r\ne5\). For \(a=2\), the required divisor sum \(q=31\) cannot equal \(G_{b+1}(r)\). At base three, \(b=2\) gives 13 and \(b\ge4\) gives at least 121. All bases at least seven give at least 57. Now assume \(a\ge4\), and let \(K\) be the sum of the exponents \(k\) of the Mersenne successors \(2^k\) of the other primes in \(n\). The two even exponents contribute no factor of two to \(\sigma(n)\), so

\[
 n+1=2^{K-1}q^2.
\]

For every Mersenne prime \(m=2^k-1\) dividing \(n\), this identity gives \(q^2\equiv 2^j\pmod m\) for some \(0\le j<k\), because \(2^k\equiv1\pmod m\). If \(q^2<m\), equality of the residues gives \(q^2=2^j\), which is impossible. Thus \(m\le q^2<2^{6a}\), where the last inequality uses \(q<(5/4)5^a<8^a\). It follows that \(k\le6a\), and distinctness gives \(K\le18a^2+3a\).

On the other hand, \(4q=5^{a+1}-1\). Reducing \(2^{K-1}q^2=n+1\) modulo \(5^a\) gives \(2^{K-1}\equiv16\pmod{5^a}\). The order of 2 modulo \(5^a\) is \(4\cdot5^{a-1}\), since its order modulo 5 is four and \(v_5(2^4-1)=1\). Thus \(4\cdot5^{a-1}\mid K-5\). For \(a\ge4\), \(18a^2+3a+5<4\cdot5^{a-1}\), so \(K=5\). Writing \(n=L5^a r^b\) with \(L\) the Mersenne product, the identity \(n+1=16q^2=(5^{a+1}-1)^2\) now gives \(Lr^b=25\cdot5^a-10\). The right side is divisible by five and the left side is coprime to five, a contradiction.

## When the odd part of n+1 is a product of two distinct primes

The one-exception bound still applies if only one exact prime power has divisor sum with odd part greater than one. For two exceptions, their divisor sums each have prime odd part. The exponent classification above therefore still applies. The same bound \(M_1(9/8)(11/10)<2\) shows that one base must be five. If five has exponent one, the divisor sum is six and three is unavailable as a divisor of \(n\). The index bound becomes \(M_1(3/4)(6/5)(7/6)<2\), using that the other base is at least seven. The exponent at five is thus even. If the other base \(r\) is at least 127, the index bound is \(M_1(5/4)(127/126)<2\). If the exponent at \(r\) is three, then \(r\) is Mersenne and \((r^2+1)/2\) is prime. The cases \(r=3\) and \(r=7\) are impossible because this odd part would be five or 25 respectively. The remaining Mersenne primes have \(r\ge31\), giving the bound \(M_1(5/4)(1+31^{-2})<2\).

The checker [prime_power_smooth_excess_two.py](prime_power_smooth_excess_two.py) handles \(n=5^a r^bL\) for odd primes \(r<127\), where \(a\) is even, \(b\) is one or even, and \(L\) is a product of distinct Mersenne primes other than \(r\). At any even exponent it considers 2 and 4 individually if their divisor sum is prime, and all exponents at least 6 in one interval. It includes exponent one at \(r\) if \(r+1\) has prime odd part.

If either exponent is unbounded, the checker considers every subset of the eligible Mersenne primes with successors at most \(2^{19}\). For each subset, it computes the minimum integer \(n_{\min}\) by using the lowest exponent in each interval and omitting all larger Mersenne primes. Monotonicity gives a lower bound on the abundancy index from the same choices. An upper bound replaces any unbounded prime-power factor by \(p/(p-1)\) and multiplies by \(1/(1-2^{-19})\) to cover all larger Mersenne primes. Every one of the 7,936 boxes has upper bound at most 2 or lower bound greater than \(2+2/n_{\min}\).

For fixed exponents let \(W\) be the odd part of \(\sigma(5^a r^b)\). It is also the odd part of \(n+1\) if the equation holds. Every Mersenne divisor \(p=2^k-1\) of \(n\) then satisfies \(W\equiv 2^j\pmod p\) for some \(0\le j<k\). As in the previous argument, \(p\le W\), and also \(W^k\equiv1\pmod p\). Here \(W<2^{33}\) for all 26 fixed exponent pairs, so the checker can exhaustively test the resulting 80 subsets by the exact divisor-sum equation.

The all-exponent lower bound on the odd-part factor count has since improved to five, and to seven when there is a single odd prime. [Five factors](excess_two_four_complete.md) · [Prime-power case](pure_prime_frontier.md)
