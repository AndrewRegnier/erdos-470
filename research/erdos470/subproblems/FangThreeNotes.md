# Fang's bounded search with smallest prime 3

Fang's Theorem 1.1 excludes odd weird integers below \(10^{21}\). His search appends prime factors in increasing order with repetitions, checks minimal abundant numbers, and uses a size-conditioned abundancy bound from Proposition 3.3. The reported run used about 80 core-years. A Lean replay needs branch certificates and whole intervals of terminal primes. [Fang, §§2–4](https://arxiv.org/abs/2207.12906) · [Fang's implementation and data](https://github.com/fwjmath/ows-data)

## Size-conditioned exponents

Suppose the minimum at the introduced slots is \(m\), the remaining distinct prime factors sit above certified ranked floors \(f_1,\ldots,f_r\), and the completed number must be smaller than \(B\). Put
\[
A=m\prod_{j=1}^r f_j,\qquad R=\left\lfloor\frac{B-1}{A}\right\rfloor.
\]
If \(A\ge B\), the box is empty below \(B\). Every additional old prime power \(q^h\) satisfies \(q^h\le R\). Likewise, if the new prime in row \(j\) has exponent \(1+h\), then \(f_j^h\le R\). For the old slots, use the bounded exponent \(e+\max\{h:q^h\le R\}\) as the abundancy upper factor in place of its limit. For a new slot, use the finite index at lower prime \(f_j\) and upper exponent \(1+\max\{h:f_j^h\le R\}\). Prime-power abundancy increases with exponent and decreases with the prime at fixed exponent. Independent caps can be multiplied because every individual bound is necessary.

The simplest useful form just fixes an open exponent when \(Aq\ge B\). The growth branch is empty by size, and the fixed exponent contributes its exact divisor sum to the palette modulus. This rule is the main reduction in the completed support-14 Python trace. [Ranked floors](RankedTail.lean) · [Size fix](FangSizeFix.lean)

## Central cover from a short prefix

Suppose the proper-divisor sums of a positive odd prefix \(u\) cover \([C,T-C]\), where \(T=\sigma(u)-u\). Suppose the distances between consecutive attained sums are at most \(G\), witnessed below \(C\) by the certified seed and above the central interval by reflection. Write \(K=2C-1\). For a known fresh prime \(q\), the conditions
\[
qG+K\le T,\qquad u+K\le(q+1)T
\]
extend the interval to \(u q^a\) for every \(a\ge1\) with the same \(C\). At the first step, add the \(q\)-scaled proper divisors of \(u\), then \(u\) itself. In higher layers, the corresponding inequalities persist after division by \(q^{a-1}\), since \(T(uq^{a-1})/q^{a-1}\) grows and \(K/q^{a-1}\) decreases. The already certified low sums remain available, so the same \(G\) suffices at the next known prime. Use the final box minimum, fixed modulus and existing/fresh budget tests after the lift. [Interval argument](../six_distinct.md) · [Prefix checker](FangPrefixPalette.lean)

A second sufficient condition when checking an actual known \(q\) is \(q+K\le T\), \(u+K\le T+q\) and \(qG+K\le \sigma(u)\). Add \(q\), then \(u\), then the remaining scaled proper divisors. The support-14 replay uses the first condition throughout.

## Support 14

The durable generator follows the bounded checker's order. It tests ranked minimum size, fixes the first size-forced slot, checks ranked saturation, tests the palette, checks a nondeficient minimum, makes the threshold jump, and otherwise splits through the wide slot rule. Exponent splits visit fixed before increased. Fresh-prime splits visit skip before take and handle the 32-trial composite jump in its own state. The wide slot rule considers the tight interval for the last prime before choosing an exponent. Sweep endpoints use the odd size cutoff and omit the automatically certified first-deletion range. [Bounded replay](BoundedStream.lean) · [Trace generator](explore/GenerateFangThreeFourteen.py)

The complete support-14 Python trace has 11,313 states, including 3,070 individual size fixes, 1,030 palette closures and 74 exponent-one sweeps. All 400 sweep candidates needing a witness have an explicit proper-divisor subset of their excess. The witnesses use 4,670 divisor weights, with maximum length 24. Both nondeficient minimum leaves close by the checker without a witness. The Python generator verifies divisibility, distinctness and the sum of every supplied weight.

| Measure | Full palette minima | Short palette prefixes |
| --- | ---: | ---: |
| Enumerated divisor entries | 1,062,280 | 28,376 |
| Palette certificates | 1,030 | 1,030 |
| Certificates shortened | | 1,029 |

The only full fallback already has five slots. All 1,030 chosen bases have at most six slots. The blocks carry only the prefix length and the gap \(G\) for palette nodes. The checker reconstructs the seed and growth, so the trace's explicit seed and growth are available for comparison without appearing in the proof input. The 139 blocks have at most 100 states and maximum depth fuel 36. Before Lean checks, the measured payload is 31,395 raw bytes or 27,538 with the existing LZ codec. The generated source is 100,429 bytes. [Block generator](explore/GenerateFangThreeFourteenBlocks.py) · [Bounded certificate codec](FangBoundedCertificate.lean)

~~~sh
python3 research/erdos470/subproblems/explore/GenerateFangThreeFourteen.py \
  --first-only --trace /tmp/FangThreeFourteen.jsonl
python3 research/erdos470/subproblems/explore/GenerateFangThreeFourteenBlocks.py \
  /tmp/FangThreeFourteen.jsonl /tmp/FangThreeFourteenBlocks.lean
~~~

The earlier 6,327-state estimate contracted all forced slots in one visit, combined composite skips with their following branches, and used the simpler last-prime exponent priority. Use the aligned trace above for stream replay.

Both generators accept `--prime` and `--support`. The same aligned rules at smallest prime 5 and support 14 finish in 7,153 states with 1,070 palettes and 122 sweeps. All central bases shorten, reducing the divisor entries from 3,752,032 to 18,288. The 1,128 explicit sweep witnesses use 13,294 divisor weights, with maximum length 28. The resulting 89 blocks use 72,134 raw or 69,280 compressed bytes, with maximum fuel 40. The generated declaration is `fangFiveFourteenRoot_closed`.

## Supports 6–13

An exact-order structure-only probe at 3 and support 13 reached a cap of 20,000 states with 13 pending. It found 216 palettes, 28 sweeps totalling width 536 and nine minimum witness obligations. Run the trace generator with `--prime 3 --support 13 --max-states 20000 --structure-only --first-only` to reproduce it. [Trace generator](explore/GenerateFangThreeFourteen.py)

A separate bounded Python probe combining exponent caps, parity and the stronger two-case palette still reached an 80,000-state cap with a nonempty frontier for each support 6–13. In the support-6 probe, 14,436 terminal sweeps had total integer width 118,200,314. In the support-7 probe, 13,606 sweeps had total width 1,255,704,439. These are counts over prefixes of the indicated traversal, so they give a lower bound on that traversal's workload. They do not bound alternative tree orders or plateaus handled by bulk interval certificates. [Two-prime interval and excess-hole reductions](../seven_tail_gaps.py)

The two-case palette strengthens the existing fresh-tail rule. Let \(L=1-2r/P\) and \(k=2C-1\). For the minimum \(m\), use \(K=k/m\). For every deficient intermediate \(u\) of an abundant completion, \(T(u)>Lu\), and \(tM\le t(2u-\sigma(u))<2ru\) for the next prime \(t\) and positive fixed modulus \(M\). The four tests
\[
\frac{2r}{M}\le L-K,\quad (P+1)L-K\ge 1,\quad
\frac{2rG}{M}\le 1+L-K,\quad L-K\ge G(1-L+K)
\]
give \(t\le T(u)-k\), \(u+k\le(t+1)T(u)\) and \(tG\le\sigma(u)-k\).
If \(tG\le T(u)-k\), use the first known-prime lift. Otherwise the last test yields \(t>2u-\sigma(u)+k\), giving \(u+k\le T(u)+t\) for the second lift. The arithmetic lemma supplying the two strict index bounds is checked. [Fresh-prime bounds](FreshPrimeBudget.lean) · [Original palette derivation](../six_distinct.md)

For a fixed divisor-sum product \(F\), an open prime \(q\) with odd final exponent contributes \(q+1\) as a divisor of its local divisor sum. Testing the palette conditionally with \(\gcd(2m,F(q+1))\) then excludes this odd branch if the enlarged modulus passes the palette budgets. The surviving exponents advance by two. No general 30-minute replay estimate for these eight supports follows from the capped probes.
