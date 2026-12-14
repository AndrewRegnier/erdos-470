# A free carry and a localized obstruction at arbitrary excess

Let N=U p⁴ q² be odd weird with every proper divisor deficient, p<q primes,
p,q coprime to U. Use s=σ(U), d=2U−s, E=dp−2U, e=σ(N)−2N.
Write H for the number of missing integers in [0,s] among the sums
of distinct divisors of U, allowing U itself. If E>0 and p≥1000(d²+E²), then

    H > (p/1000) min(1,d/E).

This improves the dependence on the two deficiencies in fourdigits.md.
In particular, for any primitive odd weird N=U p^h q^a with p<q
and both powers exact, if U≥10⁶ and N>10⁶ U^(26/3), then

    (h,a)=(4,2),      H > U^(14/15)/500.

There is no bound on the excess, support or least prime. These are
necessary conditions. No universal upper bound contradicting them
is proved here. This is an ordinary proof for review.

## Reduction

By primitivepair.md and fourdigits.md the exceptional size forces
the stated pair and the hypotheses above. Under those hypotheses
the earlier arithmetic gives d≥5, s=dp−E−d, E≤d² and

    dp²/(2E)<q<dp²/E,    .9qp³<e<s(p⁴+p³+p²+p+1).

For the size consequence note E<p, and d≤2U^(1/18) and E<U^(1/6)
in the exceptional range. Thus p<3U/d and q<2Up/E, giving
N<2916 U⁹/(d⁶ E²). Hence d³E<U^(1/6), so
max(d,E)≤(d³E)^(2/5)<U^(1/15), using E≤d². The claimed
consequence follows since p>2U/d.

## Vary the carry

Write α=q/p², I=[ceil(p/8),floor(p/4)] in integers, n=floor(dp/2).
Choose b₀,b₂ independently uniformly in I, b₁ uniformly in [0,n−1]
and k uniformly in [0,d−2], all independent. Seek

    e=x₀+qb₀+p(x₁+qb₁)+p²(x+py+p²z+qb₂).

Take x₀ the least nonnegative residue of e−qb₀ modulo p and
t=(e−qb₀−x₀)/p. Take x₁ the least nonnegative residue of t−qb₁
modulo p and put u=(t−qb₁−x₁)/p−qb₂. Put x=(u mod p)+pk.
Divide (u−x)/p by p with remainder y and quotient z. In particular

    y=(floor((t−qb₁−pqb₂)/p²)−k) mod p,
    z=floor((t−qb₁−pqb₂−p²k)/p³).

All coefficients are in [0,s]. Indeed s≥(d−1)p, and for z the total
subtracted from e before dividing by p⁴ in the floor formula is

    x₀+qb₀+pq b₁+p²q b₂+p³k.

This is between qp³/8 and .3qp³ by d/p≤.001 and d/q≤.001.
Therefore z≥0, and z<s+2s/p−q/(8p)≤s by q>16s.
If every coefficient is attainable, the eight distinct scales use
disjoint proper divisors of N and realize e. Complementation then
realizes N, impossible.

## Point probabilities

Each of b₀,b₂,x₀,x has maximum point probability ≤9/p. For x,
condition on all choices except b₂ and use invertibility of q modulo p.
For b₁ the bound is 1/n, and for x₁ it is ≤1/p+1/n by the same
invertibility. Together these six contribute at most 40H/p to
the probability of any missing value.

For y fix b₀,b₂. As b₁ varies, the real expression inside the floor
has slope −α. For y to equal a specified residue, the expression
must lie in one of the intervals of length d−1 starting at that
residue modulo p. There are at most nα/p+3 such intervals meeting
the range, each allowing ≤1+d/α indices, and each index then
permits at most one k. Since n≥dp/3, α>d/(2E), E≤d² and α≤d,

    Pr(y=y₀) ≤ (nα/p+3)(1+d/α)/(n(d−1)) ≤ 50/p.

For z fix b₀,b₁,k. The slope in b₂ is −α, so each value has
probability ≤9(1+1/α)/p ≤27 max(1,E/d)/p.
The union bound over all eight coefficients proves the result.

## A localized alternative

In fact if H≤p/1000 then α<1, since otherwise the last probability
is at most 18/p. Some fixed b₀,b₁,k has at most .09|I| choices of
b₂ failing at the first seven coefficients, by averaging. For these
fixed parameters the z values run through an integer interval J
of length (cardinality) at least α(|I|−1), contained in

    [e/p⁴−.3αp−1, e/p⁴−αp/8].

Every interior value occurs at least floor(1/α)≥1/(2α) times.
Every attainable z must occur only among the failed choices.
Consequently at most 2+.18α|I| values of J are attainable.
As α|I|>dp/(18E)>200, at least 80 percent of J is missing.
This gives a concentration test even when the total hole count is small.

## Controls

carryholes.py and carryholes.log use six synthetic arithmetic inputs,
without assuming actual divisor sums or primality of the two bases.
They enumerate the exact y marginal for one fixed outer pair per case
using a difference array, check the z marginal for one fixed triple,
and check 12,000 seeded expansions and coefficient ranges. These
controls do not prove the general estimates or certify a weird example.
