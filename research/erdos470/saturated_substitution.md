# Replacing the even factor of a weird number

For a positive integer $m$ and odd primes $S$ outside its support, the
index of $n=m∏_{p∈S}p^{a_p}$ is
$$
\frac{σ(n)}{n}
=\frac{σ(m)}{m}\prod_{p∈S}\frac p{p-1}
  \prod_{p∈S}(1-p^{-a_p-1}).
$$
The formula includes $a_p=0$. If the middle product equals the index
of $2^u$, then the index approaches that of $w=2^u m$ from below.
For example $3/2$ is approached by powers of 3, while $7/4$ is
approached by products of powers of 3 and 7. In the latter case one
can test all primitive abundant exponent pairs on the odd side, even
when the even source extends to hundreds of digits.

Given a target ratio $A/B$ in lowest terms, a finite set $S$ realizing
the middle product is unique when it exists. The largest prime of $S$
divides the reduced numerator because it divides none of the factors
$p-1$. It is the largest prime in that numerator. Divide by its
factor $p/(p-1)$ and repeat, requiring each successive prime to
decrease. A repeated prime in the reduced numerator is impossible
since the product of all numerator primes is squarefree. Success at
ratio one gives the unique support. If a dictated prime already
divides the fixed cofactor, include its old prime-power index in the
target, remove it from the fixed factors, and compute the support
again. The calculation stopped on targets with no odd support.

For each resulting support the abundant boundary is covered by finitely
many exponent vectors. From a lower corner, first compare the index
with the free exponents saturated. Prune if the limit is too small.
Otherwise increase all free coordinates until reaching nondeficiency,
then lower them individually as far as possible. The resulting corner
covers its upward set. For every remaining exponent vector there is a
first coordinate below this corner. Fix that coordinate to each allowed
lower value, bound earlier coordinates below by the corner, and repeat
with one fewer free coordinate. A source with ratio $R>2$ gives a
lower bound for each exponent: $R(1-p^{-a_p-1})≥2$ is necessary for
the finite number to be nondeficient.

The experiment used the even source lists described in the abundancy
friends search, with a 420-bit cutoff during reconstruction of the
published prime-index tables. It tested 10,194 distinct source
substitutions. All 355 large primitive abundant candidate tuples
(above $10^{21}$) had subset representations of their excess. The
largest resulting number had 785 digits, and its 552-digit excess
had a representation by 140 distinct proper divisors. For the 78
large-divisor-set checks, an independent pass verified primality,
the full product, the divisor sum, and every divisor in each stored
certificate. The experiment tests these substitutions of catalogued
sources. It leaves other sources and other constructions open.
