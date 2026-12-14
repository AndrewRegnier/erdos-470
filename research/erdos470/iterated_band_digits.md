# An elementary square-root band bound

For a fixed weird $w$, every multiplier $k$ with least prime factor greater than $B>P^+(w)$ for which $wk$ remains weird satisfies
\[
 I(wk)\le F(w)+O_w(B^{-1/2}),
\]
where $I(v)=\sigma(v)/v$ and $F(v)=I(v)+\gamma(v)$ with $\gamma(v)$ the normalized best undershoot. The band construction below gives this bound using elementary counting and divisor products. It also supplies an effective choice of the band cutoff in the finite-divisor argument. [Uniform threshold and finite capture](uniform_rough_threshold.md)

## Equal signed differences at a lower band count

Let $P=2^\ell$ be sufficiently large, put $e=1+\ell$, and suppose $[P,2P)$ contains $d\ge1000\sqrt P$ distinct prime factors of a number under consideration. Use only the first $d_0=\lfloor d/2\rfloor$ of these primes for the signed construction. Pair them in disjoint consecutive pairs. The gaps sum to less than $P$, so for $H_0=\lceil4P/d_0\rceil$ at least $N_0\ge d_0/4-1\ge d/12$ pairs have gap at most $H_0$. Also $H_0\le5P/d_0\le15P/d$.

At each stage there are $N$ blocks with disjoint supports. Each block consists of two disjoint equal-cardinality sets of primes with positive even difference between their sums, at most an integer $H$. Initially the blocks are the close pairs, each with a singleton on either side. Write $Q=N/H$. If a gap occurs on at least $H$ blocks, stop. Otherwise sort all $N$ gaps, including repetitions, into $G=\lfloor N/(2H)\rfloor$ consecutive groups of $2H$ entries and omit the remainder. For $Q\ge4$ one has $G\ge N/(4H)$. Also $N\le H(H-1)$ since there are at most $H$ gap values and every multiplicity is below $H$, so $G\le H$.

The spans of the groups sum to at most $H$. At least half the groups therefore have span at most $H'=\lceil2H/G\rceil\le3H/G$. Within each of these groups, pair the entries at positions $i$ and $i+H$ for $1\le i\le H$. They differ strictly because equality would require at least $H+1$ copies of one gap. The new positive side is the union of the larger block's positive side and the smaller block's negative side. Its negative side uses the other two sets. This doubles the previous common side cardinality, keeps the new supports disjoint, and subtracts the smaller gap from the larger one. Thus the new number $N'$ and ratio $Q'=N'/H'$ satisfy
\[
 N'\ge N/8,\qquad H'\le 12H/Q,\qquad Q'\ge Q^2/96.
\]

Initially $Q_0\ge d^2/(180P)\ge192$. At every update this ensures $Q\ge4$ and $H'<H$. After $j$ updates one has $Q_j/96\ge2^{2^j}$. Since $Q_j\le P$, the process must stop before $k=\lceil\log_2 e\rceil$ updates. At the stopping stage take all $r$ blocks of a most frequent gap $h$. Then $r\ge H\ge h$ and $r\ge N/H$, so $r\ge\sqrt N$. The bounds $N\ge N_0/8^k\ge d/(96e^3)$ and $d\ge1000\sqrt P$ give $r\ge P^{1/5}$ for sufficiently large $P$. Every block has at most $4e$ primes, as its support started with two primes and doubled at each update.

## Product choices and interval lifting

For each set of $j$ distinct final blocks, expand the product of their signed prime sums. The positive group of divisor products weighs $h^j$ more than the negative group. Each term chooses one prime from each block, so unique factorization distinguishes all terms and recovers their block set. Thus no divisor weight appears in different choices, including choices of different degrees.

Take every choice of degrees $1$ through $J=11$. The excess above the total of the smaller choices ranges over every multiple of $h$ from zero through $W=\sum_{j=1}^J\binom rj h^j$. After dividing by $h$, there are $r\ge h$ unit steps, and each subsequent denomination is bridged by the preceding one occurring at least $h$ times. This holds because $\binom ri\ge r$ for $1\le i\le J<r$. Also
\[
 W\ge\binom rJ\ge (r/J)^J\ge P^{11/5}/11^{11}.
\]
Reserve $h-1$ primes from the other half of the band. Each is a unit modulo $h$ since $h\le H_0<P$, and their subset sums cover all residues. Indeed, adjoining a unit strictly enlarges any nonempty proper residue set by a translate. Their sum $E$ is at most $2Ph$. If $A$ is the total of the smaller product choices, the seed covers $[A+E,A+W]$ by matching the residue first. Its radius $R=A+E$ satisfies
\[
 R\le 2Ph+\sum_{j=1}^J(8ePr)^j\le P^{35}
\]
for sufficiently large $P$, since $r\le P$ and $8e\le P$ eventually. Its width $W-E$ exceeds $4P^2$. All seed weights are proper divisors of the full band product $M$, since $J<d$.

At least $d/3$ primes remain outside the signed construction and the residue reserve, since $H_0=o(d)$. These untouched primes give the same replacement estimates as in the band proof. For a proper divisor $t>4P^2$, either at least half the untouched primes have spare capacity and one replaces three factors of $t$ by two of those primes, or at least half occur at full exponent and one replaces two of them by any spare prime. In both cases there are at least $\binom{\lfloor d/6\rfloor-3}{2}>8P$ distinct earlier divisors of size at least $t/(8P)$, each using an untouched prime. Their combined weight exceeds $t$ and none was used in the seed. Adjoining all proper divisors therefore extends the seed to $[R,T-R]$, with $T=\sigma(M)-M$. The earlier-divisor comparison also bounds the maximum gap by $4P^2$. These arguments allow the full prime powers in $M$. [Replacement and interval lifting](rough_pair_digits.md)

## Consequences

With $T\ge dM/(2P)$ and $M\ge P^d$, the interval starts wide enough to lift through every coprime cofactor supported below $2P$. Adjoin the retained bands in increasing order, skipping bands below the new threshold. If the full product is weird, the one-band inequality bounds the increase in $F$ from a retained band by $R/(vM)\le P^{-2}$ for sufficiently large $P$, where $v$ is the accumulated cofactor. The sum of these charges is $O(P_0^{-2})$ from dyadic starting point $P_0$. [Band decrement](BandDecrement.lean)

Each discarded band has fewer than $1000\sqrt P$ primes. Its log-index contribution, with all powers allowed, is at most $2000/\sqrt P$. The geometric sum over $P=2^jP_0$ is $O(P_0^{-1/2})$. Multiplying by the discarded index gives the asserted uniform threshold. Starting from the full part supported below $P_0$ gives the same bound with its own $F$ as the starting value. In particular one can choose $P_0$ effectively to make both band errors smaller than any positive tolerance, then truncate the small-prime exponents as in the finite-divisor argument. [Finite-divisor argument](uniform_rough_threshold.md)
