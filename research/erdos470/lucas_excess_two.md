# A successor lcm bound for squarefree excess two

If an odd squarefree integer \(n\) satisfies \(\sigma(n)=2n+2\), then
\[
\operatorname{lcm}_{p\mid n}(p+1)>10^9.
\]
The bound uses exact integer computations. This excludes a class of potential odd weird numbers, since no subset of distinct odd proper divisors can sum to 2.

## The prime pool

Write \(L=\operatorname{lcm}_{p\mid n}(p+1)\). Each \(p+1\) divides \(\sigma(n)=2(n+1)\). If \(n\) has at least two prime factors, then the 2-adic valuation of \(\sigma(n)\) exceeds that of each \(p+1\), since it is the sum of the valuations of all the even factors \(p+1\). Consequently each \(p+1\) divides \(n+1\), and \(L\mid n+1\). The cases \(n=1\) and \(n\) prime are deficient.

For an even modulus \(L\), let \(P(L)\) consist of the odd primes \(p\) with \(p+1\mid L\) and \(p\nmid L\). Any candidate with this successor lcm has prime support in \(P(L)\), because \(\gcd(n,L)=1\). An upper bound for its abundancy is the product of \(1+1/p\) over the full pool.

## Screening every modulus

The segmented sieve uses integer upper bounds for the logarithm of this product. Work in units of \(10^{-9}\). For each prime \(3\le p\le 10^7\), round \(10^9(1/p-1/(2p^2)+1/(3p^3))\) up and add it to each multiple of \(p+1\) that is coprime to \(p\). The alternating series for \(\log(1+x)\) makes this an upper bound on the contribution. If \(p>10^7\) and \(p+1\mid L\le10^9\), then the cofactor \(L/(p+1)\) is at most \(10^9/10^7\). Thus there are at most that many omitted primes, each contributing at most \(1/(10^7-1)\). Round this total upper bound up in the same units.

The first twelve terms of \(2\sum_{j\ge0}3^{-2j-1}/(2j+1)\) prove \(\log 2>693147180/10^9\). A pool can therefore be discarded when its integer upper bound, including the omitted primes, is at most 693147180. The code caps accumulated sums one unit above the comparison threshold because only threshold exceedance is needed. The sieve leaves 634 even moduli.

## Checking the remaining pools

Factor each surviving modulus by trial division and list its eligible primes. Evaluate the full pool by an exact product comparison. This discards 33 deficient pools. In each of the remaining 601 pools, a prime is mandatory if removing it from the full pool makes the ratio at most 2. Any abundant subset must contain every mandatory prime. Let \(M\) be their product.

For a candidate, \(U=\sigma(n)/2=n+1\) satisfies \(U\equiv1\pmod M\). Every prime factor of \(U\) divides \(L\). The exponent of each \(q\mid L\) lies between the sums of \(v_q(p+1)\) over the mandatory set and the full pool, with one subtracted at \(q=2\). These bounds follow from the product for \(\sigma(n)\) and squarefreeness of \(n\). Also \(\gcd(M,L)=1\), so each prime power under consideration is invertible modulo \(M\).

Split the prime bases into two groups. Store the exact products in the first group keyed by their residue modulo \(M\). For each exponent choice in the second group, invert its residue to look up every first-group product that completes the congruence. For every resulting \(U\), set \(n=U-1\), divide it by the eligible pool primes at most once each, and check the exact divisor-sum identity whenever that division exhausts \(n\). No candidate passed.

## Reproduction

From the repository root, compile with a C++17 compiler that supports `__int128` and run Python with assertions enabled.

```sh
work=$(mktemp -d)
c++ -O3 -std=c++17 research/erdos470/lucas_excess_two_sieve.cpp -o "$work/lucas_sieve"
"$work/lucas_sieve" > "$work/moduli.txt"
python3 research/erdos470/lucas_excess_two.py "$work/moduli.txt"
```
