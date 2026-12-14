# At least two odd factors in the reduced numerator for a squarefree candidate

Suppose an odd squarefree integer n is weird. Then the odd part of σ(n)/gcd(n,σ(n)) has at least two prime factors, counted with multiplicity. The argument below combines a size-independent bound and an exhaustive calculation. Run one_odd_factor.py with Python and assertions enabled. The Mersenne congruence lemma is also checked in Lean in MersenneBound.lean. The enumeration has not been formalized in Lean.

## The jump bound with one extra odd factor

Write m for an increasing prime prefix, s = σ(m), g = gcd(m,s), k = m/g, h for the odd part of s/g, and r for the number of primes in k. Every odd factor of p+1 is smaller than p. Consequently, h divides the odd part of the final reduced numerator, and on adjoining p the value of h is multiplied by v/gcd(v,k), where v is the odd part of p+1. A pseudoperfect prefix gives a representation for n by scaling. It suffices to follow strictly deficient prefixes until the first nondeficient prefix.

For each odd prime q in the product ∏(p+1), assign the earliest occurrence to the vertex q if it belongs to n. At most one occurrence remains unassigned, counted with multiplicity. This defines a forest on every prefix, with g equal to the product of its nonroots. A leaf is a Mersenne prime unless its p+1 uses the unassigned occurrence. In that case call it exceptional. Once h is greater than one there can be no further exceptional leaf.

The inverse contribution of a path starting at q is at least 1−2/(q+1), by the path decomposition and telescoping bound in dyadic_forest.md. Put D = 2m−s > 0. If p is next, there are at most r paths entering from old roots, Mersenne paths with total reciprocal loss at most 8/(3(p+1)), and at most one exceptional path if h=1. Thus an abundant completion implies

    (p+1)D < (4r+16/3+4·[h=1])m.

At the empty prefix m=1 the same geometric tail bound applies for p≥5. For p=3 the inequality holds directly, since 4<28/3. Before the odd factor first appears, a successor with h still equal to one must have p+1 equal to a power of two times a product of distinct roots. The checker's first pass uses this rule at each deficient prefix, always including the extra 4 in the jump bound. It visits 514 prefixes. The largest upper bound for the first prime introducing an odd factor is 582946693629. Hence every h encountered up to the first nondeficient prefix is less than 2^40. If the first nondeficient prefix has no odd factor it is already included in this calculation.

## A bound valid through all subsequent extensions

Put F=40. For any nonempty deficient prefix write s=g·h·2^B, with B≥1, and c=k−h·2^(B−1), so D=2gc. A root that is an ordinary Mersenne leaf ℓ=2^b−1 divides h·2^(B−1)+c=k. The congruence lemma gives b ≤ F+bit_length(c). To see this, reduce the exponent of two modulo b to t. If b exceeds the sum of the two bit lengths, either h·2^t+c is strictly between 0 and ℓ, or rotating the congruence gives c·2^(b−t)+h strictly between 0 and ℓ. Both contradict divisibility. Details are in OddWeird.mersenneExponentLe.

Distinct ordinary leaf roots have distinct b. Since bit_length(c)≤c, their count is at most F+c. There is at most one exceptional root leaf, and at most ω(g) nonleaf roots because each uses a distinct child. Therefore r ≤ ω(g)+1+F+c. The jump bound implies

    p/m < (2·bit_length(g)+2F+9)/g.

For a descendant with gcd g' ≥ g, choose j≥0 such that 2^j g ≤ g' < 2^(j+1)g. Then bit_length(g')≤bit_length(g)+j+1. It follows that throughout the subtree a uniform upper bound for the next prime divided by the current prefix is (2·bit_length(g)+2F+13)/g.

## Certifying a subtree

For a prefix m let S=s−m. The checker searches for a number L such that the proper divisors attain every value in [L,S−L]. It records their sorted insertion bound A, meaning each proper divisor is at most A plus the sum of those preceding it. It also verifies all positive multiples of gcd(2m,s) below L are attainable. Put W=S−2L+1. The sufficient conditions used are

    Wg ≥ A(2·bit_length(g)+2F+13)m,     m ≤ W+3S.

For a descendant m', the ratios S'/m' and W'/m' are at least those at the seed (L≥1 here), and gcd(2m,s) divides gcd(2m',σ(m')). Thus the conditions ensure Ap≤W' and m'≤W'+pS' for the next prime. To extend the interval, insert the p-multiples of the old proper divisors followed by m'. Each new weight is at most the preceding total minus 2L−1, so the interval and its translate touch or overlap. Sorting preserves the insertion bound. Induction covers the first abundant prefix's excess, either in the central interval or among the verified small multiples. Its distance to the upper endpoint of the full range is the abundant prefix itself, which is at least L since the deficient seed has S≥2L. The complement represents the prefix. A perfect prefix has a representation directly.

The second pass enumerates all admissible primes until an entire subtree is certified, abundance becomes impossible by the jump bound, or the prefix is nondeficient. In the last case it checks an exact proper-divisor subset sum. This pass visits 2639 prefixes, certifies 1230 subtrees by intervals, and tests 187 nondeficient prefixes directly. Both passes use exact integers and trial division.

## A consequence without a bound on the number of odd factors

Let H be the odd part of the reduced numerator of an odd squarefree weird number. Put

    V = ∏_{q prime, q|H} q/(q−1),      P = 582946693629.

Then V > 1+1/(P+2). This lower bound is small but applies to H with arbitrarily many prime factors and arbitrarily high multiplicity.

Suppose instead that V−1 ≤ 1/(P+2). Assign edges by earliest occurrence as before, without limiting the number of unassigned occurrences. Every non-Mersenne leaf v has v+1 = 2^a d with a≥1 and d>1 supported on primes of H. The total reciprocal loss of all such leaf paths, even counting starts below the next prime, is at most

    Σ 2/(2^a d) = 2(V−1).

Indeed, distinct leaves give distinct values of v+1. The sum in this bound runs over all a≥1 and all d>1 supported on those primes. Other suffix paths are the old-root continuations and ordinary Mersenne paths from the earlier argument. For a deficient dyadic prefix with next prime p≥5, abundance therefore forces

    D/(2m) < (2r+8/3)/(p+1) + 2(V−1).

Inductively the prefix follows the first pass of the checker. Its recorded one-extra-path cap is at most P. If p>P, the right side is at most (2r+8/3+2)/(P+2); this would force the recorded cap to be at least P+1. Hence p≤P, and the odd part of p+1 cannot contain a prime of H, since each such prime is at least P+3. In particular the step introduces no unassigned factor. Also 2(V−1)≤2/(p+1), giving exactly the one-extra-path jump bound needed by the first pass. At the empty prefix the option p=3 is covered directly.

Thus the first nondeficient prefix is itself dyadic. Such a prefix is pseudoperfect, and its representation scales to n. This contradiction proves the inequality.
