# A dual abundancy bound for dominant powers at excess two

Let n be odd with σ(n) = 2n + 2, and write n = mp^a with p prime, p ∤ m,
a ≥ 2 and p^a > m. Then **p > 10^9**. If a ≥ 5 then **n > 10^240**.
The same size conclusion holds for all a ≥ 2 using the earlier integral-point
exclusion for a = 3. These results place no restriction on the number of
distinct primes of m. They do not treat a = 1, the case without a dominant
prime power, or other excesses.

## Identities

Write S = 1 + p + ... + p^a. Multiplying S | 2mp^a + 2 by p gives
S | 2m + 2p. This positive multiple lies below 2S by dominance and a ≥ 2.
Thus S = 2(m+p), so a is odd. From (p−1)S = p^(a+1)−1 obtain
σ(m) = T(p) = p^a − 2p + 2. This is odd, forcing m to be a square by
pairing complementary divisors. In particular F(p) = S − 2p = 2m
is twice a square. Reducing modulo p gives 2m ≡ 1, hence p ≡ ±1 mod 8.

## Screening every exponent at once

Set k = (a+1)/2. For r = 16 or an odd prime through 1201 with r ∤ p,
track the pair (S,p^(2k)) starting at (0,1). Advancing k adds
(p+1)p^(2k) to S and multiplies the second coordinate by p².
This transformation is invertible modulo r, so the return to (0,1)
certifies a period. Mark residues such that S − 2p is twice a square.
The checker independently verifies every mask used by the quotient formula
for the geometric series (direct summation at 16 and the constant-one
series when p ≡ 1). It verifies the wrap as well.

For each prime p ≤ 10^9 in the two classes, begin with all k modulo 1.
At each stage lift the surviving residues to every possible residue modulo
the new period, then apply masks with periods dividing that modulus.
Unused masks only enlarge the survivor set. The counts below are primes
first eliminated at each stage.

| period | 8 | 24 | 120 | 360 | 2520 | 5040 | 55440 | 720720 | survived |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| primes | 19467728 | 5004414 | 860766 | 76148 | 13829 | 22 | 15 | 0 | 0 |

## Forcing expensive prime powers into the cofactor

For a fixed a, if q^e exactly divides m with e > 0 then e is even and
F has a root modulo q. Furthermore, each prime r dividing σ(q^e) divides
T(p). Among the roots x of T modulo r at least one must have 2F(x)
square (zero permitted), since 2F(p) = 4m. Here r is odd since e is even.
This couples restrictions on the prime divisors of m with restrictions
on the prime divisors of its divisor sum.

For each eligible q start at e = 2 and discard an exponent only when
one prime divisor r fails this test. The first exponent left gives a lower
bound w(q) = q^e on the local factor of m if present. Stopping early is
conservative. For each failing r the checker additionally verifies without
root extraction that modulo gcd(T, X^r − X) the Euler power
(2F)^((r−1)/2) equals −1 if that gcd is nonconstant. This verifies that
no root was missed. Primality uses FLINT is_prime.

Take P = 10^9 + 1 and B = 4096. Abundance implies

    2(P−1)/P < σ(m)/m ≤ ∏_{q|m} q/(q−1).

Raise the inequality to B, multiply by m, and charge each prime its
minimum possible cost when present. Allowing absence independently yields

    m > [2(P−1)/P]^B ∏_{eligible q} min(1, w(q)(1−1/q)^B).

Only finitely many q need checking because q²(1−1/q)^B increases with q
and eventually exceeds one. The following lower bounds use integer
arithmetic throughout. The last column counts nontrivial factors in
the product, not primes known to divide a candidate.

| a | m exceeds | factors |
|---:|---:|---:|
| 5 | 10^646 | 17 |
| 7 | 10^201 | 16 |
| 9 | 10^677 | 21 |
| 11 | 10^519 | 13 |
| 13 | 10^120 | 13 |

Since n > m² this suffices through a = 13. For a ≥ 15, m > p^a/2
by the formula for S, so n > 10^270/2. For a = 3 only, invoke the
[prior reduction and published point table](../dominant_prime_power.md).
Writing m = x², z = (x−1)/2, t = (p+1)/2 would give z²+z = t³−t²
on 11a3 with t ≥ 2. The integral first coordinates are 0 and 1.
The two new computations do not require that external classification.

## Replay from this directory

    g++ -std=c++17 -O3 -Wall -Wextra openroute.cpp -o /tmp/openroute
    /tmp/openroute 1000000000
    ~/.cache/lefttosolve470/python/bin/python -B openroute_support.py

Keep assertions enabled. The C++ run used about 11 seconds and the
python-flint computation about one second locally. This is an ordinary
computer-assisted proof. No Lean verification is claimed.
