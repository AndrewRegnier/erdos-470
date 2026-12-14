# Quantitative errors when truncating at a prime cutoff

Write m_y for the entire part of n supported on primes ≤y. Denote
upper natural density among positive integers by d*. The following
estimates hold for either parity together, hence also after restricting
the events to odd numbers. As P tends to infinity,

    d*{m_P deficient, n nondeficient} ≤ P^(−1/2+o(1)),
    d*{m_P not pseudoperfect, n pseudoperfect} ≪ 1/log P.

Consequently, with B(P) the density of integers with odd weird m_P,
the natural density ρ of odd weird integers exists and satisfies

    B(P) − O(1/log P) ≤ ρ ≤ B(P) + P^(−1/2+o(1)).

Here B(P)=∏_{p≤P}(1−1/p) times the sum of 1/m over odd weird
P-smooth m. These are rates of approximation, not bounds on B(P)
itself. The first estimate also bounds the total density of integers
having an odd weird divisor but no P-smooth nondeficient divisor,
after restriction to odd integers. The results strengthen the
[qualitative truncation](../smooth_core_reduction.md). This ordinary
argument uses classical prime estimates and does not require a prior
existence theorem for weird density.

## Prime probabilities

For finitely many primes the independent law Pr(ν_p=a)=(1−1/p)/p^a
gives natural densities by CRT, with geometric tails to remove any
exponent truncations. For Z_y=∑_{p|n,p>y}1/p, the j-th moment of
ordered distinct products of these reciprocal weights is bounded
above by (∑_{p>y}1/p²)^j≤y^(−j) for integer y, even at every finite
counting cutoff. This follows by counting multiples of each product.
On Z_y≥t, the ordered sum is at least ∏_{i<j}(t−i/y) if positive,
by extending one tuple at a time. See [ordered moments](../progression_density.md).

## The deficient contribution

Use integer P, natural logs and D=log P. Except on a set of upper
density smaller than every fixed inverse power of P, we have

    Z_P ≤ D²/P,      ω(m_P) ≤ D².

For the first assertion take j=floor(D) in the moment bound. For
the second use E[2^ω(m_P)]=∏_{p≤P}(1+1/p)≪D. Put m=m_P and
I=σ/id. If I(m)<2≤I(n), saturation gives
0<2−I(m)≤2Z_P, so m≥H=P/(2D²). For each prime p in m with
preceding full prefix u, deficiency gives

    1/(2u) ≤ 1−I(u)/2 ≤ D²/p + D²/P ≤ 2D²/p.

By the [complementary interval selection](splitlift.md), choose
m=Vw with coprime parts such that

    V≤√H,     V w/rad(w) ≥ √H/(4D²).

Indeed for each p^a choose either [0,(a−1)log p] or the point
a log p. The resulting sum intervals have endpoints log V and
log(Vw/rad(w)). At each step the two copies of the preceding union
are separated by at most log(p/u) if separated at all, so all gaps
are at most log(4D²). Take the point at or immediately below log √H.

For fixed w, I(V) is confined to an interval of length ≤1/H.
Its denominator is ≤√H, so there are at most two distinct values.
Each has P^o(1) possible V by the elementary decoding in
[starfourier](starfourier.md). Every nonunit divisor of V is
deficient, so its reduced index denominator has a least prime factor
which must divide that divisor. Record its full exponent and divide
out the corresponding index. This determines V from its index and
an exponent list of sum O(D) and length O(D/log D) by the factorial
bound. Counting compositions gives exp(O(D log log D/log D)) lists.

The density for a specified m is ≤1/m. Set α=1−1/√D. The selection
implies 1/V≤(4D²/√H)^α (w/rad(w))^α. Summing over w costs only

    ∑_{w P-smooth} (w/rad(w))^α / w
      = ∏_{p≤P} (1+1/(p(1−p^(−1/√D)))) = exp(o(D)),

since 1/(1−exp(−x))≤1+1/x and ∑_{p≤P}1/p=O(log D).
This proves the first estimate. Summing the core probabilities is
legitimate by the finite-prime valuation law, even for infinitely
many possible exponents.

## When representability changes

