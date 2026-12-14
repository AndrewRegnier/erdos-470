# A square-root count for small excess with unrestricted prime support

Write E(n)=σ(n)−2n. Uniformly for X≥16 and Y≥1, the number of **weird** n≤X with E(n)≤Y is

    ≪ Y √X exp(O(√(log X / log log X))).

In fact the same bound holds for all abundant n with no perfect divisor. Both parities are allowed. In particular there are at most X^(1/2+o(1)) solutions of σ(n)=2n+2 up to X, by the direct argument below. There is no restriction on the number or exponents of the primes. This result permits infinitely many odd weird numbers. It is an ordinary argument and no claim of priority is made.

## Selecting a divisor by its distinct prime factors

First consider primitive abundant n≤X, meaning every proper divisor is deficient. Write each full power as p^a. A product V of full powers is a unitary divisor, i.e. gcd(V,n/V)=1. Let rad(V) be the product of its distinct prime bases. We will find V satisfying

    rad(V) ≤ √X,        V²/rad(V) ≥ √X / L,     L=2 log₂ X,

provided n≥√X. The smaller n may be counted outright.

Process the full powers in increasing order of p. Suppose the product of those already processed is u and k bases remain, starting at p. Since σ(u)≤2u−1, abundance and saturation of the remaining indices imply

    1/(2u) < 1−(1−1/p)^k ≤ k/p.

Thus p≤Lu. To each processed prime attach either zero or the entire real interval [log p,(2a−1)log p]. The sums of these choices are precisely the union of

    [log rad(V), log(V²/rad(V))]

over the processed unitary products. The union starts at zero and has no gap longer than log L. Indeed its current maximum is at least log u. Adding the next interval translates and thickens the old union, which cannot enlarge internal gaps in that copy. The gap between the old maximum and the start of the new copy is at most log L by p≤Lu. This proves the assertion inductively. At termination the maximum is at least log n. Use the interval containing (log X)/2 or the last interval preceding that point. This proves the selection claim.

## Counting the complementary factor

Write n=Vt. By multiplicativity σ(V) divides 2Vt+E(n). Put g=gcd(2V,σ(V)). Only multiples of g can occur as excess, so for 1≤E(n)≤Y there are at most Y/g choices. Each fixes t modulo σ(V)/g. Thus for each selected V we need count at most

    (Y/g)(1+Xg/(Vσ(V))) ≤ Y(1+X/V²)
                              ≤ Y(1+L)√X/rad(V)

possibilities. In particular large shared factors do not produce an extra loss, even when Y varies.

For completeness, ∑_{V≤X}1/rad(V) ≤ exp(O(√(log X/log log X))). For sufficiently large X take Z=√(log X log log X) and weight each summand by (X/V)^(1/Z). The sum is then bounded by

    X^(1/Z) ∏_p (1+1/[p(p^(1/Z)−1)]).

The log product is bounded by ∑_p log(1+Z/(p log p)). The primes ≤√Z contribute O(√Z log Z). Above √Z use ∑_{p>√Z}1/(p log p)≪1/log Z by the Chebyshev upper bound and partial summation. This proves the estimate, absorbing 1+L into the exponential. Bounded X can be included by enlarging the constant.

## Removing primitivity

For any abundant n without a perfect divisor, take a divisibility-minimal abundant divisor w. Then w is primitive abundant. For n=tw the divisors t d with d|w are distinct and divide n, so E(n)≥t E(w). Thus t≤Y. Apply the primitive bound at X/t,Y/t and sum, using ∑ t^(−3/2)<∞. For small arguments use the bounded-X version and otherwise the increasing envelope of the exponential factor. Weird n have no perfect divisor since any representation scales under multiplication.

If n has a perfect proper divisor w and E(n)=2, write n=tw with t>1. The divisors t d already sum to 2n, so the remaining divisors must sum to 2. They include 1 and no distinct positive integers together with 1 can sum to 2. Thus this case is impossible. More generally even perfect divisors really matter in a count covering all positive excesses: for example E(6p)=12 for every prime p>3.

## Verification

[Replay](radicalmesh.py) checks the selection with integer comparisons, reconstructs all primitive candidates by congruences independently of the input factorization, and checks descent against direct divisor sums. [Output](radicalmesh.log). The finite tests are controls for the proof.
