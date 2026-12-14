# Erdős 470 research run, 12 December 2026 UTC

The general question remains open. An odd weird number would be odd and abundant, yet no subset of its distinct proper divisors would sum to the number itself. Equivalently, the excess σ(n)−2n would be missing from these subset sums.

## Main result

The [seven-prime argument](sector.md) excludes every odd weird number with at most seven distinct prime factors, 9 dividing n, 5 dividing n exactly once, and 7 absent. It has no upper size bound. Instead of enumerating all exponents, it starts with 22 small products whose proper divisors cover an interval of width at least 74% of the product. Each prime-power increase preserves coverage under the stated insertion inequalities. At the first crossing of abundance, a representation of the excess leaves a complementary representation of the number.

Two searches found no intermediate exceptions at deficiency 6 or 12 with four distinct primes, or at deficiency 6 with five, on the specified supports. The independent binary split calculation visited 4,489 boxes and 516 final-prime choices. A separate interval-union calculation verified the 22 seeds, with minimum width ratio 436/585. [Lean](GapLift.lean) checked seven conditional lemmas including insertion, gap persistence, cofactor scaling and the final excess argument. The hypotheses for every divisor family, finite classifier and assembly of the result are still ordinary mathematics and code.

## Additional results

* [First return](tworeturn.md) rules out one or two fresh primes with arbitrary exponents in a particular deficiency equation. Together with the earlier [layer argument](second.md), this forces at least 2,213,198,634,604,210,070,397 additional distinct prime factors for a weird multiple of the [specified twelve-prime core](rank.md). The argument imposes no such requirement on numbers avoiding that core.
* [Affine gaps](affine315.md) with core 315 and exactly six fresh primes produced zero solutions in 115 of 115 groups and 108,476,141 exponent boxes. For shift s>4 the required excess is 630+s, and every new prime at most that excess must lie among 315+s plus one of −2,2,4,8. Other excess patterns are outside this computation.
* [Odd-part inversion](../oddpart_inverse.md) tested all 1,323,300,000 odd t from 10,000,001 through 2,656,599,999, with no odd n satisfying σ(n)=2n+2 and oddpart(n+1)=t. Combined with the earlier computation through 10,000,000, any such n would have oddpart(n+1)>2,656,600,000. This cutoff is on t. A different excess remains possible.

## Open frontiers

The search with 9 and 25 dividing n and 7 absent paused at 41,530,000 cumulative nodes with 10 pending frames. This includes 19,020,000 nodes before the exponent-one branch was removed. The search with 9 and 7 dividing n and 5 absent paused at 26,440,000 nodes with nine pending frames. Frames differ in cost. Neither stack is empty. The numerical tree uses earlier inputs including separate anchor arguments and the small-number exclusion.

The run used local CPU, Python with FLINT and cached Mathlib. No cloud compute credits or remote submissions were used by this research run. Token charges and local power consumption were not metered. The pre-existing submission process is separate.

## Reconciliation at 13:02 UTC

The launch window ran from 04:00:14 through 07:04 UTC. The original rank and odd-part workers began at approximately 04:01:58. Substantial computation continued beyond the requested minimum. Some jobs checked time only after a search block. The higher-power-of-5 worker finished its block at 07:08 UTC, and the [1155 affine search](affine1155.md) finished its block at 09:39 UTC. That search has 310 of 363 groups and 4,131,761,865 exponent boxes committed with no hits. The 53 remaining groups are open.

The [two-tail search](variable.md) processed 52,122 of 94,561 variable prefixes. After 257 distinct recoveries, 52,047 are covered. Of the 75 unresolved attempts, 73 originally reached the node budget and two reached the prime ceiling. There are 42,439 unprocessed prefixes. Partial work does not certify an exclusion. The separate widened retry worker was still computing row 46577 with row 46869 pending. It has a 150-million-node limit per row and no time deadline. Its eventual exit and retirement are tracked in night/finish.log. A later result may change the live dashboard.

All other temporary research registrations were removed after their work ended. The rank5 parent checkpoint was retained when its worker was superseded. Two obsolete launch labels had repeated lock-contention errors earlier. The locks prevented concurrent writes, and the final saved databases passed integrity checks. See night/reconcile.py for the read-only reconciliation and night/committed-report/manifest.json for the file digests. The saved snapshot excludes uncommitted computation.
