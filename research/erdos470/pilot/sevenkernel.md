# Excess 18 requires an odd exponent beyond the four-prime core

In the [remaining excess-18 row](sevencont.md), write
N=3^x·7^y·13^a·19^b·T with T supported on the three larger primes t,u,v.
**T cannot be a square.** Thus at least one of t,u,v occurs to odd exponent. There is no upper bound on primes or exponents in this argument. Only the previously proved x≥6, y≥3, a≥2, b≥2, the deficiency of all proper divisors, and the equation σ(N)=2N+18 are needed. In fact the proof allows any number of extra prime bases greater than 19 as long as the four-prime part is a proper divisor.

## Square classes

Write N=Kz² for squarefree K. For any prime l≥5 dividing σ(N),

    −K ≡ (K z/3)²  (mod l).

Indeed N≡−9 modulo l. In particular −K is a nonzero square modulo l. A length d dividing an exponent plus one makes the corresponding length-d geometric sum divide the local divisor sum, so even small lengths can force this obstruction at arbitrarily high exponents.

N is odd, hence 4 divides 2(N+9)=σ(N). Thus K≠1, since an odd square has odd divisor sum. Each odd exponent supplies at least one factor of two. If at least three do, then 8 divides σ(N) and N≡3 modulo 4. Also any odd exponent on a prime 3 modulo 4 alone supplies at least two factors of two. For an odd exponent h, the exact 2-adic valuation at an odd prime p is

    v₂(σ(p^h))=v₂(p+1)+v₂(h+1)−1.

This follows by factoring the geometric sum at each doubling of the length. After the first factor p+1 every doubling gives a factor congruent to 2 modulo 8. Odd lengths give odd divisor sums.

## Excluding a square tail

Since 7 divides N but not σ(N), the exponent a is even (13≡−1 modulo 7). Assume T square. Then K is supported on 3,7,19, all 3 modulo 4. It cannot have exactly two prime divisors, since they would give 16 dividing σ(N), yet N≡1 modulo 4.

If K is 3 or 19, then N≡3 modulo 8, so v₂(σ(N))=3. Its single odd exponent h therefore satisfies v₂(h+1)=2. In particular p²+1 divides σ(N) for p=K. For p=3 this forces the prime 5, and for p=19 it forces 181. In each case −p is a nonsquare modulo that prime. More generally the same exclusion holds for **any** singleton K=p≡3 or 5 modulo 8, even without the prescribed support. For 5 modulo 8 one has v₂(σ(N))=2 and v₂(p+1)=1, so again v₂(h+1)=2. In either class (p²+1)/2≡5 modulo 8. Every prime factor l of it is 1 modulo 4 because p has order four modulo l. At least one is 5 modulo 8, where p has order four and is a nonsquare. So is −p.

If K=7, then N≡7 modulo 8, giving v₂(σ(N))≥4, hence 4 divides y+1. But 5 divides σ(7³), and −7 is a nonsquare modulo 5.

This leaves K=3·7·19=399, with x,y,b odd. The exponent a cannot equal 2, since 61 divides σ(13²) and −399 is a nonsquare modulo 61. Therefore a≥4. The prefix with exponents (10,3,4,2) is abundant, forcing x<10. Thus x=7 or 9. In the former case 41 divides σ(3⁷), in the latter 61 divides σ(3⁹). In both cases −399 is a nonsquare at the forced prime. This contradiction proves the claim.

## Further restrictions

Let R be the product of the tail primes with odd exponent, now known to exceed one. If 3 divides a+1 then 61 divides σ(N), forcing (R/61)=(−1)^y in Legendre notation. Indeed −1,3,19 are squares modulo 61 and 7 is a nonsquare. If 3 divides b+1 then 127 divides σ(N), forcing (R/127)=(−1)^(1+x+y). Here −1,3,7 are nonsquares and 19 is a square modulo 127. If both divisibilities hold, these two local sums consume the full 3-adic valuation of σ(N), which equals two since 27 divides N. Thus every prime in R is 1 modulo 3, as otherwise its odd exponent contributes another factor of 3. In particular R≥1693 under the previous prime bound, and in this subcase every odd-exponent tail prime must be 1 modulo 3 and cannot be −1 modulo 7,13 or 19.

[Constant checks](sevenkernel.py) use trial division and Euler's criterion only. [Output](sevenkernel.log). This is an ordinary proof with the previous computational reduction as input. The singleton restriction holds for every odd solution of σ(N)=2N+18, with no dependence on the seven-prime computations.

## Extension independent of the seven-prime branch

For **any** odd d with no prime factor 5 modulo 8, an odd solution of σ(N)=2N+2d² with singleton squarefree part p must have p≡1 or 7 modulo 8. Indeed d²≡1 modulo 8 preserves the preceding valuation argument. If p≡3 or 5 modulo 8 the offending prime l≡5 modulo 8 dividing p²+1 cannot divide d. Thus −p≡(pz/d)² modulo l, the same contradiction. This applies also to excess two by taking d=1. With the same hypotheses K=7 is impossible because 5 does not divide d and d²≡1 modulo 8. These exclusions need neither abundance bounds nor a restriction on the number of prime factors.
