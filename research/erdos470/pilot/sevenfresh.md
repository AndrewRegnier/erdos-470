# A square with seven prime factors and 27 absent requires the third prime 11

Assume the inputs of [rankseven](rankseven.md). If an odd weird square N has at most seven distinct prime factors and 27 does not divide N, then the excess is 7, the third prime is 11 and N is divisible by 9·55¹⁰. **In particular any square in this rank with excess 11 is divisible by 3¹⁶.** This is a computer-assisted result with no size or exponent cutoff and no Lean verification.

Write E=σ(N)−2N, and use ordered bases 3,5,p,r,t,u,v. The new result excludes x=2 in all four rows below. The other local exponent floors come from [squarefloors.py](squarefloors.py), rerun by [sevenfresh.py](sevenfresh.py).

| p | E | minimum exponents on 3,5,p | minimum r |
|---|---|---|---|
| 17 | 7 | 12,10,2 | 251 |
| 19 | 7 | 12,10,4 | 97 |
| 17 | 11 | 16,2,2 | 83 |
| 19 | 11 | 16,2,6 | 59 |

The remaining square row p=11, E=7 has x=2, exponents on 5,11 at least ten and r≥149 by rankseven. For the table, at the minimum three-prime product m the proper divisor mr of N must be deficient. This forces r>σ(m)/(2m−σ(m)), giving the last column. None of the surviving rows is asserted to exist.

## Exact exclusion of x=2

Use Python with assertions and python-flint from this directory. Run `python -B sevenfresh.py` and check [the log](sevenfresh.log). The four completed runs visit 227,211 exponent boxes, counted with multiplicity.

Since E is prime and absent, gcd(σ(N),N E)=1. For each fixed power q^a with local sum h, also −2E≡(2√N)² modulo h. Thus a Jacobi symbol other than 1, or a nonsquare at any tested prime divisor of h, excludes this power. The table's local floors use full factorizations of the small local sums. The recursive exclusion needs only a partial test. It starts at 3² fixed and 5²,p² flexible. An open power may rise by any even increment. At most six successive invalid exponents are skipped in one normalization, using these necessary conditions. Unknown powers are never discarded by failure of a test on a smaller one.

At a box with minimum number n, minimum divisor sum s and saturation bound U/V (replace each open factor by q/(q−1)), put d=2n−s. A nondeficient minimum cannot extend to a solution, since a single multiplication by a prime multiplies its excess by that prime and adds the divisor sum of the complementary part, already greater than E because the initial three bases are present. Equality at a full minimum is checked directly. With no bases left, U≤2V excludes abundance.

If k primes are missing and U<2V, their first base z satisfies

    z > s/d,      (2V−U)z < 2kV.

Indeed nz is a proper divisor because z has exponent at least two. For the second inequality bound the new index factors by (z/(z−1))^k and use (1−1/z)^k≥1−k/z. For k=1 the minimum excess on inserting z² is s+z(s−dz)≤E, decreasing for z>s/d. This permits a test at the largest possible integer before scanning. The prime loop also stops once U z^k≤2V(z−1)^k.

For k=2 we screen even before primality testing the first odd base z. Put

    S=s(z²+z+1),   D=2nz²−S,   B=2V(z−1)−Uz.

We need D>0 by deficiency. When B>0 the last prime w satisfies

    max(z,S/D)<w≤T=floor((2V(z−1)−1)/B).

Here the lower bound uses the proper divisor nz²w and the upper bound uses saturation at z and w. Also S+w(S−Dw)≤E by the same minimum excess argument. Therefore T must pass both the lower bound and the quadratic test. In a short interval the code also requires at least one prime in range. These checks are necessary regardless of the unknown larger powers. Failing them rejects all such powers at once.

Enumeration of the permitted primes appends each as a new flexible square, discarding primes dividing the fixed local sums. When enumeration is deferred the recursion splits an open exponent into its current value and all larger even values. The finite budgets have a distinct open status. Only the completed four rows in the log supply exclusions. Exploratory trials at higher x were left open.
