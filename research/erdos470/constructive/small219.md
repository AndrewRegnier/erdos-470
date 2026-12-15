# Run 219 — Shorter initial windows from progressions in the holes

Let m divide N=mT with T>1 coprime to m. Write S=σ(m), R=S−m.
Suppose proper m-sums cover [L,R−L], and let H be the integers
in [0,S] missed by subset sums of the full set of m-divisors. The following
rule uses the full unscaled block. It applies at arbitrary rank.

## A finite progression criterion

Choose two distinct primes a<b dividing T and put δ=b−a. Suppose H
contains no arithmetic progression of length c≥2 with step δ. Set

    d=L+c−1,     j=max(2L+c−1, 2d+ceil((a−S−1)/δ)),
    B=aj+dδ,    M=S+R(a+b).

If cδ≤S+1 and j≤R, the full m-block and the two proper m-blocks
at scales a,b cover **[B,M−B]**. Thus every actual excess E=σ(N)−2N
in this interval is repaired. All digits are distinct proper divisors
of N by coprimality. To continue the large-jump argument from
[Run 209](run209.md) use initial width M−2B+1, insert only the
remaining two tops ma,mb when they fit, then test the same growth
and final conditions as there. The top m is already included.

Fix j≤h≤R. Coefficients h−i and i at scales a and b are attainable
for every L≤i≤h−L. The target ah+r is covered if at least one
residual r−iδ is attainable in [0,S]. For each group of c consecutive
choices starting at i, the interval

    [(i+c−1)δ, iδ+S]

of r is covered by the assumption on H. These intervals meet or touch
by cδ≤S+1. Thus we cover [ah+dδ,ah+(h−d)δ+S]. Consecutive h
intervals meet by the definition of j. At h=R the upper endpoint
reaches M/2. The required inequality is S+(R−2d)δ≥0, true since R≥2L+c−1 and (c−1)δ≤S.
Reflect by complementation within these three blocks to finish.

## Two odd seeds and the small-excess rule

For m=315 or 1155, direct subset sums give R=m−6, L=3,
proper holes 2,R−2, and

    H={2,m−8,m−5,m−4,m−3,m−2,m−1,m+2,S−2}.

For even 2≤δ≤S/2, take c=4 at δ=2, c=3 at δ=4,6,10,
and c=2 elsewhere except δ=m−7,m−5,m−3. These last three
fail the width test. The [verifier](small219.py) checks all steps.

Suppose also T is odd. Then E≡6 mod 12 because 12 divides S
and N is an odd multiple of 3. Every such E in [0,S] is covered.
More generally, any subset of the proper N-divisors outside the
m-block summing to z in [E−S,E] repairs E unless E−z belongs
to H. In particular **any odd sum z divisible by 3 in that interval
suffices**, because no odd hole is divisible by 3. Five distinct
odd sums there suffice since H has only four odd elements. For any
prime t dividing T with t≤E≤t+S, the only possible failures satisfy

    E=t+m+s,    s in {−8,−4,−2,2}.

Thus all tail primes in [E−S,E] on a weird input must fit inside
a single interval of length ten with four specified offsets.

## Sharp twin-prime start on these seeds

For δ=2 set j₀=max(4,ceil((a−S−1)/2)). If the preceding general
j≤R−3 then **B can be replaced by aj₀**. For 4≤h≤R−3, the
proper scaled coefficients h−i,i can be used for all 0≤i≤h
except 2,h−2. We claim the entire interval [ah,bh+S]. For target
ah+r it suffices by reflecting i to h−i and complementing the
unscaled block to treat 0≤r≤S/2+h≤S−6. Unless r is a hole use
i=0. At r=2 use i=1. Otherwise r is in the central cluster
[m−8,m+2]. The following four allowed indices suffice.

| h | indices |
|---|---|
| 4 or ≥7 | 0,1,3,4 |
| 5 | 0,1,4,5 |
| 6 | 0,1,3,5 |

Each residual r−2i is far from the two endpoint holes. The central
cluster has only three even holes, and the four odd holes have
successive gaps 4,2,4. None of the three rows gives that pattern.
Thus at least one residual is attained. Consecutive h intervals
touch from j₀ on. The interval at h=j contains its counterpart
in the general argument, proving the smaller radius by reflection.

## Exact controls

| m | a,b | Run 209 radius | progression bound | twin bound | exact radius |
|---:|---|---:|---:|---:|---:|
| 315 | 641,643 | 112184 | 12832 | 5128 | 5128 |
| 1155 | 2309,2311 | 1360010 | 32338 | 9236 | 9236 |
| 315 | 631,643 | 21493 | 5727 | — | 1592 |
| 1155 | 2339,2351 | 247973 | 25777 | — | 9359 |

The exact radius is one above the largest hole in the lower half of
the indicated three-block sumset. Run 209 uses proper blocks initially.
All comparisons here concern local coverage. They do not assert
that every tail starts with a suitable prime pair or that every
smaller actual excess is covered. The [serial WSL log](small219.log)
uses one bitset implementation and the theorem is a written proof.
Run python3 small219.py with assertions enabled. See [hashes](small219.sha256).
