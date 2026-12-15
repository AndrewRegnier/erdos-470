# Run 224 — Independent review of higher exponents and mixed supports

Both [higher223](higher223.md) and [mixed223](mixed223.md) pass
written review. The first conclusion is an exclusion **outside**
the relative fringe. The second is a construction of primitive
abundant integers with large actual excess. Neither is a solution
of the corresponding unrestricted weird-number problem.

## Higher exponents

The restriction to a minimal abundant full-power subproduct preserves
the exponent set. Any perfect divisor would scale to a representation
of the original integer. Thus all proper full-power subproducts are
deficient. In particular the index before the largest full power is
less than two, giving E/N<2/(Q−1). This argument does not assume that
deleting a single copy of Q is enough. The radius and signed error
reduction from [the earlier review](review222.md) uses only complete
powers. Oddness of the signed error for a square follows because every
geometric sum is odd. The resulting quadratic character has nontrivial
2-part and so cannot be cancelled by any character of odd conductor.

For each fixed prime label ℓ dividing an allowed e+1, every receiver
r≡1 modulo ℓ has exactly ℓ−1 order-ℓ classes. A hit rules out this
exponent when the receiver is forbidden. The disjoint sets of receivers
ensure uniqueness of the tuple from its product. With ∑z_ℓ<1, choose
max(1,2∑z_ℓ)<b<2 for the source dyads to stay above P. Then every
tuple modulus is below x^(1/2−ε), and the union modulus of two tuples
lies below x^(1−ε) for some fixed ε>0. Bombieri–Vinogradov with maximum
over reduced residues and Brun–Titchmarsh give the stated two moments.
Repeated coordinates cost only one reciprocal totient in the second
moment. There are finitely many equality patterns. A positive fraction
of primes in each dyad is therefore omitted at every allowed exponent.
There are order log P disjoint dyads, giving positive reciprocal loss.
The upper tail above P^(2+2c) contributes O(P^(−c)) at the assumed
rank. This validates the contradiction for sufficiently small fixed c.

For the list argument a low weighted bad fraction implies a low count
fraction because every weight on a dyad is within a factor two of every
other. The product coefficients have maximum K! and total mass M^K.
The ordinary multiplicative large sieve for primitive characters thus
gives the asserted polylogarithmic count since ηK=6.5>6.14. One must
fix the label set first. All possible choices at a fixed exponent cap
give only finitely many sets.

In the degree argument the d=ℓ−1 characters evaluated at a unit of
order f take each f-th root d/f times. Their Euler factors multiply
to (1−t^f)^(−d/f), giving nonnegative coefficients and ratio at most
d when the exponent is increased by f. Restricting to integers prime
to the fixed small-prime product preserves the convolution. In the
hyperbola partition the terms with a nonprincipal first large variable
cost O(Y^(1−1/d) log^d Y), by periodicity at fixed modulus. Putting the
principal factor last leaves the other variables in a rectangular box
when it is first large. Since their product is at most Y^(1−1/d), the
upper endpoint of the inner interval is at least its lower endpoint.
This gives the stated linear main term using nonvanishing at 1. The
primitive twisted factors have only bounded exceptional conductor
parts besides the squarefree odd part. Removing those bounded factors
by progression splitting and restricting to units by fixed
inclusion-exclusion leaves the classical Burgess power saving whenever
α(h+1)/(4h)<x/d. All inner endpoints in use have length at least
X^(1/d) up to a fixed factor. The logarithmic outer-variable loss
does not remove the saving.

The normalized nonsplit loss is bounded by 2d times the convergent
tail of reciprocal squares since all such prime valuations are
multiples of their order on the positive support. For each fixed
small-prime cutoff the linear asymptotic and dominated convergence
justify taking this limit. The split-prime removal costs at most
2 log(x/z)+o(1), by the fixed progression Mertens theorem and
discarding the upper range (X/log²X,X] at o(1) cost. The strict
budget α∑d<4√e allows x/d>α/4 and 1<x/z<√e simultaneously for
each label with ∑z<1. Hence the cutoff can be taken large enough
to leave positive mass and permit disjoint greedy selection. In
particular 6·1.09=6.54<4√e. The conclusions D>P^1.09/8 and
k≫P^0.04 use the upper bounds 8D on conductor and D≪kP^1.05.

## Central and pooled endpoints

