# A primitive abundant multiple of the deficiency-six core 15

The odd core \(m=15\) has \(2m-\sigma(m)=6\). At shift \(s=12\) the affine gap rule permits only \(25,29,31,35\) as tail primes at most \(2m+s=42\). Take the squarefree tail

\[
k=29\cdot31\cdot43\cdot47\cdot53\cdot59\cdot67\cdot71\cdot73\cdot79\cdot83\cdot89.
\]

The number \(n=15k=17270159454269250135735\) is primitive abundant. The checker verifies that deleting each prime makes it deficient, which suffices since the abundancy index is monotone under divisibility. It also verifies \(\gcd(k,\sigma(k))=1\). The only divisors of \(n\) at most 42 are \(1,3,5,15,29,31\). No sum of the first four reaches 42. Taking one of 29 and 31 leaves 13 or 11, and taking both exceeds 42. Thus 42 is a genuine hole in the divisor sums.

The actual excess is \(6360532292127568530\). It equals the sum of these ten distinct proper divisors, so their complement among the proper divisors represents \(n\).

```text
6259572111007339665  100180168653057585  778904285015055  1104828773071
3349376605  3954701  51465  335  5  43
```

[Exact arithmetic checker](fifteen_candidate.py) · [Affine gap rule](affine_gap_witness.md)

## Proper-divisor coverage for extensions of the anchor

Let \(f=15\cdot29\cdot31\cdot43=579855\), \(W=\sigma(f)-f=433905\) and \(L=116\). The proper-divisor subset sums of \(f\) cover \([L,W-L]=[116,433789]\), and their maximum difference between consecutive attained sums is six. To verify this, start with the proper divisors at most 200, whose sum is 736. The bitset verifies \([116,620]\) and a maximum gap of six. Then adjoin each remaining proper divisor \(d\) in increasing order. At each step the checker verifies \(d\le T-2L+1\), where \(T\) is the current total. This makes \([L,T-L]\) and its translate by \(d\) overlap or touch, giving \([L,T+d-L]\). The low fringe of the original sums is retained and the new set is symmetric about half its total, so no larger gap can occur at either end. The gap from 9 to 15 persists because the divisors below 15 sum to 9. The same bitset verifies every positive value below 116 congruent to 6 modulo 12 except 42.

Suppose \(n\) is odd and the exact exponents at all five primes of \(f\) are odd. Write them as \(2b_p+1\), put \(B=\prod_{p\mid f}\sum_{j=0}^{b_p}p^{2j}\), and write the portion coprime to \(f\) as \(u=\prod_i q_i^{a_i}\), with the \(q_i\) increasing. Let \(u_{i-1}=\prod_{j<i}q_j^{a_j}\). If each fresh prime satisfies

\[
6q_i\le W B\sigma(u_{i-1})-231,
\]

then the proper-divisor subset sums of \(n\) cover \([116,\sigma(n)-n-116]\). With the anchor exponents all one, the first fresh prime can be as large as 72,279. The inequality places no bound on the exponent of any fresh prime or on the number of these primes.

To see this, start with the proper-divisor subset sums of \(f\). If the current divisor set has total \(T\), a central interval \([L,T-L]\), and maximum gap six, place a copy at each scale \(r^j\) for \(0\le j\le a\), where \(6r\le T-2L+1\) and the copies use disjoint divisors. On adding the copy at scale \(r^j\), the attained translated intervals have starts spaced by at most \(6r^j\). The preceding copies have total \(T\sum_{k=0}^{j-1}r^k\), so their central interval has length at least \(r^{j-1}(T-2L+1)\ge6r^j\). The intervals therefore fill the new central interval and preserve the bound of six on gaps. Use the radices \(p^2\) for the five anchor primes first. They all satisfy the initial bound, and valuations modulo two make the copies disjoint. Then use \(q_i\) as the radices for the fresh primes. This gives a central interval of length \(WB\sigma(u)-231\).

All divisors of \(n\) decompose uniquely into an anchor divisor times a scale formed from these radices. The omitted weights are the full anchor \(f\) times these scales. The largest scale is \(n/f\). Every other scale is at most \(n/(7f)\), since the fresh primes are at least 7 and the anchor radices are at least 9. Their omitted weights are at most \(n/7\). The central interval already has length

\[
WB\sigma(u)-231\ge (W-231)n/f > n/7.
\]

Each omitted proper divisor can therefore be adjoined, extending the interval to the stated endpoint.

Every abundant \(n\) under these conditions is pseudoperfect. Its excess \(e\) is congruent to 6 modulo 12 because \(3\mid n\), \(n\) is odd, and the odd exponents at 3 and 5 force \(12\mid\sigma(n)\). Its excess is at most \(\sigma(n)-n-116\) because \(n\ge f\). The low residues are already covered by the anchor except 42. The odd exponent at 29 forces \(5\mid\sigma(n)\), and \(5\mid n\), which rules out \(e=42\). This last modular restriction applies even when the growth condition fails. More generally, if \(e=42\) and \(5\mid n\), every prime congruent to \(-1\) modulo 5 must have even exponent. If \(7\nmid n\), the same rule applies to primes congruent to \(-1\) modulo 7, since \(\sigma(n)\equiv 2n\not\equiv0\pmod7\).

## Exact excess 42 and unbounded support exclusions

