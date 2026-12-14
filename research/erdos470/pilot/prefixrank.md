# Exponential growth of the reduced denominator in the prime count

Suppose n is odd and weird and every proper divisor is deficient.
Write d=ω(n), e=σ(n)−2n, K=n/gcd(n,e), L=ceil(log₂ K). Then

    d < 4096 L.

In particular the reduced abundancy denominator of a least possible
odd weird number exceeds 2^(d/4096−1). This improves the quadratic
dependence on L in [exchange](exchange.md) for large L. It does
not improve the order of the separate bound on log n. It concerns all
excesses, but is weak when gcd(n,e)=1, including at excess two.

The idea is to make a short interval from independent local sums and
repeat it at all divisors of an initial segment of n. The latter
operation requires no extra identities. All logs below are base two.

## Reserve two parts

Suppose d≥4096L. By [prime deletion](../PrimitiveExcess.lean) and
the preliminaries of exchange, L≥2, every full power p^a is below K,
e≥n/K, e<2n/p^a, and fewer than L+2 exponents are odd. For local sums
S_p=σ(p^a)<3K/2 we can discard at most L+2 sources so the remaining
sums jointly divide n. Indeed for b=σ(n)/gcd(n,e)<3K the total
excess of their prime valuations over those in n starts at Ω(b).
Delete a contributing source at each positive excess until none remain.

Let B be the shortest prefix of full powers in increasing prime order
with B≥K². It exists since n≥2^d, and B<K³. Discard its bases
and all sources whose sums meet B. This costs at most 6L sources,
since B has fewer than 3L prime factors with multiplicity and the
remaining sums jointly divide n. Discard bases ≤√d and odd exponents
as well. More than 3d/4 sources remain by d≥4096L≥8192.

Sort the survivors by full power. Use the first floor(d/3) as
candidates, and reserve the last floor(d/3) for translation. Let U
be the largest candidate full power. All reserved full powers are ≥U.

## Rank of local sums

Set s=ceil(log(2d+1))≤2 log d. In **every** set of at least d/8
candidates the vectors (v_r(S_p)) over prime columns r have rational
rank at least s. Suppose the rank is smaller. Restrict to columns
r>d^(1/4) and choose a basis of these columns. They cover every row
nonzero on this restriction, since any other such column is a linear
combination. Each column meets at most 4L/log d rows by divisibility
and r^v_r(n)<K for r|n. Thus at most 8L rows meet a large prime.

The product of sums on all other rows has log at most d^(1/4)L,
since at most d^(1/4) primes support it. Of these rows fewer than
L can have a>√d since each such log S_p exceeds √d. There remain
at least d/16 rows with a≤√d. Each value S_p occurs at most √d
times among them, by strict increase in p at fixed a.

Choose a basis of R<s columns on these rows. Projection to the basis
retains all distinctions between rows. The sum of all entries there
is ≤RL. At least d/32 rows have projected coordinate sum ≤R/128
(otherwise the total exceeds RL, using d≥4096L). So at least √d/32
different vectors of R nonnegative integers have sum ≤R/128. But
their number is bounded by

    128^(R/128) (1−1/128)^(−R) ≤ 2^(R/12) ≤ d^(1/6).

This follows by weighting each vector by 128 to the negative of its
coordinate sum. For d>32768 this contradicts √d/32>d^(1/6).
For d≤32768 one can instead use R<s≤17, so the projected sum
bound forces zero. No row is zero since S_p>1 and projection is
injective on the row space. This proves the rank claim.

Choose s independent rows greedily. After choosing p remove it,
the candidates whose sums contain p, and the candidates whose bases
divide S_p. This costs at most 1+2L/log d+2(L+1)/log d per step,
since candidate bases exceed √d. Over s steps this is at most
2 log d+8L+4, less than floor(d/3)−d/8 for d≥4096L≥8192.
The rank claim therefore always supplies a row outside the current
span. No selected base occurs in a selected sum.

## The scaled interval

For each nonempty subset I of selected sources expand

    ∏_{p in I} (S_p−p−p²−⋯−p^a) = 1.

All unsigned terms are distinct across the expansions. Valuations
at selected bases recover every prime power choice. After removing
those powers, the remaining product determines the subset of local
sums by linear independence. Thus no private prime per sum is needed.
All terms divide T=∏ p^a S_p over the selected sources, coprime to B,
and BT divides n. Choosing either sign group by absolute weight in
each expansion gives an interval [A,A+W] with W=2^s−1≥2d and
A+W≤(3U)^s, as in exchange.

For every c|B use a separate copy scaled by c. Coprimality keeps
all weights distinct. The resulting interval is

    [A σ(B), (A+W) σ(B)].

Indeed for every real 1≤z≤B the divisors of B up to z sum to at least
z/(2d), by the truncated divisor bound in exchange. It applies to
any prefix since all preceding powers agree with n. Thus just before
each divisor c>1 the accumulated width is ≥c by taking z up to c
from below. The first scale is 1.

To check size, write f=floor(d/3). Then n≥B U^f,
K≤U^((f−s)/2) since log K≤d/4096 and U≥3,
and (f−s)/2≥s+2 since d≥8192. Consequently
e≥n/K>2B(3U)^s, above the scaled interval as σ(B)<2B.
Also T≤(3U²)^s<U^f, so BT<n and all terms are proper.

## Translation

From the f reserved primes discard those with v_p(T)≥a−1.
Each such prime consumes at least (log U)/2 of log T since a≥2.
Hence at most 6s are lost. The remaining k≥f−6s≥d/4 primes
give binom(k,2)≥6d. Let Q contain their full powers. For each
such prime take c_p=1+v_p(BT)=1+v_p(T)<a. Each starting pair
p^c_p q^c_q is below K²≤B≤W σ(B).

Apply the pair translation proof of exchange with excluded divisor
BT, initial width W σ(B), and m=n/Q. Its truncated bound applies
because m retains the initial prefix B≥K², and each later prime
is below K. To recall the count, for any y from the initial width
to e, grow a starting pair up to Q/(pq) one prime at a time, first
raising its two exponents to one below full. Stop before exceeding y.
At most three pairs yield the same t since only three coordinates
can be partial. The layer t times the divisors of m up to y/t
contributes ≥y/(2d) if y/t≤m. Otherwise t must be final since
each step multiplies by less than K≤m. Then tm=n/(pq)>e/2 by
prime deletion and pq≤max(p²,q²). All these layers are proper,
disjoint for different t, and outside the divisors of BT. Thus the
available weights up to y sum to at least y. Adjoining unused proper
divisors outside BT up to e in increasing order preserves coverage
by taking the left limit at each weight above the initial width.
The interval reaches e, contradicting weirdness.

This is an ordinary proof. It gives no exclusion of all primitive
candidates, and does not apply directly to nonprimitive multiples.

## Controls

[Exact replay](prefixrank.py) · [Output](prefixrank.log).
The example uses the local sums 3·19, 3·61 and 19·367, where the
first has no private prime. Scaling by all divisors of 5·11·17
produces 504 distinct weights and 56 disjoint exchanges attaining
every difference from 0 through 9072. The script also checks 9846
rank parameters near powers of two and replays 243 translation
exponent vectors. These test the mechanisms separately. They do
not constitute a kernel check or an example meeting the hypotheses.
