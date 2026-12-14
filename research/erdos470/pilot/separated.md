# Crossing a separated last prime for rough candidates

Let A=2^0.5577=1.47192075… and fix ε>0. Suppose N is weird, every
proper divisor is deficient and every prime factor is ≥B, as B grows.
This includes the least odd weird number if it meets the hypotheses.
With E=σ(N)−2N and natural logs, the following strengthen
[linearrough](linearrough.md), using the shifted-prime estimates
in [shiftpair](shiftpair.md) and [roughglobal](roughglobal.md).

* If log N ≤ (3A−ε)B², then E=O(B).
* If log N ≤ (4A−ε)B², then E=O(B) or
  E/N ≤ exp(−(2A−o(1))B²). An exception to the linear bound
  requires N=mqr with q<r distinct primes, q≫m/B,
  log m≥(A−o(1))B², and even 2≤2m−σ(m)≪B.

The coefficients 3A and 4A exceed 4.4157 and 5.8876 respectively.
The proof below is asymptotic and for review. No effective starting
B or Lean verification is claimed. In particular E=2 is still open.

## Why deficiency one needs separate treatment

For any B-rough m>1 with σ(m)=2m−1,

    log m ≥ (L−o(1))B²,    L=(2⁴ 4³ 6)^(1/8) > 2.944 > 2A.

Indeed m is odd and a square, since σ(m) is odd. A unit square
modulo 15 is 1 or 4, so 2m−1 is coprime to 15. For every exact
power p^e in m, the even exponent e is therefore at least c(p)
as given by the table.

| p modulo 15 | 1 | 2 | 4 | 7 | 8 | 11 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| c(p) | 6 | 2 | 4 | 4 | 2 | 2 | 4 | 2 |

For p≡1 mod 3 the exponent 2 would force 3 into σ(m).
For p≡1 mod 15 the exponent 4 would force 5 as well.
The claim concerns m>1, as m=1 satisfies the equation trivially.

Put X=LB², λ=1/(X log X) and w(p)=log(p/(p−1)).
Since the saturated index is strictly larger than the true index,

    log(2−1/m) ≤ λ log m + ∑_{p≥B} (w(p)−λ c(p) log p)_+.

In each class the positive terms stop at (1+o(1))X/c(p) by
monotonicity. With c the cost for that class, the prime number theorem
for fixed progressions with classical remainder gives its contribution

    (1/8)[log(log(X/c)/log B) − 1/log X] + o(1/log X).

Here replacing the endpoint by X/c costs o(1/log X) by prime
counting, w(p)=1/p+O(1/p²), and the log-weighted sum of primes
in the class to X/c is asymptotic to X/(8c). Expanding and using
the mean log c = log L, the total is log 2−1/log X+o(1/log X).
Since m≥B² the left side is log 2+o(1/log X), proving the bound.

## The first gap has a more expensive prefix

Apply the prime interval and polynomial-prime construction of
[linearrough](linearrough.md) with size budget 6B². In its initial
saturated comparison replace 5B² by 7B². This still forces
≫B/log B primes in [B,8B] because log 7 < 2 log 8.
The omitted primes above B³ still cost O(1/(B log B)), and those
above 7B² cost O(1/log B). The auxiliary band and all interval
steps thus give the same R=O(B), with a possibly different constant.
If no lift fails then E<R.

At the first failure let m be the prefix, s=σ(m), D=2m−s,
and q the first remaining prime. We have log rad m≥(1−o(1))B²
and q≫m/B. Even counting multiplicities, only a bounded number
of primes can remain. Thus saturation implies 0<D=O(B). In
particular I(m)=2−o(1/log B), and gcd(m,s) divides D, so has
at most one distinct prime factor for large B. The near-abundant
divisor estimate of roughglobal with the shiftpair coefficient
gives log m≥(A−o(1))B². Including the cost of q shows D=1 is
impossible under the larger size budget, by the modulo 15 estimate.

Each remaining factor costs at least log m−O(log B).
Consequently at most one remains below 3A−ε and at most two below
4A−ε, in units of B². With two remaining, odd D would make m
a square, giving log m≥(2−o(1))B² and log N≥(6−o(1))B², impossible.

## End cases

For N=mq, E=s−Dq. The full m digits attain [R,m−D−R] and
[m+R,s−R]. Since q≫m/B, E cannot lie above the second interval.
If E≥R misses both then E=m+O(B), forcing q≤m/2+O(B) by D≥2.
Now E−q belongs to the first interval and the additional digit q
represents E, a contradiction. This works for odd D≥3 as well.

For N=mq² put H=Dq−s>0. Then E=s−Hq and H<s/q<D.
D=2 is impossible since H is even. Otherwise Dq=s+H<2m gives
q<m/2 for even D≥4. The same subtraction settles the middle gap.

For N=mqr the only further size input of the two-prime argument
in linearrough is Br=o(mq). Indeed

    log(Br/(mq)) ≤ (4A−ε)B² − 4 log m + O(log B).

This tends to minus infinity. The interval and residue argument there
therefore gives E=O(Br). Dividing by N proves the second assertion.

## Controls

[separated.py](separated.py) checks the table, strict constant
comparisons by integer powers and the two single-base end cases on
synthetic intervals with R=12 and q≥D+25. The lower bound on q
ensures subtraction clears the middle gap. Without it m=301,D=15,
q=19 gives E=302 with E−q=283 above the first interval's end 274.
This is an interval test only, with no claim about σ(301).
[Output](separated.log). The existing shiftpair and linearrough
replays also matched their saved outputs. These controls do not
verify the analytic inputs or the full implication independently.
