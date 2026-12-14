# A central interval in a prime band of every sufficiently rough abundant integer

Let n be a positive odd abundant number whose least prime divisor is at least 2¹⁰²⁴. There is a dyadic band [P,2P), with P=2ʲ at least 2¹⁰²⁴, in which n has d>P¹⁵⁄¹⁶ distinct prime divisors. Let M be the product of their **full exact prime powers** in n, T=σ(M)−M. Then the proper divisors of M attain every integer in [R,T−R] for some integer R≤P⁶. In particular, this construction requires no previously covered small prime or bounded support. Below is an ordinary proof with a separate kernel-checked signed-product identity and a finite example. [Pair digit identity](PairProductDigits.lean) · [Replay](rough_pair_digits.py)

### Finding the band and many pairs

Let J=1024. Abundance forces Σ_{p∣n}1/p>1/2: the reciprocal saturated index is the product of (1−1/p), which is at least 1−Σ1/p. If every band had at most JP/(2j(j+1)) primes, their sum of reciprocals would be at most (J/2)Σ_{j≥J}1/(j(j+1))=1/2. For j≥1024 the lower bound on the successful band's count exceeds P¹⁵⁄¹⁶, because 2ʲ⁄¹⁶>2j(j+1)/J; the exponential-to-polynomial ratio is increasing there.

Sort the band's d primes and pair them in disjoint consecutive pairs. Their gaps sum to less than P. Put L=ceil(4P/d)≤5P¹⁄¹⁶. At least floor(d/2)−P/L of these gaps are at most L. By pigeonhole some positive even gap h≤L occurs on at least d/(8L) disjoint pairs. Select r=floor(P⁴⁄⁵) of them: d/(8L)>P⁷⁄⁸/40>r. Keep h−1 other distinct prime divisors for residues. The remaining untouched prime divisors, called the buffer in this proof, number at least d/2 since 2r+h−1<d/2.

### Constructing the seed interval

Use the first three degrees of the following product identity. For each subset of j selected pairs (j=1,2,3), form all 2ʲ divisor products choosing one prime from each pair. The sum of the products with even sign in the expansion of ∏[(a+h)−a] exceeds the sum with odd sign by hʲ. One may choose either group of divisors. All groups for different subsets or degrees use disjoint divisor weights, by unique prime factorization. Their smaller total is denoted by B, summed over subsets. Thus one obtains B plus every multiple of h from zero through
\[
 W=rh+\binom r2 h²+\binom r3 h³ .
\]
Indeed after dividing by h, the r choices of unit weight bridge the next step h because r≥h. After the second degree the attained range bridges h². This reasoning uses distinct divisors; the same prime occurring in different divisor products causes no overlap.

The h−1 reserved primes are units modulo h since each exceeds h. Their subset sums cover every residue by the kernel-checked unitSubsetSums_eq_univ. Starting at {0}, adjoining a unit increases the number of residues attained unless the set is already the whole cyclic group: an invariant nonempty set under translation by a generator contains an entire orbit. Their total E≤2Ph. For any integer y between B+E and B+W choose a residue subset of sum v congruent to y−B modulo h. Then 0≤y−B−v≤W and the product digits supply it. The total seed weight is 2B+W+E, so this is an interval of radius R=B+E from both ends. Here W−E>4P² and R≤P⁶: use h≥2, r=floor(P⁴⁄⁵), at most rʲ choices of j pairs and total at most (4P)ʲ per pair subset, for j≤3. All selected products are proper divisors of M.

### Attaching all remaining proper divisors, including powers

Process every other proper divisor t of M in increasing order. A divisor up to 4P² fits the seed width already. Otherwise t uses at least three prime factors counted with multiplicity. Let b be the number of buffer primes. If at least b/2 of them have spare exponent capacity in t (their exponent is below its value in M), delete three fixed prime factors of t. Append any two different spare buffer primes, avoiding those just deleted. The resulting divisors are all distinct, proper, smaller than t, at least t/(8P), and contain buffer primes, so none was used in the seed. Their count is at least binom(floor(b/2)−3,2).

In the other case at least b/2 buffer primes occur at full exponent in t. Since t<M some prime has spare capacity. Append that prime and delete any two distinct full buffer primes. If needed omit the appended prime from the deletion list. Again the results are distinct, proper, smaller than t and outside the seed: a third full buffer prime remains. They are at least t/(4P). In either case the sum of the earlier unused-by-seed divisors exceeds t since binom(floor(b/2)−3,2)>8P for b≥d/2. They have already been processed, so the current interval can absorb the optional weight t. This proves [R,T−R] after every remaining proper divisor has been added.

### Consequence for a least weird number

Write u=n/M, coprime to M. For a least odd weird n, its proper divisor u is deficient. This is the only use of minimality. The proper weight T is at least the sum of the distinct divisors M/p over all band primes p.

The actual maximum gap G between consecutive proper-divisor subset sums of M is at most 4P², substantially smaller than the seed radius. For sorted weights the maximum gap is at most the maximum weight minus the sum of its predecessors (take also 1). This follows by adjoining each weight and comparing the two translated copies. Every weight above 4P² has earlier divisors of combined weight at least itself by the replacement proof, and smaller weights trivially satisfy the bound.

If every prime of u is at most (T−2R+1)/(4P²), every integer in [R,Tσ(u)−R] is attained by proper divisors of n. Use scaled copies of the proper digits of M at all scales dividing u. At each fresh prime p append the layers at p,p²,… . The width already available before scale pⁱ is at least pⁱ⁻¹ times the previous total minus 2R plus one, sufficient to bridge pⁱG. The central interval and the gap bound persist: the old digit set still covers the low end with gaps at most G and reflection supplies the high end. Writing e for the positive excess, the upper endpoint exceeds e by multiplicativity: the full scaled weight minus e is exactly M times the deficiency of u, at least M>R.

Consequently a primitive odd weird n in the stated rough range must have e<R≤P⁶ or a prime outside the band larger than (T−2R+1)/(4P²). Replacing R by P⁶ gives a radius-independent lower bound. More sharply, adjoin the other prime powers in increasing order. If the first failure occurs at a prime q after a coprime cofactor v has been appended, then q>(Tσ(v)−2R+1)/(4P²). If there are s primes left including q and the number is abundant, qD(Mv)<2sMv, so this gives an explicit upper bound on the deficient prefix's integer deficiency as well. The cumulative weight Tσ(v) pertains only to layers using proper M digits.

Both remainders are real proof obligations. In particular, excess two at an odd number is automatically missed. This construction locates an interval and its endpoints; it does not imply that all rough abundant integers are pseudoperfect. The threshold 2¹⁰²⁴ is a convenient explicit sufficient constant for the elementary estimates.

For the entire rough integer, combining one such band with fine reciprocal sums of its complement gives a [uniform exponentially small relative excess](rough_fixed_gap.md) whenever the integer is weird. This implication also applies to nonprimitive multiples.