Set N=floor(log₂ P), m_j hereafter meaning the part through **2^j**,
and S_j=log₂ σ(m_j). If the P-part is not pseudoperfect but n is,
none of these earlier parts is pseudoperfect. For k=n/m_j, all
proper divisors divisible by k are k times proper divisors of m_j.
Thus any representation of n must use a positive multiple of k
in weight from the other divisors. Their total is σ(m_j)(σ(k)−k).
Consequently I(k)≥1+1/σ(m_j), and

    Z_{2^j} ≥ 1−1/I(k) ≥ 1/(σ(m_j)+1).

Let C_i count distinct primes of n in (2^i,2^(i+1)]. If C_i≤i²
for every i≥j, then Z_{2^j}≤2^(−j)(2j²+4j+6)≤12j² 2^(−j)
for j≥1. Hence

    S_j ≥ j − 2 log₂ j − 5.                                  (1)

For any i≥1 the event C_i>i² has probability O(2^(−i²)),
uniformly at every finite counting cutoff. Indeed the mean of 2^C_i
is at most ∏(1+1/p)≤exp(1) over that band by counting multiples.
Bad bands i≥N therefore cost o(1/N). To deal with earlier bad bands
we need a survival estimate.

## A stopped sum

Work under the independent prime law through 2^N. Conditional on
all valuations through 2^k, 1≤k≤N, write S_k=x. The probability
of satisfying (1) throughout k≤j≤N is

    ≪ (x+k+1)/N.                                               (2)

To prove this, the expected increment from k to j is j−k+O(1)
uniformly. The log of m contributes ∑ log₂ p/(p−1) on the band,
by Mertens' prime sum ∑_{p≤y}(log p)/p=log y+O(1). The additional
expected log index is bounded by a constant times ∑1/p². Subtract
the deterministic conditional means from S_j to get a martingale
starting at zero. Stop at the first failed (1), or at N if none.
Call this time τ, and the event of no failure A. At failure the
centered value is at least −x−C−2 log₂ τ, since S is nondecreasing
and (1) held one step earlier. At failure at k the centered value
is zero. The mean at this bounded stopping time is zero by summing
the independent centered increments multiplied by the indicators
of having reached each step.

For k≤N/2, the event S_N≥2N has probability bounded below by an
absolute c>0 for large N. Indeed split (2^(N/2),2^N] into four
equal intervals on the log scale. Each independently contains at
least one dividing prime with probability bounded below by Mertens'
product theorem. This event and A are increasing in the independent
valuations, so their intersection has probability ≥c Pr(A).
Positive association follows by induction on coordinates from the
nonnegative covariance of two increasing functions of one variable.
On A we have S_N≥N−2 log₂ N−5. Therefore the contribution on A
to the centered expectation is at least
(cN−2 log₂ N−C−x) Pr(A). Combining both contributions gives

    N Pr(A) ≪ x+1+E[log₂ τ].

Here the log N term is absorbed for large N. First bound log₂ τ by
log₂ N. Applying this preliminary estimate at every horizon j≥2k
gives Pr(τ>j)≪(x+1+log j)/j for j<N. Summing these probabilities
with weights log₂(1+1/j)≪1/j beyond 2k yields
E[log₂ τ]≪x+1+log(2k). This proves (2), trivially also for k>N/2.

If no bad band occurs, use (2) from k=1 and average S_1. If the
last bad band is i<N, use (2) from k=i+1, retaining only the
condition C_i>i² on the past. We may drop all future conditions
except (1). The resulting total is bounded by

    O(1/N) ∑_{i≥1} E[(S_{i+1}+i+2) 1_{C_i>i²}] = O(1/N).

Indeed E[S_j²]=O(j²) by independence and
∑_{p≤2^j}(log p)²/p=O(j²), using the geometric second moment
and σ(p^a)≤p^(2a) for a≥1. Apply Cauchy–Schwarz and the bad-band
estimate. Every condition retained through N uses finitely many
primes, so the CRT law applies. The omitted infinite tail already
has a uniform finite-cutoff bound. This proves the second estimate.

## Consequences and checks

Pseudoperfection and nondeficiency persist under multiplication.
Weirdness is the difference of these two indicators. Thus both
disagreement directions have the indicated bounds, and limsup
and liminf of the odd weird frequency agree by letting P grow.
The same argument works in each fixed residue class using the
CRT law with that condition. No part forces B(P) to vanish.

[cutoffrate.py](cutoffrate.py) checks the crossing inequalities and
interval choices through 25000 and exact stopping and association
identities on a finite Bernoulli model. [Output](cutoffrate.log).
These controls illustrate the steps and do not verify the asymptotics.