Write e=E/N and λ=em²/(BD). To disprove a uniform O bound one
would have a sequence with λ tending to infinity. Then

    BZ/E = B(D/m+e)/((2m−D)e) = o(1),

where Z=σ(T)−T, N=mT. Also D≪kB is a fixed power of P while
m exceeds every fixed power of P. Thus H=m−D−2B is asymptotic
to m. The [central interval proof](run216.md) up to the proper
scales uses no deletion hypothesis. For k≥2 its upper endpoint
after the separate top is at least (3−o(1))N/Q. For k=1 and p≤H,
the digit T=p^a fits because HZ≥T. The new width is at least
(H+p)p^(a−1)>mp^(a−1), so the top mp^(a−1) fits too. Both are
unused in the proper-scale proper-coefficient blocks. Subtracting
E from this upper endpoint reduces to the sufficient inequality

    (m+B)Z−mp^(a−1) < Dp^a,

which holds because Z≤p^(a−1)(1+1/(p−1)) and p≫m/B.
If k=1 and p>H, saturation yields D=O(1).

A later central failure forces Q>Hp, giving e≪B/m² and bounded λ.
Hence for k≥2 one needs p>H. For bounded k, D=O(k) is enough.
For growing k and D≥2, Q≤1+2/e=o(m²/B) and Q<p². The estimate
H∑1/t>1 follows from ∑1/t≥(D/m+e)/(2+e), since at D=2 the e
term dominates B/m² and at D≥3 the leading term has a fixed margin.
In the [Run 217](run217.md) pooled proof the upper endpoint is
at least (5/2−o(1))N/Q, still larger than 2N/(Q−1). Its lower
endpoint is o(E) by the same λ hypothesis and the O(k²m²) initial
cost divided by N. All other exchanges and the bin count use only
the window and saturation. Thus D≪1+log k, also trivially for D=1.
Since k≤P^(2+c), the conductor is now O(log P), contradicting the
strict budget for every fixed label set. This proves λ=O(1).
Applying the bin count again inside this fringe would be circular.

## Mixed supports

In the construction, P itself need not be 2 modulo 3. It cannot
divide its own geometric sum, and the separate exclusion of the
two possible classes handles its role as receiver from the other
squared primes. All other potential receiving primes in the square
part are 2 modulo 3, so none divide a Φ₃ value. The P-class
exclusions cost O(P^(−0.95)) in reciprocal mass even counting all
integers. The resulting log index is (log 1.05)/2+o(1).

The two initial CRT primes avoid all previous support primes as
receivers. Their size also excludes backward collisions. The
congruences give V≡−1 modulo M and M divides σ(V), preserved by
all later batches. Hence F≡2 and −4L≡(2/s)² modulo M. For each
fixed deficient prefix the permitted fraction ρ has a uniform
lower bound times 1/φ(M), because ∑1/p≤log 2+O(1/P) and the
second-order terms in the log product are O(1/P). The frozen
modulus may be extremely large but is fixed before taking the
next batch scale x. This order of quantifiers is essential.

For each complete dyad the auxiliary prime j is coprime to the
frozen modulus for large x, and the moduli j times that modulus
are within Bombieri–Vinogradov. The finite class multiplicity
is absorbed by taking x sufficiently large. A given q supports
at most five such j. Both j≤x^0.33 and (q+1)/j≤2x^0.88 are
below x, preventing collisions within the batch. The reciprocal
mass of all complete dyads is bounded below by a fixed multiple
of ρ. Keeping even positions loses only half up to O(1/x), so
the positive increment per completed batch proves termination.
The crossing batch starts with a fixed positive deficit. Taking
x large ensures at least three retained factors before crossing,
so C≥x³. The skipped predecessor Q of q exceeds the previous
retained prime, and the new excess exceeds 2D(C). The two cases
at σ(C)/2 give F>Q. The single deletion causing the smallest
index drop is deletion of Q, since Q>p²+p at every squared prime.
The resulting integer C is deficient, proving primitivity. Since
the final index lies between 2 and 2(1+1/Q), the linear mass
has the claimed limit.

I inspected [the finite program](mixed223.py) and verified the
[recorded hashes](mixed223.sha256). The cofactor filter, the two
modulo-eight sign bits, the binary elimination and the update of
the squarefree kernel agree with the stated tests. This is a
source review of a single implementation, without independent
computational replay.
