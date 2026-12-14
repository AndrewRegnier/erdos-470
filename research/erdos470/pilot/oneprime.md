# Large prime powers inside a dominant exponent-one cofactor

Take an odd excess-two solution n = mp with p prime, p > m > 1 and
p ∤ m. The [dominant-prime identity](../dominant_prime_power.md) gives
p = 2m−3 and σ(m) = 2m−1. Thus m is an odd square, and 3 ∤ m since
otherwise p = 3. The argument below only needs m to be an odd square
prime to 3 with σ(m) = 2m−1 until it converts bounds back to n.

**Dichotomy.** For every exact prime power Q = q^(2k) in m, k ≥ 1,
either 3Q² < 2m, or the following restrictions hold simultaneously.

* q ≡ 1 modulo 24, 12 divides k, and k ≥ 24.
* Write (q+1)/2 = d t² with d squarefree. Then d divides k−1,
  d ≡ 1 modulo 3 and d ≡ k+1 modulo 8. If d > 1 then k ≥ 300.
* If q ≤ 10^9 then d = 1 and k ≥ 221760.
* In this second branch m > 5·10^863 and n > 10^1727.
  When d > 1, m > 5·10^10799 and n > 10^21599.

Moreover the count of distinct n ≤ X in the second branch is
O(X^(1/384)), and O(X^(1/4800)) for d > 1. These statements do not
exclude the first branch, which can occur for every prime power in m.

## Derivation

Let M = m/Q and S = 1+q+...+Q. Since S divides 2MQ−1 and qQ ≡ 1
modulo S, S divides 2M−q. The latter is odd and greater than −S, so
j = (2M−q)/S is a positive odd integer. If j ≥ 3 then 2M > 3Q.
In the remaining case j = 1,

    2M = S + q,        σ(M) = Q + q − 1.

Here M is a square. Modulo q the first equation implies 2 is a square,
so q ≡ ±1 modulo 8. The negative class gives S+q ≡ 0 modulo 8,
contrary to 2M ≡ 2. The positive class then implies 8 | 2k.
Modulo 3 the same reasoning applies since 2M ≡ 2 and q ≠ 3.
Hence q ≡ 1 modulo 24 and 12 | k.

A useful additional factorization is

    M = [(q+1)/2] G,        G = 1 + q + q³ + ... + q^(2k−1).

Consequently G = d u². Each prime of d divides q+1, and reduction of G
modulo q+1 gives 1−k, so d | k−1. Both t and u are odd and prime to 3.
The congruences of d follow from (q+1)/2 modulo 3 and G modulo 8.
For k = 12 neither divisor of 11 is 5 modulo 8. The small divisor
enumeration in oneprime.py shows the first pair with d > 1 satisfying
these necessary tests is (k,d) = (300,13). This only tests the stated
divisibility and residue conditions.

## Finite check without an exponent ceiling

For each prime q ≤ 10^9 congruent to 1 modulo 24 the checker tests
whether S+q is twice a square modulo 16 and odd primes r ≤ 2003,
omitting r = q. In the code the outer loop uses p as the name for q.
Writing z = q mod r, the evolving pair (H,P) starts at (0,1) and
updates to (H+P(1+z),Pz²), all modulo r. Thus H+P = S at step k.
The transformation is invertible. Each return to (0,1) certifies
a period. Every mask used is checked again by a geometric quotient
or direct summation, including the wrap.

The checker lifts surviving k classes through successive periods, taking
only masks whose periods divide the current one. At periods 8, 24, 120,
360, 2520, 5040, 55440, 720720, the respective numbers of bases first
eliminated were 5137541, 1047562, 160625, 6897, 802, 3, 1, 0.
The final 1501 bases had 1741 surviving classes in total. Classes remain
sorted because the lifts are in increasing blocks and removal is stable.
The output gives q, count, first class, and the next class (or the full
period when there is just one). Every first class was zero, and the
smallest positive k compatible with the masks was 221760.

Every surviving base has (q+1)/2 square. This explains a genuine
limitation of this sieve. At the formal index k = 0 the square test
becomes exactly that condition. A finite collection of periodic tests
of this form always permits multiples of their common period on those
bases. It does not follow that a positive k solves the integer equation.

## Size and count

As m > q^(4k)/2, for q > 10^9 use k ≥ 24, or k ≥ 300 if d > 1.
For smaller q use q ≥ 25 and k ≥ 221760. Now n = m(2m−3) > m².
For n ≤ X we have q < (4X)^(1/(8k)). Each k leaves at most k
choices of d, and hence O(k (4X)^(1/(16k))) choices of t. Each tuple
determines q, M, m and n. There are only O(log X) possible k.
Extract the first permissible k separately. The larger k terms contribute
O((log X)² (4X)^(1/(16(k_min+1)))), absorbed by the first-term bound.

## Reproduction

    g++ -std=c++17 -O3 -Wall -Wextra oneprime.cpp -o /tmp/oneprime
    /tmp/oneprime 1000000000 | python3 -B oneprime.py

Keep assertions enabled. Runtime was about nine seconds. This is an
ordinary computer-assisted argument with no Lean verification.
