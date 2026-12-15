# Run 227 — Independent exponent-interval replay

The [second implementation](replay227.py) tests the arbitrary-exponent
cases of [Run 226](search226.md) with integer arithmetic. It branches on
whether a single prime exponent equals its current minimum, using neither
a last-power inversion nor the original large-power cutoff. There is no
size bound on N.

## Invariants and pruning

Write P for the least prime. A hit with 2 ≤ σ(N)−2N < P requires
gcd(N,σ(N))=1. Every proper divisor C must be deficient. An abundant
one gives excess at least N/C by scaling its divisors. For a perfect C
and prime p dividing N/C, write C=p^a u with p coprime to u, allowing
a=0. Then σ(Cp)−2Cp=σ(u)>P since a prime power cannot be perfect and
u>1. Again scale to N.

On a selected support K (written as a radical), a box fixes some powers
with product F and lets each other p range over exponents ≥a_p. Let

    M = F ∏ p^a_p,  S = σ(M),  U = σ(F) ∏ p,  V = F ∏ (p−1),

where products run over free primes. Every index lies between S/M and U/V.
When S ≥ 2M, only M itself can be a hit, and only on a complete support.
Check that value directly. On a complete support U ≤ 2V excludes abundance.
Otherwise split the least x=p^(a_p+1) into fixing a_p or increasing
its minimum by one. Reject a fixed power if its σ shares a factor with K.
The identity σ(p^(a+1))=pσ(p^a)+1 updates S. While some power is free,
U ≠ 2V as the largest free prime divides U and does not divide 2V.

For intermediate supports, cap splits until S ≥ 2M or U < 2V, retaining
the maximum of the deficient upper bounds (zero if none). Saturate the
smallest available primes to fill the prescribed rank. If their indices
times this cap cannot exceed two, all larger choices fail too. Each
recursion into an enlarged support starts again with all exponents free.
The saturation test also excludes ranks below the first feasible rank.

With only the last prime q unspecified and U < 2V, the necessary interval is

    q > max K,   q ≥ (S−P+1)/(2M−S),   q < 2V/(2V−U),

where max K means the largest prime of the support. The lower bound
uses σ(Mq)−2Mq=S−q(2M−S) ≤ P−1 since Mq divides any candidate.
The upper bound follows by saturating q. If the interval contains
at most 17 integers or all powers are fixed, check all its odd primes
by trial division and add each with exponent ≥1 to a complete box.
Skip q dividing σ(F). Otherwise split again. All prime-table exhaustion
conditions abort the computation.

An infinite branch would eventually stop fixing powers. Every remaining
minimum then tends to infinity by the least-x rule. Thus S/M tends to
the fixed U/V. If that limit exceeds two the lower test eventually
stops. Below two the cap and complete-support tests stop immediately.
For the last-prime test the real lower endpoint tends to
U/(2V−U), exactly one below the strict upper endpoint, so the narrow
interval rule eventually applies. This proves termination without
assuming a bound on the exponents.

## Reproduction

Run `python3 replay227.py` with assertions enabled. The [ledger](replay227.log)
comes from serial desktop WSL at nice 17. CPU times vary. The
[manifest](replay227.sha256) identifies the script and output.

Zero hits. Thus P=5 requires rank at least 10 and P=7 requires rank
at least 16. The penultimate support counts (1, 34, 8540, 43) and
largest tested upper endpoints (39, 28695, 3348712470, 299) agree with
Run 226. The rank-nine and rank-fifteen checks respectively visited
5,071,176 and 670,386 complete boxes. The cubefree P=11 case is outside
this replay.