For the affine aperture \(s=12\), write \(n=15k\) with \(k\) coprime to 15 and supported on \(29,31\) and primes above 42. Its excess equals 42 exactly when \(4\sigma(k)-5k=7\). The equation implies \(\gcd(\sigma(k),35k)=1\). For \(5\), a vanishing divisor sum would give \(0\equiv7\pmod5\). For \(7\), the equation gives \(4\sigma(k)\equiv5k\not\equiv0\pmod7\). For each prime divisor of \(k\), the right side of \(4\sigma(k)=5k+7\) is nonzero modulo that prime. Consequently each local value \(\sigma(p^a)\) must be coprime to 35 and to every supported prime. For a forbidden prime \(\ell\ne p\), this rules out \(\ell\mid a+1\) when \(p\equiv1\pmod\ell\), and \(\operatorname{ord}_\ell(p)\mid a+1\) otherwise. These rules follow by reducing the finite geometric sum modulo \(\ell\).

The first twelve eligible primes at shifts \(s\ge24\) are bounded below term by term by the first twelve primes starting at 37. Even the saturated abundancy index there is below two. At \(s=12\) the first eleven eligible primes likewise fail. For twelve primes, a support enumeration using exact saturated bounds yields 1,097 supports, all containing 29 and 31. A separate traversal using trial primality and skipping local forbidden exponents above found 212 supports whose least admissible exponents already exceed the target, and visited 63,323 boxes on the remaining supports. Of those boxes, 16,921 have saturated index at most two and 15,183 reach or pass zero excess at their lower endpoint. None attains 42. A branch at a nonnegative endpoint need only check that endpoint: raising the exponent of \(p\) sends \(\Delta=4\sigma(k)-5k\) to \(p\Delta+4\sigma(k/p^a)\), whose added term is already above seven. [Twelve-prime checker](fifteen_twelve.py)

An overshooting subpattern excludes arbitrary extensions. Given a set \(R\) that must occur in the tail, take the least positive exponent for each \(p\in R\) with \(\sigma(p^a)\) coprime to \(35\prod_{r\in R}r\). Any interval of exponents lower than this minimum is forbidden even when the full support is larger. For example, take

\[
R=(29,31,43,47,53,59,61,67,71,73,79,83).
\]

The minima are \((4,1,1,1,1,2,2,1,1,1,4,2)\) and their product already gives \(\Delta=104003651747468299052214257877870929>7\). Each further exponent increment increases \(\Delta\), and adjoining a fresh prime \(q\) sends \(\Delta\) to \(q\Delta+4\sigma(k)\). Thus no support containing this pattern supplies exact excess 42.

A different exclusion uses just the residues and the presence of four primes. The exact equation forces \(k\equiv1\pmod3\) and \(3\mid\sigma(k)\). Otherwise \(k\equiv-1\pmod3\), which requires an odd exponent at some prime \(p\equiv-1\pmod3\) and hence \(3\mid\sigma(k)\), contradicting \(4\sigma(k)\equiv5k+7\pmod3\). Also, if any exponent is odd, \(\sigma(k)\) is even, so \(k\equiv5\pmod8\). Thus if every prime whose exponent can be odd lies in a subgroup of \((\mathbb Z/8\mathbb Z)^\times\) omitting 5, all exponents must be even. This makes every local sum with \(p\equiv-1\pmod3\) congruent to 1 modulo 3. Every local sum with \(p\equiv1\pmod3\) can be divisible by 3 only at an exponent congruent to 2 modulo 3. If each such \(p\) has \(p^2+p+1\) divisible by 7 or another supported prime, the exponent is forbidden, giving a contradiction.

For an explicit family, require \(29,31,83,331\) in the tail and restrict all other tail primes to 17 or 23 modulo 24. The exponents at 29 and 83 are even because \(5\mid30\) and \(7\mid84\), and the exponent at 331 is even because \(83\mid332\). All primes that can still have odd exponent are 1 or 7 modulo 8. The only primes congruent to 1 modulo 3 are 31 and 331. Their quadratic divisor sums are divisible by 331 and 7 respectively. The contradiction applies for any number of the remaining primes and all their exponents. [Arithmetic checks](fifteen_candidate.py)

## A candidate beyond the odd-valuation exclusion

Change the exponent at 29 to two. Begin with primes $31,43,47,53,71,73,101,103,107,113,127,131,137,191,2237$ to exponent one in the tail, besides $29^2$. Add 1058983 and 8638934917, each to exponent one. The result $n=15k$ is primitive abundant, with the same genuine hole 42 and $\gcd(35k,\sigma(k))=1$. Its actual excess even agrees with 42 modulo 13,169,520. To design the last prime, write $K$ for its preceding cofactor in $k$, $S=\sigma(K)$ and $D=5K-4S>0$. At exponent one $4\sigma(Kq)-5Kq=4S-Dq$. Solving the linear congruence for $q$ modulo $8\cdot9\cdot5\cdot7\cdot13\cdot67$ preserves the desired residue of the excess. Exact equality would prescribe a single rational $q$.

The [replayable certificate](fifteen_even_anchor.py) checks primality, every maximal proper divisor, the missing sum, the modulus, and an 18-divisor representation of the actual excess. In particular the earlier odd-valuation rule and the added congruences can all fail to decide the candidate. The central interval still contains its actual excess. This leaves an exact arithmetic question for even valuations at 29: whether a deficient prefix can realize the required last-prime equation as an integer prime before the excess enters the covered interval.
