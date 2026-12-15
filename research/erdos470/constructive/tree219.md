# Run 219 — A growing-rank obstruction for squarefree half-gap violations

Write I(v)=σ(v)/v, D(v)=2v−σ(v) and G*(v) for the maximum successive
difference of the proper-divisor subset sums. Let X be a divisibility-minimal
odd squarefree deficient violation G*(X)>D(X)/2. Its least prime P tends
to infinity. Choose any offending proper digit b with step

    g=b−∑_{d|X,d<b}d > D(X)/2.

Set z=X/b, r=ω(z) and p the least prime of z. Then **r≥P+1** for large
P. More precisely, for any fixed ε in (0,1), either

    r > (1−ε)P²/(2 log P)

or the product u of all primes of X below p satisfies

    u<p,   2P≤D(u)<2r,   I(u)→2,   log p>log u ≫ P^(2+c) log P

for an absolute c>0. In the second case every prime of b/u exceeds
p²/(2r+1). Nothing here rules out arbitrarily large cutoff rank.

## Charge and the small-p case

As in [Run 207](half207.md), W=∑_{d|X,d<b}d/b<1 and I(X)>2−2/z.
Squarefreeness gives gcd(b,z)=1. For each t|b, t>1, charge d=b/t.
Also charge d=pb/t when t>p. These lists are disjoint, so

    p ∑_{t|b,t>p} 1/t < δ=2−I(b) ≤ 2r/p+2/z.                  (1)

The upper bound follows from I(b)=I(X)/I(z) and
1/I(z)≥(1−1/p)^r≥1−r/p (if r≥p the bound is trivial).

Assume r≤(1−ε)P²/(2 log P). If p≤P^10, every product of eleven distinct
prime divisors of b exceeds p. Their reciprocal sum is below 1/P by (1).
Let A be the sum of reciprocals of the primes in b. If A≥20/P, ordered
sampling without replacement gives the elevenfold elementary symmetric
sum at least (A/2)^11/11!, since each prior draw removes at most 1/P of
the available mass. Thus log I(b)≤A=O(P^(−1/11))=o(1/log P). We get
I(z)≥2−o(1/log P), impossible. Indeed the primes in [P,(1−ε/2)P²]
outnumber r by the prime number theorem, and the index of their product
is at most

    ∏_{P≤t≤(1−ε/2)P² prime} (1−1/t)^(-1)
      = 2 + log(1−ε/2)/log P + o(1/log P).

Here the usual prime number theorem with its classical error gives
the needed Mertens precision by partial summation. Consecutive primes
maximize index at fixed rank. Hence p>P^10.

## A near-perfect prefix

Put M=2r+2. From (1), pδ<M≤P² for large P. No divisor of b can lie
in (p,p²/M]. Let u be the largest divisor of b below p. Every product
u t with t|b/u, t>1, exceeds p. By (1),

    I(b/u)−1 < δu/p,    I(u) > (2−δ)/(1+δu/p) → 2.

If t is a prime of b/u below p, then ut>p²/M, so t>p/M.
There is a divisor y of u with M<y≤M√p. In fact at most one prime
of u exceeds √p, and deleting it leaves index tending to 2.
The remaining product exceeds M, since an integer ≤P² with all
primes ≥P has index tending to 1. Stop a partial product just after
it first exceeds M. But p<yt≤M p^(3/2)<p²/M, a contradiction.
Therefore u is precisely the prefix on primes below p.

Now (1) directly gives I(b/u)−1<δ/p, and every prime of b/u exceeds
p/δ>p²/(2r+1) whenever z>2p. As u≤p−2,

    D(u)<δu(1+2/p) < (2r+2p/z)(1−4/p²).

The prefix u is composite. Its proper sums have the first gap P−1
after the digit 1. Thus minimality gives D(u)≥2(P−1), and
D(u)≡2 mod 4 improves this to D(u)≥2P. In particular r≥3 for
large P, whence z≥p³. The right side of the last display is then
strictly below 2r, proving r≥P+1 and justifying z>2p. Finally
log D(u)=O(log P) lets the [shifted-prime estimate](audit218.md)
apply to u with least prime P, proving the claimed size bound.

## Exact finite search

[Serial WSL code](tree219.py) and [ledger](tree219.log) check all
odd squarefree simultaneous deletion floors of exact rank 4–7, with
no size bound. There were respectively 1, 1, 20 and 2197 such inputs.
The maximum G*/D was 1/3, attained by 1155 and 815634435. There
was no G*>0.45D on this floor-restricted set. A ratio above 0.45
alone does not imply the floor condition.

For X=Cq with q largest prime the required strict floor is
q=⌊2C/D(C)⌋ with nonzero remainder. Equivalently q²D(X)<2X
for a deficient input. As this then holds for all smaller primes,
the largest test suffices. To enumerate C, extend a deficient
prefix by larger primes preserving deficiency. With j≥2 primes
remaining including q, pack the j least available consecutive
primes. Their first j−1 maximize I(C) and the last minimizes q.
If the packed bounds fail I(C)>2−2/q, all later starts fail too.
With j=1 use exact division and trial primality. Sort every proper
divisor list to check the largest step directly. Run with
`python3 tree219.py 7`. This is a single implementation. Together
with the lower cutoff exclusions in [Run 207](half207.md) it excludes
any squarefree half-gap violation through rank seven by passing to a
minimal divisor. The asymptotic argument is a written proof.
