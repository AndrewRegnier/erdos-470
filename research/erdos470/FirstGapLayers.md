# Subset sums across the first prime gap

Let $m$ be a positive integer and let $v>1$ have all its prime factors above a target $e$. The proper-divisor sums of $mv$ at $e$ agree with the sums of all divisors of $m$ at $e$. Indeed, every divisor used in a sum of $e$ is at most $e$, so it is coprime to $v$ and must divide $m$. Conversely every divisor of $m$ is proper in $mv$. In particular, when $p$ is the least prime of $v$, all targets in $[\sigma(m)+1,p-1]$ are missing in every extension whose added prime factors are at least $p$. The equivalence is checked in Lean as `firstGapBelowRoughTail`. [Lean proof](FirstGapLayers.lean)

The location of the actual excess matters. For example, take

\[
n=315\cdot631\cdot641\cdot643\cdot647\cdot653\cdot659\cdot661.
\]

Every proper divisor of $n$ is deficient, as verified by testing the ten maximal proper divisors $n/r$ for prime $r\mid n$ and using monotonicity of $\sigma(d)/d$ under divisibility. The gap from 625 to 630 persists in $n$. Its actual excess is 37,099,109,177,642,367,450, which the checker represents as a sum of 18 distinct proper divisors. Thus $n$ is primitive abundant and pseudoperfect. This separates the persistence of a gap from the location of the excess in the primitive case. [Exact checker](FirstGapExamples.py)

There is a deficiency criterion independent of the tail exponents. Put $D=2m-\sigma(m)>0$ and let $P$ denote the set of distinct primes dividing $v$, all coprime to $m$. If $\sum_{p\in P}1/p\le D/(2m)$, then $mv$ is deficient. For each prime the finite index $\sigma(p^a)/p^a$ is strictly less than $1/(1-1/p)$, and the finite product of $1-1/p$ is at least $1-\sum_{p\in P}1/p\ge\sigma(m)/(2m)$. For $m=315$ and $m=1155$, the first six primes exceeding $\sigma(m)$ already have reciprocal sum below this threshold. Thus any tail supported on at most six distinct primes beyond the gap $p>\sigma(m)$ remains deficient, with arbitrary exponents. For 315, the primitive abundant example above attains the seven-prime minimum. [Exact checker](FirstGapExamples.py)

## Counting the missing sums in each layer

Let $A,B,C$ be the attainable unscaled coefficient sets of three disjoint divisor layers with scales $1,p,q$, where $p<q$. To cover a target $e=pk+t$, ask for a representation of the form

\[
e=\bigl(t-(q-p)y\bigr)+p(k-y)+qy.
\]

Choose finite envelopes $I_A,I_B,I_C$ and a finite candidate set $J$ such that, for every $y\in J$, the three displayed coefficients lie in the respective envelopes. A sufficient condition is

\[
|J|>|I_A\setminus A|+|I_B\setminus B|+|I_C\setminus C|.
\]

Each of the three coefficient maps is injective in $y$. Each omitted coefficient therefore removes at most one candidate in its layer. For interval envelopes, feasibility gives an interval of $y$ computable from their endpoints. One can also take $I_A$ to be a residue slice, since the first coefficient is $t$ modulo $q-p$. A two-layer variant uses $e=(e-qy)+qy$ with the same counting condition for two envelopes. Both versions are checked in Lean. [Lean proof](FirstGapLayers.lean)

For applications, if $p,q$ are fresh distinct primes and $m,p,q$ are as above, the three sets of weights $d,pd,qd$ for $d\mid m$ are disjoint proper-divisor layers of $mpq$ and of any multiple of $mpq$. The fourth layer, at scale $pq$, is immaterial for the following targets because $pq$ exceeds them.

For $m=315$, its full divisor-sum set in $[0,624]$ omits just

\[
2,307,310,311,312,313,314,317,622.
\]

With $p=631$, $q=641$, $k=31$ and $270\le t\le624$, every $y$ from 0 to 27 is feasible. The 28 choices exceed the total hole count of 27. Hence all 355 targets in $[19831,20185]$ are attained. The longest interval in the unscaled layer has 304 entries, and the two scaled layers individually contain no consecutive sums.

The target 19868 illustrates the need for all three layers of $315\cdot631\cdot641$. The two pairs including the unscaled layer fail because their residues are respectively 307 modulo 631 and 638 modulo 641. The former is a hole and the latter exceeds 624. The pair of scaled layers would require $10y\equiv307\pmod{631}$ with $0\le y\le30$, which is impossible. All three give $297+631\cdot30+641$. The base coefficients use $297=1+3+9+15+21+35+45+63+105$ and $30=9+21$. The actual excess of the primitive example above is verified separately. [Exact checker](FirstGapExamples.py)

The two-layer and three-layer conditions apply to a specified target. They leave the unrestricted first-interrupting-prime dichotomy open because the evolving excess can lie beyond the layers and candidate ranges controlled here.
