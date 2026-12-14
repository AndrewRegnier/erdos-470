# Small-prime valuations force larger tails

Write N=wh odd with w the full part below B and h supported at primes
≥B. Suppose I(w)=σ(w)/w<2, τ=2/I(w), Y=B^τ and Y/B tends to infinity.
Let e=σ(N)−2N>0. Take a fixed nonempty finite set S of odd primes.
Suppose for each r in S that

    v_r(e) ≠ v_r(2w),     Σ_{r in S} min(v_r(e),v_r(2w)) = o(B/log B).

The second condition is automatic if e or w is polynomially bounded
in B. It also holds with no size bound if every minimum is zero.
Then as B grows

    log h ≥ (C(S)−o(1)) Y.

This uses neither a gap assumption on w nor primitivity or a size
ceiling on N. In fact weirdness is unnecessary. All logarithms are
natural. Here are strict lower bounds on C from [exact integer
comparisons](valuationcost.py).

| S | lower bound |
|---|---:|
| 3 | 1.4142 |
| 3,5 | 1.6817 |
| 3,7 | 1.7817 |
| 3,5,7 | 2.1114 |
| 3,5,7,11 | 2.3338 |
| 3,5,7,11,13 | 2.5661 |

At excess two any fixed odd primes dividing w qualify. For example,
with w=525 and h supported above B this gives log h ≥
(2.111439…−o(1)) B^(525/496), since σ(525)=992.
Here 525 is only a proposed initial part, and existence of such
a tail is unknown. The first three primes also qualify for w=1
if 105 divides e, even if e is very large. This last conclusion
improves the general [rough estimate](shiftpair.md) in that sector.

## Local exponent cost

Let M be the product of S. For a unit a modulo M define c(a) as
the first positive j for which 1+a+…+a^j is coprime to M. Such a
j exists, e.g. j+1 a prime larger than max S, by multiplicative
orders for a≠1 mod r and direct summation otherwise. Let C(S) be the
geometric mean of c over the units. In particular C({3,5,7}) is

    (2^16 4^14 6³)^(1/48).

Since h is coprime to M for large B, the unequal valuations give
v_r(σ(N))=min(v_r(e),v_r(2w)). Each prime p in h at exponent
below c(p mod M) uses at least one unit of one such valuation by
multiplicativity. The combined log-index contribution from these
exceptions is o(1/log B), as each is bounded by log(B/(B−1)).
This gives a finite check too. At excess two with 105 dividing w
there can be no such exceptions at all.

## Optimizing the size

Set X=C(S)Y, λ=1/(X log X), and u(p)=log(p/(p−1)). Since
I(h)>τ, the local costs give

    log τ ≤ λ log h + Σ_{p≥B} (u(p)−λ c(p) log p)_+ + o(1/log B).

On one unit class of cost c, the positive terms stop at
(1+o(1))X/c by monotonicity and u(p)=1/p+O(1/p²). This endpoint
exceeds B eventually. By the prime number theorem for fixed
progressions with classical remainder and partial summation the
contribution is

    [log(log(X/c)/log B) − 1/log X]/φ(M) + o(1/log X).

Indeed the saturated reciprocal sum gives the first term, and
λc times the log-weighted prime count gives the second. Changing the
endpoint by a relative o(1) costs o(1/log X). Expand the logarithm
as log τ + (log C(S)−log c)/log X + O(1/log² X). The linear
corrections cancel on averaging, giving the claim.

## A constraint at the minimum size

For fixed deficient w, if log h ≤ (1+o(1))Y, then every bounded
positive excess must eventually equal 2w. For each fixed odd prime
r a discrepancy would give C({r})>1 (the class −1 costs at least
two). Also a discrepancy at 2 would bound v₂(σ(N)), so all but
boundedly many tail exponents would be even. The same calculation
with constant cost two gives a contradiction. Thus among finitely
many possible e only 2w can persist. This leaves the exact equation
σ(h)=τ(h+1) and growing excesses open.

[Replay](valuationcost.log) compares the class tables by CRT tuples
and a separate geometric recurrence, and checks the exception count
on 582 odd abundant integers below 300000 with a discrepancy among
3,5,7. No effective threshold, Lean proof or independent mathematical
review is claimed.
