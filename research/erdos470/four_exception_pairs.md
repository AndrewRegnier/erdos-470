# Searching just past the three-exception boundary

Start with the deficient coprime-to-its-divisor-sum cores
\[
 m=3\cdot5^a p^b L,
\]
where $a\in\{2,4,6,8,10\}$, $7\le p<223$ is prime, $1\le b\le6$, $p^b$ is exceptional, and $L$ is any subset product of the Mersenne primes other than three and $p$ through successor exponent 31. These are 46,296 distinct cores. The coprimality condition is necessary for excess two, since then $\sigma(n)=2(n+1)$ is coprime to odd $n$.

Adjoin two fresh odd primes $x<q$ of exponent one, requiring $mx$ deficient. With $S=\sigma(m)$ and $D=2m-S$ one has
\[
 e=\sigma(mxq)-2mxq=S(x+1)-(Dx-S)q .
\]
Thus $Dx>S$. Positive excess forces $x<2S/D+1$ by $q>x$, and the endpoints $1\le e\le10000$ give an exact finite interval for $q$ at each $x$. The scan tested every one of the 549,119 eligible first primes; there is no separate size cutoff on the second prime. For the specified templates, the strict deficiency requirement on $mx$ automatically holds for an excess-two solution: the verified small-excess descent gives deficiency of every proper divisor. [Descent](SmallExcessDescent.lean)

All 25 abundant factorizations (24 distinct integers) in the requested excess window have every proper divisor deficient. Each has an explicit distinct-divisor subset summing to its excess. Ten factorizations give nine distinct integers with four exceptional prime powers. At the smallest excess among these nine,
\[
 n=3\cdot5^2\cdot7\cdot29\cdot59\cdot163=146418825,\qquad
 e=750=25+25\cdot29 .
\]
Both terms divide $n$ properly. Thus even after primitive deletion and the three-exception exclusion, an entire two-divisor contribution can supply the missing sum. The minimum excess over all 25 is 90; there is no excess-two completion in this parameter box. The unrestricted four-exception family is open. [All factorizations and certificates](four_exception_pairs.json) · [Replay](four_exception_pairs.py)

The two-term example and the general scaled-divisor-block rule both pass the pinned kernel. [Formal proof](BlockExcess.lean)

Seven of those nine have no two-divisor representation at all, and their minimum certificate length is four. For instance $n=5326959225$ has excess $2830=19+35+1351+1425$. The other two have minimum length two. The finite dynamic program keeps the shortest witness at every sum after each divisor, using a snapshot of the preceding state to enforce distinctness. [Shortest-certificate audit](four_exception_lengths.py)

The [free fourth-prime replay](four_exception_free_prime.md) now closes all seven middle pairs at every excess, for both exponents one and two at five. The [fixed-core cutoff](fixed_core_excess_window.md) separately tests each saved core with arbitrarily large Mersenne factors.
