# A finite exclusion when every local sum uses both primes

The common-modulus argument excludes the all-mixed case for every
smaller divisor-sum prime. The bounded replay below gives an
independent reciprocal certificate through \(100{,}000\).
[Unbounded exclusion](mixed_common_modulus.md)

Suppose \(n\) is odd, \(3\nmid n\), and \(\sigma(n)=2n+3=q^A r^B\)
with primes \(q<r\) and \(A,B>0\). Suppose also that every full
prime-power divisor \(p^a\parallel n\) has \(\sigma(p^a)\) divisible
by both \(q\) and \(r\). The checker excludes \(q\le100{,}000\) for
all larger primes \(r\), with no size bound on \(n\) or its exponents.

~~~sh
python3 research/erdos470/all_mixed_small.py --max-q 100000
~~~

The run encountered 4,795 primes in the split classes
\(1,5,7,11\bmod24\). The order restrictions left 1,351 requiring
reciprocal estimates. The largest certified upper bound for the
sum of reciprocal bases was below \(0.187\), attained at \(q=11\).
Abundance requires that sum to exceed \(1/2\).
[Exact checker](all_mixed_small.py)

## Orders and the large-base bound

Every length is prime. Some bases have length \(q\), with
\(G_q(p)=q r^b\) and \(p\equiv1\pmod q\), and there is at least one
other length. The total reciprocal mass at length \(q\) is at most
\[
  \frac1{2q+1}+\frac1{q(r-1)}.
\]
When \(q\equiv3\pmod4\), the first term improves to \(1/(24q+1)\).
The checker replaces \(r-1\) by the lower bound \(q+1\).

Every other length is an odd prime \(\ell\mid q-1\), with
\(\ell\equiv1\pmod4\). If \(q\equiv1\pmod4\), then \(q\equiv5\pmod{24}\)
and these lengths must be \(1\bmod8\). If \(q\equiv3\pmod4\), at least
one other length must be \(5\bmod24\). All bases are \(1\) or
\(11\bmod12\). [Geometric-length restrictions](mixed_lengths.md)

For a fixed length \(\ell\ne q\) and \(p\in[2^k,2^{k+1})\), write
\(G_\ell(p)=q^a r^b\) with \(a,b\ge1\). We have
\[
  q^{a+b}\le G_\ell(p)<(p+1)^{\ell-1}
                  \le 2^{(k+1)(\ell-1)}.
\]
Both exponents are bounded by \((k+1)\ell/h\), where
\(h=\lfloor\log_2 q\rfloor\). For fixed \(q,r,\ell\), distinct bases
give distinct exponent pairs by monotonicity. Thus the count of bases
in the interval is at most \(((k+1)\ell/h)^2\), uniformly in \(r\).
Their reciprocal sum above \(2^K\), summed over all eligible lengths,
is at most
\[
  \frac{\sum_\ell \ell^2}{h^2}
  \sum_{k\ge K}\frac{(k+1)^2}{2^k}
  =\frac{\sum_\ell\ell^2}{h^2}
     \frac{2(K^2+4K+6)}{2^K}.
\]
The checker chooses \(K\) large enough to put this last bound below
\(1/16\).

## The reciprocal sum below \(2^K\)

From the presence of length \(q\) we have \(r\equiv1\pmod q\).
At every other length the base has order \(\ell\) modulo \(q\), and
if \(a=v_q(G_\ell(p))\), then the normalized unit satisfies
\[
  G_\ell(p)/q^a\equiv1\pmod q.
\]
For \(p<16384\), the checker enumerates prime bases and applies these
conditions exactly.

For \(16384\le p<2^K\), it bounds the contribution of whole residue
classes. At each order-\(\ell\) root \(z\bmod q\), the derivative
of \(G_\ell\) is \(\ell z^{\ell-1}/(z-1)\bmod q\), a unit.
Given the unique lift \(w\bmod q^a\) satisfying
\(G_\ell(w)\equiv0\pmod{q^a}\), the possible lifts to \(q^{a+1}\)
are \(w+jq^a\) with \(0\le j<q\). The reduced value
\(G_\ell(w+jq^a)/q^a\bmod q\) is affine in \(j\) with that
unit derivative. Exactly one lift gives value 1, which accounts
for the entire residue class with that exact valuation and normalized
unit. Exactly one gives value zero, which advances the process.
When \(q^a\ge2^K\), the checker allows this last class for all
higher valuations.

Each class is intersected with \(p\equiv1,11\pmod{12}\).
If the resulting progression has step \(M\) and first member
\(f\) in the interval, its reciprocal sum is bounded by
\(1/f+K/M\). Indeed, the terms after \(1/f\) are bounded by the
integral of \(1/(f+Mt)\), and \(\log(2^K/f)\le K\).
When there is just one member the checker uses \(1/f\) directly.
These bounds allow composite members of the progressions.
For speed the checker rounds each reciprocal or integral bound
up to an integer multiple of \(2^{-48}\). The stopping and exclusion
inequalities use exact rational arithmetic.

The calculation covers all multiplicities and all larger partner
primes in the stated smaller-prime range. The all-mixed case above
that range, and cases with pure local sums, remain outside this
calculation.
