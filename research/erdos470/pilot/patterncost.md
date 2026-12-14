# Sharp count of constrained positions for consecutive-prime extensions

Use the notation of [freepatterns.md](freepatterns.md) with a fixed
primitive weird w of either parity. In that construction, with a slight
change to the last two primes, let K(n) be the least number of proper
divisors outside a simultaneous free set. Then

    log K(n) ∼ (log q)²/log log q ∼ (log log n)²/log log log n.

Here q is the first threshold-crossing prime. This is **specific to these
consecutive-prime extensions**, not all primitive pseudoperfect integers,
and does not apply to the sparse high primes in abundantpatterns.md.
It quantifies the counting obstruction even when every divisor is odd.

Use H,q as in freepatterns.md. If D(Hq)≥AH/10 take h=Hq. Otherwise
take h=Hrs for two successive primes starting above 5q/4. Then
r,s∼5q/4 by PNT. Write d=D(Hq)/H∈[0,A/10). Since
Sσ(H)/H=A+O(1/q), the same recurrences give

    D(Hr)/H = 5d/4−A/4+o(1)<0,
    D(Hrs)/(Hr) = 5d/4+3A/4+o(1).

Thus in both branches D(h)≍h/q and deleting any prime of h returns
below threshold. The same proof of primitivity applies once represented.
PNT gives log n∼q.

## Necessary restrictions

In any representation the top subset must sum to hz, since a deficit
one larger would require negative lower omissions as D(h)<h. Thus
lower omissions total exactly D(h). All free lower positions can be
omitted simultaneously.

Fix small ε,η>0 with 1−η>S/A. Put j=floor((1−ε)log q/log log q).
Take all weights h/c where c is a product of j distinct primes from
[q^(1−η),q) dividing H. The prime reciprocal sum tends to
−log(1−η)>0. In forming ordered products, each successive choice loses
at most j q^(−1+η)=o(1) from this sum. Dividing by j!, the total weight
is therefore ≥ h exp(−(1−ε+o(1)) log q), far above D(h). Each weight
is ≤ h q^(−(1−η)j). Hence K(n)≥q^((1−η)j−O(1)).
Letting ε and η decrease proves the lower bound. The need for positive
reciprocal mass arbitrarily near the log scale of q is essential here.

## Compressing the correction family

Use the band b from freepatterns.md with l=ω(b)∼P/log P.
Only polynomially many of its proper divisors are needed. Keep the
signed-product seed of [rough_pair_digits.md](../rough_pair_digits.md)
and finish all degrees through four. Indeed that seed uses degrees at
most three and gives length >4P². All unused degree-two products fit,
including all pairs from the untouched half of the band, so the length
now exceeds (2P)^3. Finish degree three and then four by the same
comparison. The original radius R≤P^6 persists. The gap G≤4P²
persists as well: every kept weight of larger degree already has enough
smaller retained weights, as checked below, and the original degree-three
replacement argument uses only degree two.

Order the band primes and let Z_j be their first j factors multiplied.
For each 4≤j<l keep a family of degree j products within a factor four
of Z_j. When j≤l/2, delete the last two factors of Z_j and append any
two primes outside Z_j. Otherwise start with Z_{min(j+2,l)} and remove
two factors if j≤l−2, or one if j=l−1, in all possible ways. Each
family through j=l−2 contains ≫l² products. Its total exceeds
4 Z_{j+1} since l²≫P with ratio tending to infinity. Thus every
next retained weight fits. The last family totals ≥lb/(2P).
The selected b weights have polynomial count, radius R and gap ≤4P².
Repeat just these weights at the prefix scales of v=h/b as before.
The correction family is still polynomial in q, and the final interval
reaches beyond D(h) since l/(2P)≫1/log P.

## Sufficient restrictions

Fix ε>0 and set X=exp((1+ε)(log q)²/log log q).
Make all lower weights u d outside the correction family with h/d≥X
free. With λ=(log log q−2 log log log q)/log q, their total divided
by h is bounded by

    S X^(−λ) ∏_{p|h}(1+p^(−1+λ)) = q^(−1−ε+o(1)).

Indeed the product has logarithm O((2q)^λ)=o(log q) by Mertens.
As in freepatterns.md all these choices extend by the correction
interval. At most τ(w)(X+1) plus polynomially many weights are outside
the free set. Letting ε decrease proves the upper bound.

This is an ordinary asymptotic argument. It constructs no odd weird base.
