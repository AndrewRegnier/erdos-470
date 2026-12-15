# Run 244 — Independent audit of Run 243

**Pass.** The two-prime proof in [Run 243](run243.md) needs D≥5
for the joined window and no exponent cap once that lower bound
is known. The simultaneous exclusion of i,j≥4 works for every
positive odd D. I reviewed the written arguments, the local Lean
statements and the saved probe and log without running builds or
computations.

## Terminal and sieve inputs

Including N in the maximization gives E<B at that endpoint by
[Run 237](run237.md). At a proper prefix all powers are even
and every proper divisor is deficient by primitivity and weirdness.
The size bounds in [Run 238](run238.md) give both q≥D+2B and
w≥3(D+2B). Thus [Square243.last](Square243.lean) applies to a
single remaining prime. Its use of Tail239.single forces exponent
one, impossible since q dividing a square would then divide w.
The even-tail variant gets the same contradiction directly.
Oddness of σ(w) gives odd D. For k≥2 the gap bound and corrected
insertion argument in [Audit 240](audit240.md) apply, with floor
exactly one at k=2 since G≥P−1>16. Hence D≤2B−2 there.

For fixed A use the odd primes through A+1 in [Run 240](run240.md).
Every positive exponent of every nontrivial square divisor is even
and ≤A, so the same list, threshold and positive exponent c(A)
work simultaneously. Each least prime is ≥P. The absolute signed
excess bound becomes a lower bound on E for N and on deficiency
for proper square divisors. The [Run 242](run242.md) crossing
estimate takes L=1 and odd E. Its little-oh condition puts
log q₀ below P²/100000 eventually with A fixed and leaves later
failures open.

## Saturation and both powers large

Throughout k=2 we have w>10⁶B⁶ from B≤w^.002 and log w>.029P²,
so q>w/(2B)>500000B⁵. Deficiency at wq² gives
(2w−Dq)(q+1)<D. Since Dq is odd and q>D, necessarily
Dq−2w≥1. Thus d=D(wq^i)=D+(Dq−2w)σ(q^(i−1))≥2.
For positive a,b direct multiplication gives

    (q−1)(r−1) E(wq^a r^b)/(q^a r^b)
      = δ − S(q/r^b + r/q^a − 1/(q^a r^b)),
    δ = Sqr−2w(q−1)(r−1) = 2w(q−1)−(Dq−2w)r.

Abundance implies δ≥1, so r<2wq<4Bq². At (4,3) we have
Sq/r³<4B/q and Sr/q⁴<16B²/q since S<4Bq and r>q.
Their sum is below one. This divisor would be proper whenever
i,j≥4, since its r-exponent is strictly smaller.

## The full window

For D≥5 the strict saturation inequality gives
D(q−1)(r−1)<S(q+r−1). As r≥q+2 this implies
q<1+2S/D≤1+4w/5≤R−2B+1. Write L₀=R−2B.
Before adding scale q^b the covered span is
L₀(1+…+q^(b−1))≥q^b−1. Thus the translates join. The span
after scale q^i exceeds wq^(i−1) since L₀q>w, allowing all
omitted proper tops. This gives the proper C=wq^i window of
radius M=Bσ(q^i). Here d≤Dq^i, M≤2Bq^i, d+2M≤6Bq^i,
3(d+2M)≤C and B(d+2M)<C/2. These and d≥2 suffice for
[Last215.last](Last215.lean) when r≥d+2M.

Otherwise β=(d+2M)/r lies in (1,q^i). Taking q^b≤β<q^(b+1)
gives b<i and y=q^b max(B,⌈β/q^b⌉) in the proper C-sums.
The coefficient is ≤max(B,q)≤R−B and y≤Bβ as B≥2.
Thus d+2M≤ry<C/2. All three gaps ry,C−ry,ry fit the span
C−d−2M. The C-top and r-scaled proper digits are disjoint
from each other and from the starting digits. Coverage reaches
σ(C)−M+ry>E since E=σ(C)−rD(N/r)≤σ(C)−r. Consequently
E<M in both branches, proving the stated cutoff at (2,2).

## Unequal even powers

For i=2 and j≥4, c=2wq²−rd must be a positive integer by
E=cσ(r^(j−1))−d>0. Thus d<2wq²/r<4Bq² and
E>q³−4Bq²>2Bq², impossible.

For i≥4 and j=2 the two positive S terms in the expansion are
bounded by 4B(q/r)² and 16B²/q, and the E term by 2Bq/r.
If r≥16Bq the sum is below 1/(64B)+16B²/q+1/8<1.
Hence r<16Bq. Apply just the window construction at scale q²,
writing M₂=Bσ(q²). Its span is at least

    q²R−2M₂ ≥ (w−6B)q² > wq²/2 > 512B³q² > 2Br².

The full w-sums consist of two copies of the proper sums with
intervening gap D. Thus the r and r² layers have gaps ≤2Br²
and can be added in succession. They are disjoint from the
proper wq² digits. The resulting upper endpoint exceeds σ(wr²)
because R(wq²)−M₂≥(w−4B)q²>S. This uses no wq² top.
Deletion gives E=σ(wr²)−qD(N/q)≤σ(wr²)−q, forcing E<M₂.
Conversely d'=D(wr²)>0 and abundance force 2wr²−qd'≥1,
so d'<2wr²/q<1024B³q². Expanding in q yields
E≥q³−d'>(q−1024B³)q²>2Bq²≥M₂. This proves the exclusion.

## Nonsquare D=2 and the probe

For i+j>2 the proper divisor wqr gives m(q+r+1)<qr, hence
m/q<t/(1+t). For (2,3) and (3,2) use strict deficiency at
(2,2) in the expansion with δ=2δ₂ and S=2m. As δ₂ is positive
even, this gives

    2≤δ₂<(m/q)(t+1/t²)<(t³+1)/(t(t+1))=t−1+1/t.

Thus t²−3t+1>0 and t>1 selects the larger-root branch. At
(3,1), c=2C(1−q)+qσ(C) is divisible by four and positive.
Deficiency at (2,1) gives c(q+1)<d, hence
4(q²+q+1)≤c(q²+q+1)<c+qd=2wr. This implies
2<t²/(1+t)+t/q. For t≤(3+√5)/2<8/3 the increasing right
side is below 64/33+3/q<2. These exhaust the exponent-three
pairs in the previously established list.

The [probe](probe243.py) takes the floor of the zero-excess
threshold plus one. Its strict upper checks on E are equivalent
to the two tail deletions by the prime deletion identity.
The [saved log](probe243.log) reports the stated hits. The
nonsquare bases 35, 65 and 299 are semiprimes with both primes
≥5, hence have actual index ≤(6/5)²<2−2/w. The additional
base deletions use actual divisor sums for w/p. These formal
examples make no assertion of existence with the prescribed S.
