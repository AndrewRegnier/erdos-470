# Odd squarefree integers with power-of-two reduced numerator

Let σ denote the sum of all divisors. If an odd squarefree positive integer n is abundant and σ(n)/gcd(n,σ(n)) is a power of two, then n is pseudoperfect. The proof allows arbitrarily many prime factors. Its finite arithmetic checks are in dyadic_forest.py. This is a partial result for Erdős 470.

## A forest of primes

The odd part of ∏(p+1), taken over the primes dividing n, divides n. Draw edges from each p to the odd primes dividing p+1. Each child is smaller than its parent and occurs exactly once across the factorizations. The resulting graph is a forest. The same holds for any prefix m consisting of the smallest prime factors of n. For a prefix, g = gcd(m,σ(m)) is the product of the nonroots, and k = m/g is the product of the roots.

Choose one child at each nonleaf and keep just the chosen edges. This partitions the vertices into ascending paths starting at distinct leaves. A leaf is a Mersenne prime q. The j-th vertex after q is at least 1 + 2^j(q−1), since a parent of v has the form 2iv−1. Thus the abundancy ratio contributed by a path starting at q is bounded by C(q) = (q+1)/(q−1). Indeed, the factors at the lower endpoints are 2(1+2^(j−1)(q−1))/(1+2^j(q−1)), whose product telescopes.

The small possible leaves are 3, 7, 31 and 127. All other Mersenne prime exponents are odd and at least 13, since 2047 = 23·89 and a Mersenne prime has prime exponent. For q = 2^b−1, the reciprocal of C(q) equals 1−2^(1−b). The sum of 2^(1−b) over odd b ≥ 13 is 1/3072. The finite product inequality ∏(1−x) ≥ 1−Σx for 0 ≤ x ≤ 1 bounds the total contribution of the other paths by 3072/3071.

If one of 3, 5 and 7 is absent, the checker bounds each small-leaf path to depth three. At a vertex q it branches on possible prime successors 2iq−1 for i from 1 through 4, discards the forbidden prime, and bounds every larger successor by C(10q−1). This last bound also allows the path to end. The depth-zero bound is C(q). Including the tail, the upper bounds for omission of 3, 5, 7 are respectively 24576000/18496633, 36864000/18496633 and 104857600/55489899. All are below 2. Hence an abundant n contains the prefix 105.

## Bounding the next prime

Let m be a deficient prefix containing 105, put D = 2m−σ(m), and let p be the next prime. Write r for the number of roots of m. In the path partition of the suffix, a path starting at a new nonleaf whose chosen child is old must enter from a prefix root. Different such paths enter from different old roots, by uniqueness of the parent. Every other path starts at a new Mersenne leaf. For old-root continuations the reciprocal loss 1−1/C(q) is at most 2/(p+1). For new leaves it sums to at most 8/(3(p+1)), by summing 2^(1−b) over odd b with 2^b ≥ p+1. The inverse product bound and abundance of n now give

    1 − (2r+8/3)/(p+1) ≤ (σ(m)/m)/(σ(n)/n) < 1 − D/(2m).

In particular (p+1)D < (4r+16/3)m.

Write σ(m) = g·2^B. Then D = 2gc with c = k−2^(B−1) a positive integer. If a prefix root is also a leaf ℓ = 2^b−1, then c ≡ −2^(B−1) modulo ℓ. Reducing the exponent modulo b shows that c ≥ ℓ−2^(b−1) = (ℓ−1)/2. Such leaves exclude 3 because 5 uses 3 as child. All remaining Mersenne leaves are 1 modulo 6, so there are at most floor(c/3) such leaves in [7,2c+1]. Distinct nonleaf roots use distinct children. Thus r ≤ ω(g)+c/3.

If g = 3, the vertex 7 is a root leaf, so c ≥ 3. Hence 6c ≥ 5(1+c/3)+7. Otherwise g ≥ 15 and ω(g) ≤ (g+3)/6, since g ≥ 3^ω(g) ≥ 6ω(g)−3. Using c ≥ 1 and g ≥ 15 gives 2gc ≥ 5((g+3)/6+c/3)+7. In either case D ≥ 5r+7. The preceding jump inequality gives p < 4m/5.

At m = 105 one has D = 18 and r = 2, giving the sharper bound p+1 < 700/9. The odd part of p+1 must divide 35, since the factor 3 is already used in σ(105). Checking primes in range leaves 13, 19 and 31.

## Central subset sums

For all three corresponding prefixes m = 1365, 1995, 3255, the proper divisor sums attain 6, 12 and every integer in [18,S−18], where S = σ(m)−m. In increasing order their proper divisors y_i satisfy y_i ≤ 2+Σ_{h<i}y_h. The checker verifies these statements by bitset addition and integer comparisons.

These properties pass from any such deficient prefix to mp. Throughout, S/m ≥ 29/35 by scaling the proper divisors of 105. Since m ≥ 1365, this implies S−35 ≥ 4m/5 > p and (S−35)/2 ≥ D+35. Inserting a weight w into a list of total T covering [18,T−18] preserves coverage of [18,T+w−18] whenever w ≤ T−35, by adjoining the translated interval.

The new proper divisors are m and the p y_i. If 2p ≤ S−35, insert the p y_i in order, using their original deficit bound multiplied by p. Then insert m, since m ≤ (1+p)S−35. Otherwise insert p first, then m using p ≥ D+35. Insert the remaining p y_i in order using 2p ≤ S+m−35, which follows from p ≤ S−35 and m>S. All the new weights meet the coverage condition, and sorting the resulting list can only decrease its maximum insertion deficit, by swapping adjacent inverted entries. The small sums 6 and 12 persist.

At the first abundant prefix its excess e = S−m is positive and divisible by 6, since the prefix contains both 3 and 5 and σ is divisible by 6. If e < 18 it is 6 or 12. Otherwise it lies in the central interval since m ≥ 18. Complementing a subset of proper divisors representing e gives one representing m. A perfect prefix already represents itself by all its proper divisors. Therefore the first nondeficient prefix is pseudoperfect, and scaling its representation gives one for n.
