# Seven distinct primes when 9 divides n and 5 occurs once

There is no odd weird n with 9 dividing n, exactly one factor of 5, no factor of 7 and at most seven distinct prime factors. This is an ordinary argument with small exhaustive arithmetic checks. It does not use a lower bound on the size of odd weird numbers.

## Invariant

Write T(m)=σ(m)−m and D(m)=m−T(m). For a prefix m we use the subset sums of its proper divisors. Maintain a covered interval [c,T(m)−c] of integer length W=T(m)−2c+1 at least 0.74m, maximum consecutive difference at most two, and coverage of every nonnegative multiple of six below c. At a nondeficient prefix the excess σ(m)−2m is a multiple of six because 3 divides m and 5 occurs once. The excess is at most T(m)−c because m≥c. Represent it and complement the selected proper divisors. This gives pseudoperfectness, which passes to all multiples.

Inserting a disjoint set of weights whose subset sums have consecutive differences at most W joins the translates of the interval. The old gap bound survives by persistence below c and reflection above the new interval. The low sums also persist. When a prefix grows by divisibility and c stays fixed, W/m cannot decrease.

To raise an existing prime exponent from t in m=C l^t to t+1, add the proper C digits at scale l^(t+1), then the old m. This lists exactly the new proper divisors. If the digit gap is G, it suffices that lG≤0.74C. The old m then fits since each cofactor here contains a prime ≤5 and l≥3, so l T(C)≥0.6C.

## Seeds

Start with 3^x·5, x≥2. Its index is below 1.8. For a third prime p and at most four subsequent primes, the saturated index of the five smallest primes at least 43 times 1.8 is below two. Thus p belongs to 11,13,17,19,23,29,31,37,41. For x≤3 the corresponding test starting at 37 already fails.

For p=11,13 start at x=2. For p from 17 to 31 start at x=3. For 37 and 41 start at x=4. In each case the exact bitset for 3^x·5p verifies the invariant. Increase x arbitrarily first. The proper 5p digits are 1,5,p, of gap max(4,p−6), so the lift works. Then raise the p exponent arbitrarily. The proper 3^x·5 digits have gap two, starting at x=2 and adding 3^(x+1) and 5·3^x at each increase. The first addition fits within the previous total, and the second fits after it. The stated seed thresholds ensure 2p≤0.74·5·3^x.

For x=2 and p≥17 include also the next prime r. Three primes alone here cannot reach abundance. Bound r using (78/45)·p/(p−1) times the saturated index of the four smallest primes starting at r. Only 13 pairs survive. Check 45pr by bitset. Raise the r exponent to b first using gap two for proper 45p digits. To raise the p exponent, proper 45r^b digits have gap at most (2−33/r)r^b. Indeed insert proper 45 digits at scales 1,r,…,r^b. At scale r^j the new inter-copy gap is at most 2r^j−33σ(r^(j−1)), bounded by the claimed value since r≥19. The remaining weights 45r^i for i<b are at most the available total. The finite checks give p(2−33/r)≤0.74·45.

## Remaining fresh primes

If k slots remain and the next fresh prime is q, abundance forces D(m)q<2km by the reciprocal sum bound. Thus D(m)·0.74≥4k ensures 2q≤W. Insert proper m digits at successive powers of q, then the weights m q^i below the new top. Each new scale fits by the preceding scale alone, and the remaining weights fit since T(m)≥0.74m. The invariant persists.

For three distinct primes the index is below 1.98 and m≥1485 when x≥3. For x=2 the index is below 1.91 and m≥495. Both give the required inequality for k≤4. For four distinct primes exclude D=6 and 12. For five exclude D=6. Since D is a multiple of six, the lower bounds at ranks four, five and six are then 18,12,6 respectively, sufficient for k≤3,2,1.

## Two checks of the exceptional deficiencies

Run night/sector.py with the project Python and assertions on. It verifies 22 seed intervals and the numerical inequalities. night/deficits.py uses the earlier deficiency classifier with the fixed factor 5, minimum exponent two on 3, and the explicit third primes. night/check_deficits.py independently splits exponent ranges into their minimum and strict successors, using FLINT for primality. In the five-prime case the fourth prime is below 203 since 1.98(203/202)²+6/(495·203²)<2. At any node let n,s denote minimum product and divisor sum, and U/V the upper index from saturating free exponents. The gcd of twice n with the fixed divisor sum must divide D. With a final prime q missing, deficiency requires q>s/(2n−s) and

    2 ≤ Uq/(V(q−1)) + D/(n(q−1)).

These inequalities give a finite prime range once U<2V. With no prime missing, n(2V−U)>DV excludes the box. Every visited branch terminates in the replay. The binary check visited 4,489 boxes and 516 final prime choices with no exceptions. These are computational proofs, not kernel checks.

## Independent seed audit

night/audit_sector.py reconstructs the starting supports using FLINT prime tests and the smallest admissible exponent of 3 for each third prime. It enumerates divisors by trial division up to the square root and merges integer intervals in descending weight order, independent of the original ascending bitset. All 22 seeds passed. The least width ratio was 436/585 for the prefix 585. This verifies the finite seed calculations separately. The induction identifying every new divisor, the prime bounds and the arithmetic reduction to the exceptional deficiencies remain ordinary mathematical arguments.
