# Run 227 — Independent audit of the thin-block argument

[Run 226](dense226.md) passes written review for both target
statements. Take the coverage radius B to be a nonnegative integer
and the missing target e to be a positive integer. The seedless
convention uses the digit 1. This audit does not certify any
additional application to a post-descent tail.

## Multiset input

I checked [Bringmann–Wellnitz, Theorem 4.2](https://arxiv.org/html/2010.09096#S4.Thmtheorem2)
and the density and almost-divisor definitions. With n entries,
maximum multiplicity μ, maximum value x and total U, the tests and
radius are

    n² ≥ 1699200 log(2n) log²(2μ) μ x,
    #entries outside multiples of d > 42480 log(2μ) μ U/n²   (each d>1),
    radius = 169920 log(2μ) μ x U/n².

For h′=h−j+1 and H=R−2B we have H≍m, n=h′H, μ=H, x<2X,
U≍mhX and μ U/n²≪X/h. Every d>1 divides at most one of
the distinct prime values. Thus at least (h′−1)H entries lie
outside its multiples. Both tests follow from

    m h² / X ≥ K log(2mh) log²(2m)

for a sufficiently large K depending on the comparability constants.
This slightly sharper sufficient condition explains both the cubic
logarithm in the main statement and the single logarithm when m=1.
The radius divided by U is O(X log(2m)/(mh²))=o(1).

For each prime a, choosing any number of its H copies encodes
one attainable coefficient between B and R−B after translation.
Different scales use disjoint digits by coprimality. At each reserved
prime the diameter exceeds that prime, so the scaled copy and the
original merge, multiplying the radius and diameter by 1 plus the
prime. All resulting scales omit a block prime. The resulting L
is O_j(L_j) and negligible compared with the initial mass ≍_j mhX^j.
After insertion of any further scales the diameter equals cumulative
mass minus 2L. Thus it is at least half of the mass of any collection
of processed scales, even if some already occurred in the initial
window. No second copy of a used scale is needed.

## Extension to the two targets

The coefficient sums have endpoints 0 and R and spacing at most
G=max(1,B). The initial diameter pays G(2X)^j since G=O(m) and
h tends to infinity. For the missing target, the count test gives
J≤h/8 eventually. The degree-i mass divided by G(2X)^(i+1) is
at least a constant times

    m/(GX) · (h/(2i))^i.

The power increases for j≤i≤h/8, so the spacing hypothesis pays
for every next degree. At degree J the upper endpoint exceeds e
since X^J≥2e and the binomial coefficient grows. This argument
does not involve Q.

For the actual excess, deletion of the full Q-power gives
I(N)<2Q/(Q−1). For z≥(2X)^j and u=T/z, the absent-prime exchange
has (2X)^i≤d<(2X)^(i+1), so each image divided by z lies strictly
between 1/(2^(i+1)X) and 1. In the present-prime exchange,
X^(i−1)≤t<X^i gives ratio at least 1/(2^i X) and strictly below 1.
The images divide T even if t shares prime factors with z, since
zt divides T. Within either construction different selected subsets
give distinct images. Both satisfy j≤i≤j+log Q/log X≤r/8 eventually
for r≥h/2. The same increasing-power bound gives earlier mass
≫_j mz h^j/X, enough for Gz.

For u<X the h scales T/a are earlier and supply mass ≥hRT/Q,
which dominates E. The same mass is available at exhaustion.
For j>2 and X≤u<X^(j−1) the scales T/d with d a product of j−1
block primes supply ≫_j N(h/X)^(j−1). This last step uses the
extra Q condition explicitly. In each stopping argument E≥L and
the mass exceeds 2E eventually, so the upper endpoint suffices.

## Scope

The unscaled-prime obstruction is valid for 0≤θ<1/2 by the stated
pigeonhole argument. For post-descent applications a missing e
does not by itself imply a sparse band. Besides the density and
spacing tests, one needs the logarithmic count test and e large
relative to L_j. For example near X=m the displayed density test
still costs h²≫log³ m even if h grows with the least prime.
