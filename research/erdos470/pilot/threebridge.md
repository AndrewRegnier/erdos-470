# Three remaining primes after the first failed interval insertion

Put A=2^.5577 and fix ε>0. Let U>1 have every prime factor ≥B, with B
sufficiently large in terms of ε. If

    log U ≤ (4.2 A−ε) B²,

then every odd weird N=U p^h q^a with every proper divisor deficient,
p<q fresh primes and h,a positive satisfies

    N ≤ 10⁶ U^(26/3).

This extends the 4A range in holegrid.md. In fact for
0<d=2U−σ(U)≤2 U^(1/18) under this log budget, the number H(U)
of missing subset sums of all divisors in [0,σ(U)] satisfies

    H(U) = o(U^(14/15)).

The first claim follows from the second by carryholes.md and its cited
reduction, which force d in this range and H(U)>U^(14/15)/500 in a
counterexample. The proof is asymptotic and uses prior analytic
arguments. It gives no effective threshold or exclusion of smaller N.

## The prefix

Use the first failed insertion in holegrid.md. The budget is now
below 6.2 B², so the comparison with the primes through 7B² there
still works. In detail, the full part through B³ has index at least
2−o(1/log B), since log U=O(B²), U≥B and d/U≤2U^(−17/18).
The argument of linearrough.md gives log rad U≥(1−o(1))B².
A budget below 7B² still forces ≫B/log B primes in [B,8B]
since log 7<2 log 8. The auxiliary band [B^1.1,B^1.2] and
subsequent lifts are unchanged. Thus we have a prefix m comprising
full prime powers, with proper sums containing [R,m−D−R],
R=O(B), D=2m−σ(m)>0, and log m≥(1−o(1))B².

If m=U then H(U)≤4R+d. Otherwise write U=mv, with least prime
r of v satisfying r≫m/B. The number of prime factors of v counted
with multiplicity is bounded. As in holegrid.md,

    D ≤ 2m(1−1/I(v))+d/v ≪ B,     I(v)=σ(v)/v.

Hence H(m)=O(B) by adjoining the digit m, and gcd(m,σ(m)) divides D.
Apply the near-abundant divisor estimate of roughglobal.md with
shiftpair.md to obtain log m≥(A−o(1))B². In particular U≤m^(4.2−η)
for some fixed 0<η<.1 depending on ε, and B=m^o(1).

At most three prime factors remain with multiplicity. For one or two
the final-layer proof in holegrid.md gives H(U)≪B U^(3/4).
For clarity, in the two-factor case D≥2 is still needed there.
If D=1, separated.md gives log m≥(2.944−o(1))B² for an odd
almost-perfect m, so log U≥(3·2.944−o(1))B², impossible.

## Three factors

Write v=rtl with r≤t≤l. Thus r≫m/B and l≤m^(1.2−η/2)
eventually. Write s=σ(m)=2m−D. Odd D would make m square,
forcing log m≥(2−o(1))B² by the radical argument at m and
log U≥(8−o(1))B², impossible. Therefore D≥2 is even. We have

    D = s (σ(v)/v−1) + d/v.

In particular r=O(m). If r>s+m^.4, this identity forces three
distinct primes and D=2, since with j distinct primes the right
side is at most js/r+O(1/m) and j≤3. Also r≤3s/2+O(1).

Let X be the full divisor sums of m, with O(B) holes in [0,s].
The full sums of U are the sum of independent copies bX over b|v.
We first treat the obstacle r>s+m^.4.

## At least one useful shift

We claim that either t or l has distance at least m^.3 from the
nearest multiple of r. Suppose both distances are smaller.
From 2≤s/r+2s/t+O(1/m) we have t≤2r+O(1), and t within m^.3
of 2r would give r≤s+O(m^.3). Thus

    t=r+a,   l=kr+b,   2≤a<m^.3,   |b|<m^.3,   1≤k≪m^(.2−η/2).

Set R₀=r+1/2, u=(b+(1−k)/2)/k, w=1/k, W=2+w,
μ=(a+wu)/W. In this paragraph use Z=s+1. Since
(s+2)rtl=s(r+1)(t+1)(l+1)+d, taking logs gives

    2/Z + 2/(3Z³) = ∑ 1/x + (1/12)∑ 1/x³ + o(m^(−3)),       (1)

