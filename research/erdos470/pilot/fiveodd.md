# Seven primes with an odd exponent of 5

Suppose n is odd, 9 divides n, 7 does not, the exponent of 5 is positive and odd, and n has at most seven distinct prime factors. Then n is not weird. This is a computer-assisted argument. The exponent-one case is in sector.md. Here the exponent is at least three.

## A single test for all exponent increases

Let m be a seed, with proper-divisor subset sums covering [c,T−c] where T=σ(m)−m, width T−2c+1≥wm, and successive differences at most G. For each prime q of m form the list of weights newly appearing when m increases to mq. If m=q^a C this list is m and q^(a+1) times the proper divisors of C. Sort these together. Check each is at most wm plus the sum of its predecessors, and that their total is at least qm/3.

These checks remain sufficient for every increase of q at **every** multiple M=mv with the same support and the stated interval invariant. Indeed v times the checked list occurs among the new proper divisors of qM. The entry v m is M itself. All others have the full q valuation of qM. The scaled list fits by the width at M. Every remaining proper divisor is at most qM/3 since qM is odd, so fits after this list. The old gap bound survives by persistence and reflection as in sector.md, and the width ratio is nondecreasing because σ(M)/M is nondecreasing and c≥1. This avoids the stronger and sometimes false test that demands a whole scaled layer fit before inserting M.

## Prime support and the one hole

The index on 3 and 5 is below 15/8. The saturated indices of the five smallest primes starting at 71 cannot bring this to two. Thus take the third prime p among the 15 primes from 11 to 67. For m=9·125·p the bitset and the preceding checks pass with w=0.82 and G=2. Every multiple of six below c is covered except possibly 36, and that exception occurs only for p≥29.

Process the remaining distinct primes in increasing order with full powers. Take the powers of 3,5,p to their final exponents before this step. The deficiency D=2M−σ(M) is a multiple of six at every such prefix since 3 divides M and 6 divides σ(5^b) for odd b. The exact classifier in auditfive.py excludes D in {6,12,18} at rank three, {6,12} at rank four, and {6} at rank five. Consequently a deficient prefix of rank 3,4,5,6 has D at least 24,18,12,6 respectively. These satisfy 0.82D≥4(7−rank). The fresh-prime insertion proof of sector.md applies. At the first nondeficient prefix the excess is covered unless it equals 36. A represented excess yields pseudoperfectness by complementation and then scaling.

If the exponent of 3 is at least three, 36=9+27. Otherwise write M=9·5^b·t with all primes of t at least 29. The equation σ(M)=2M+36 gives exactly one factor of two on the right. Since b is odd, every exponent in t must be even and b≡1 modulo 4 (reduce the geometric sum modulo 4). Thus b≥5.

## Exhausting that equation

fiveodd.py splits each open exponent into its minimum and the remaining progression with stride 4 or 2. For a minimum prefix n with sum s, saturate open factors to get the upper index U/V. With k unseen primes ≥z, U z^k≤2V(z−1)^k rules out abundance. If U<2V the next prime q satisfies q(2V−U)<2kV by the reciprocal bound. It also satisfies q>s/(2n−s) at deficient n. Otherwise nq is nondeficient and nq² already has excess at least s>36. A nondeficient minimum with all primes present is checked directly, and any exponent increase adds the divisor sum of the coprime part to the old excess times the prime. That sum exceeds 36 in the cases checked. If another prime remains, adjoining it already adds s>36. The gcd of twice the minimum product with the fixed divisor sum divides any final excess.

Run fiveodd.py with python-flint and assertions enabled. The excess check visits 5,544 boxes. auditfive.py has a separate implementation. The interval lemmas in GapLift.lean do not certify the whole argument or its enumeration.
