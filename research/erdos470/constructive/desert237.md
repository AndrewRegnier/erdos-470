# Run 237 — Testing the missing interval against actual excesses

Let N=P W, with P the least prime occurring once and s the least
prime of W, s>P. Write E=σ(N)−2N>0. Below s the only proper
divisor sums are 0, 1, P and P+1. Consequently P+2≤E<s
would indeed give an odd weird number by complementation.
But the two consecutive-prime constructions of [Run 236](early236.md)
cannot produce such a witness for sufficiently large P. The reason
is divisibility of the actual excess.

## Two preliminary tests

* The [serial WSL probe](desert237.py) took every pair of odd primes
  P<s≤211 and appended consecutive primes starting at s until the
  first abundant squarefree product. The [log](desert237.log) records
  1,035 crossings, none with E<s or even E<Q (largest prime Q).
  The minimum E/s was 2226/5 at 15015. Products and comparisons
  were exact. The 60000 sieve limit sufficed for all pairs, and
  an uncompleted pair would abort the run. This is one implementation.
* Consecutiveness matters for the second test. The squarefree
  primitive example 442365=3·5·7·11·383 has E=6<Q, repaired by 1+5.
  It does not have E<s. The examples in [Run 217](test217.md)
  also warn against replacing the missing-sum question by a floor test.

## A shifted-prime obstruction at the second prime

For **any odd abundant N=P W with squarefree W, P≥440000 and
s tending to infinity**, at least one of the following holds
for sufficiently large s, with b=161/80:

    ω(W)>10⁻⁶ s^b      or      log E>10⁻⁶ s log s.

No assumption of weirdness, primitivity, or consecutive support
is required. The threshold in s is ineffective here. In particular
E<s forces the rank alternative. So does E<q₀ when
log q₀≤10⁻⁶ s log s, with q₀ as in [Run 236](run236.md).

To prove it, suppose both inequalities fail. Apply the weighted
edge calculation of [Run 221](audit221.md) at scale s to W.
Let U be the reciprocal sum of primes absent from W in [s,s^b].
By abundance log I(W)>log 2−1/P. The retained mass above s^b is
at most 10⁻⁶, so Mertens and the Euler correction give

    U ≤ log(b/2)+1/P+10⁻⁶+o(1).

An edge with both endpoints in W is a prime p dividing r+1 for
another support prime r. Its receiver p divides both N and σ(N),
hence E. Distinct such receivers in the scale interval have total
reciprocal mass ≤log E/(s log s)≤10⁻⁶. The audited outgoing
and incoming bounds therefore imply

    κ ≤ (1+C)U + C·10⁻⁶ + o(1).

This contradicts κ/(1+C)−log(b/2)>10⁻⁵, since
1/440000+2·10⁻⁶<10⁻⁵. The needed analytic inputs and constants
are precisely those of Run 221. This argument uses its edge
inequalities before the final index comparison, so W may be deficient.

In the first desert family s is the first prime at least Y=exp(T/3).
The crossing already occurs by s^2.006 for large s, since the
consecutive tail provides log index log(2.006)+o(1)>log 2 by then.
Thus ω(W)≤s^2.006<10⁻⁶ s^b eventually. The resulting lower
bound on log E exceeds 3 log Q. By the [audited moderate-Q
theorem](audit237.md) these examples are semiperfect. This
rules out E<q₀ and E<s for this family asymptotically.

## The second construction

Here N contains all primes in [P,P²/28) and a consecutive tail
beginning at Y=exp(T/2), T=P²/100000. It includes the entire
interval [Y,2Y] of primes for large P, by the [crossing
estimate](early236.md). For every small support prime p<P²/28
there is a prime r in that interval with r≡−1 modulo p.
Indeed p≤(log Y)² eventually, so the classical Siegel–Walfisz
theorem applied at Y and 2Y gives this uniformly, with e.g. error
O(Y/log⁵ Y) in the prime-counting estimate and main term at
least a constant times Y/log³ Y. Since N is squarefree, every
such p divides E. The prime number theorem gives

    log E ≥ ∑_{P≤p<P²/28} log p = (1/28+o(1))P² > 3T.

Again E>Q³ precludes weirdness. This is a separate external
analytic input, not an effective finite threshold.

## What remains

For irregular squarefree tails, E<s forces *no* internal edge into W.
It also fixes E modulo 2^ω(N) as −2N. For N=M Q with Q the
largest prime and M deficient, the exact condition is

    0 < σ(M)−Q D(M) < s,     D(M)=2M−σ(M).

For D(M)≥s there is at most one candidate Q for a fixed M, namely
⌊(σ(M)−1)/D(M)⌋. This still requires the positive remainder to
be below s and Q to be a fresh prime above the previous support.
These restrictions do not settle high-rank, nonconsecutive tails.
No equivalence to the odd almost-perfect problem or impossibility
for arbitrary exponents follows.