where x runs over R₀, R₀+a, k(R₀+u). This uses the Taylor expansion
of log((1+y)/(1−y)) and d/(srtl)=o(m^(−3)) since d=O(m^(.24)).

Put Z₀=2(R₀+μ)/W. The exact difference ∑ 1/x−2/Z₀ equals

    [μ²/R₀ + (a−μ)²/(R₀+a) + w(u−μ)²/(R₀+u)]/(R₀+μ)².

It is O(m^(.6−3)), hence (1) gives |Z−Z₀|≪m^(−.4).
But (2k+1)² Z₀ is integral by substitution and (2k+1)²≪m^(.4−η).
Consequently Z=Z₀ for sufficiently large m.

Multiplying (1) by R₀³ after cancellation now yields

    (1+o(1)) [μ²+(a−μ)²+w(u−μ)²]
       = (W³−2−w³)/12 + o(1) = (1+w)²/2 + o(1).

For k≥2 the bracket is ≥a²/2≥2 while the right side is at most
9/8+o(1). For k=1 the three distinct offsets 0,a,b are spaced by
at least two. Their sum of squared deviations is at least eight
whereas the right side tends to two. This proves the claim.

## Bridging the first gap

Choose c in {t,l} as above, δ its distance to a multiple of r, and
j=ceil(r/(3δ)). Then r/3≤jδ≤2r/3 (if δ>r/3 take j=1), and
j=O(m^.7). We show X+rX+cX misses O(m^(−.3)sc) values in
[0,s(1+r+c)].

Take pairs of indices i,i+j in X. For full interval digits at
scales 1 and r, translates by ci and c(i+j) give two grids
of intervals of length s with starting residues separated by
jδ in one direction modulo r. On [c(i+j),ci+rs] each gap
has length O(1), since 2r/3≤s+O(1). Thus O(m) points there
can be missed. Restoring actual X costs O(mB) points per pair,
by counting the at most 2(s+1)H(m) deleted ordered digit pairs
for each translate.

Among indices [0,s−j] only O(B) fail to have both i,i+j in X.
Take indices near the two endpoints and on a mesh of step
floor(rs/(4c)), moving each by O(B) to a valid index within
the range. This is possible as the step is ≫m^.8 and j=o(s).
There are O(1+c/r) pairs. Their displayed intervals overlap,
since cj=o(rs) and cB=o(rs). The two uncovered ends together
cost O(c(j+B)+s). Internal losses total O((1+c/r)mB).
These bounds give the asserted fraction of holes.

## Finishing the layers

For a current sum set with endpoints 0,T and a missing values,
adjoining bX when b≤T+1 costs at most

    (3+2bs/(T+1))a + 2b H(m)

holes in [0,T+bs] by the sparse-translate lemma of holegrid.md.
Thus the fraction of holes stays O(m^(−.3)) through any bounded
number of such steps.

If r≤s+m^.4, start instead with X+rX, which by the same lemma
including the gap term has O((1+r)B+s m^.4) holes, a fraction
O(m^(−.3)) since r≫m/B. In either construction append all remaining
distinct prime scales first. Each is ≤l≪sr. Then append the distinct
products of two factors, smallest first. The first is rt. If r=t
and l>r then r²≤s(1+r+l) since r≤s+m^.4. If r=t=l then
D≥2 and the one-prime index gives r≤s/2+O(1), also sufficient.
For r<t with r≤s+m^.4, rt≤s(r+t) since (r−s)t≤sr.
In the bridged case all primes are distinct and

    2rt=s(r+t+rt/l+(r+t+1)/l+1)+d/l ≤ 2s(r+t)

eventually, since rt/l≤r and (r+t+1)/l=O(1).
After rt, all other two-factor scales are ≤l²=o(srt).
Finally the length already present is s(σ(v)−v)=Dv−d≥v.
This covers repeated factors without duplicating a scale.

The resulting H(U) is O(U m^(−.3))=o(U^(14/15)) because
U≤m^4.2 and .3>4.2/15. This completes the argument.

## Controls and limitations

threebridge.py uses exact rational arithmetic for 12,001 tangent
and variance tests and checks 1,983 paired grids with artificial
holes by bitsets. The previous holegrid.py replay also passed.
The controls do not verify the asymptotic arguments. No Lean
verification or unconditional solution of Erdős 470 is claimed.
