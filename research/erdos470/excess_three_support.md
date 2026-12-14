# Odd weird numbers with excess three require at least eleven distinct primes

Write \(\sigma\) for the sum of all divisors and \(e(n)=\sigma(n)-2n\)
for the excess. If \(n\) is odd and \(e(n)=3\), then \(\sigma(n)\) is
odd, so \(n\) is a square. If \(3\mid n\), removing the proper divisor
3 from the sum of the proper divisors leaves \(n\). If \(3\nmid n\),
the only positive divisor below five is 1, so no subset of the proper
divisors sums to three. Taking the complement shows \(n\) is weird
in this case.

The exact checker excludes \(e(n)=3\) for odd squares coprime to three
with up to ten distinct prime factors. It uses arbitrary-precision
integers and proven primality and factorization through python-flint.
The reported runs used python-flint 0.9.0 with FLINT 3.6.0.

~~~sh
python3 research/erdos470/excess_three_support.py
python3 research/erdos470/excess_three_support.py \
  --min-support 10 --max-support 10 --prime-interval-limit 250000000
~~~

| Distinct primes | Initial supports | Ordinary nodes | Single-unknown-prime nodes |
| ---: | ---: | ---: | ---: |
| 1–6 | 0 | 0 | 0 |
| 7 | 4 | 4 | 0 |
| 8 | 34 | 36 | 98 |
| 9 | 98 | 3,506 | 14,820 |
| 10 | 206 | 7,143,624 | 46,982,913 |

The size-ten run took several minutes. Its largest upper bound for
the next unknown prime was 984,592,322,876,663. The one-prime
interval inequalities below handled these large endpoints without
scanning all primes up to them. The run completed every initial
support without triggering the interval guard.

## Necessary congruences

If \(n=y^2\) and \(q\) divides a prime-power divisor sum
\(\sigma(p^{2a})\), then \((2y)^2\equiv-6\pmod q\). Here \(q\ne2,3\)
because \(\sigma(n)\) is odd and \(\sigma(n)\equiv2\pmod3\).
Quadratic reciprocity allows the residues \(1,5,7,11\pmod{24}\) for
\(q\). They form a multiplicative subgroup modulo 24, so every
prime-power divisor sum also belongs to these residues. A prime of
the support of \(n\) cannot divide \(\sigma(n)\) because it would
divide three. The checker uses these conditions as it assigns
prime powers.

For \(p\ge5\), the congruence \(p^2\equiv1\pmod{24}\) gives
\(\sigma(p^{2a})\equiv 1+a(1+p)\pmod{24}\). It bounds the smallest
allowed exponent at a known prime. If the resulting least allowed
core already has excess greater than three, increasing exponents
cannot reduce the excess. Indeed, for \(p\nmid m\),

\[
e(mp^{a+b})=p^b e(mp^a)+\sigma(m)\sigma(p^{b-1}).
\]

The same formula with \(a=0\) handles a fresh prime. If the least
allowed core is nondeficient and an unknown prime remains, this
formula gives excess at least the divisor sum of the core, which
is greater than three.

If $x$ is squarefree, each prime-power factor of the divisor sum of $x^2$ is $p^2+p+1$, which equals 0 or 1 modulo 3. Their product cannot equal $2x^2+3$ for $3∤x$. Hence an odd weird number of excess three must contain some fourth power of a prime, independently of the number of prime factors. [Lean proof](SquareExcessThree.lean)

## Bounding primes and exponents

The initial support consists of the smallest seven prime divisors,
or all prime divisors if there are fewer than seven. In each position,
the product of the factors \(p/(p-1)\) for the smallest remaining
possible primes bounds the abundancy index from above. This bounds
the initial supports and excludes sizes at most six.

At a later node, let \(m\) be the product of the assigned prime
powers and \(s=\sigma(m)\). Multiply \(s/m\) by \(p/(p-1)\) for each
known prime whose exponent is still unassigned to get \(U=S/M\).
If \(U<2\) and \(j>0\) primes are still unknown, their least prime
\(p\) satisfies \(p<2j/(2-U)\). Indeed their inverse abundancy
factor is at least \(1-j/p\), since the product of
\(1-1/q\) over their primes \(q\) is at least \(1-\sum 1/q\).

Let \(V\) be the saturated index including all unknown primes.
If \(Q\) is the least unassigned prime power, \(k\) is the number
of unassigned powers, and \(p_0\) is a lower bound for their primes,
then \(n\ge mQ\) and

\[
V-2
=V\left(1-\prod_{p^a\ \mathrm{unassigned}}(1-p^{-a-1})\right)
+\frac{3}{n}
\le \frac{Vk/p_0+3/m}{Q}.
\]

Thus any lower bound for \(V\) above two gives a cap on \(Q\),
since \((Vk/p_0+3/m)/(V-2)\) decreases in \(V\). When \(U>2\),
use \(V\ge U\) and assign the least remaining prime power first.
Powers of distinct primes are distinct, so this visits each
possible order of assignment. When all primes are known, a
single-factor upper bound also gives
\(p^a>U/[p(U-2)]\) for each unassigned power. Equality \(U=2\)
is impossible because \(S\) is odd.

## One unknown prime

Suppose \(U=S/M<2\) and one unknown prime \(p\) remains. With
\(D=2M-S\) and \(V=Sp/[M(p-1)]\), abundance requires
\(p<2M/D\). The bound on \(Q\) becomes

\[
(2M-Dp)Q\le Spk/p_0+3M(p-1)/m.
\]

If the least unassigned power belongs to a known prime, this
inequality is linear in \(p\) and improves its lower endpoint.
If the least power belongs to \(p\), then \(Q\ge p^2\), hence

\[
p(2M-Dp)\le C,\qquad C=Sk/p_0+3M/m.
\]

For \(p\le M/D\) this requires \(p\le C/M\). For \(p>M/D\)
it requires \(p\ge 2M/D-C/M\). The checker tests these two short
intervals. The saturated index at the current upper endpoint
provides the cap on the least power for the whole interval.

The least allowed core from the known primes can also improve
the lower endpoint. If its divisor sum is \(s_0\) and its
deficiency is \(d_0\), appending \(p\) would give excess
\(s_0-d_0p\). A value above three rules out \(p\), including
higher exponents.

When the known powers are all assigned, write \(d=2m-s\).
If \(p\le s/d\), appending \(p^2\) gives excess
\(s(p+1)-dp^2\ge s>3\). Together with saturation, the remaining
prime lies in the width-one interval \(s/d<p<2m/d\).
The equation then forces the whole remaining prime power
\(p^a=[s+3(p-1)]/(2m-dp)\), which the checker verifies directly.
