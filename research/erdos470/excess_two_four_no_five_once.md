# Four exceptional prime powers with three once and five absent

There is no odd integer \(n\) with \(\sigma(n)=2(n+1)\), \(3\parallel n\), \(5\nmid n\), and exactly four exceptional prime powers. An exceptional prime power is any exact prime power other than a Mersenne prime to exponent one. The search allows arbitrary exceptional exponents, arbitrary odd parts of their divisor sums, and arbitrarily many exponent-one Mersenne factors. [Exact replay](excess_two_four_no_five_once.py)

## Coprimality and deficient proper divisors

The equation forces \(\gcd(n,\sigma(n))=1\). For each prime \(p\mid n\), putting \(a=v_p(n)\) gives
\[
\sigma(n)=p\sigma(n/p)+\sigma(n/p^a).
\]
If \(n/p\) were nondeficient, its contribution to the excess would yield \(\sigma(n)-2n\ge\sigma(n/p^a)>2\), since \(n/p^a\) has other prime factors. Therefore \(n/p\) is deficient for every \(p\mid n\). Every proper divisor divides some \(n/p\), and the abundancy index \(I(m)=\sigma(m)/m\) is nondecreasing under divisibility.

## Bounding the exceptional bases

The roots include three and every subset of the other seven Mersenne primes through successor exponent 31. The Lucas–Lehmer checks give 61 as the next possible exponent. A finite selection of all larger Mersenne factors contributes an index strictly below
\[
T=(1-2^{-60})^{-1},
\]
using \(\prod(1-x_j)\ge1-\sum x_j\) and summing \(2^{-a}\) over all integers \(a\ge61\). The traversal keeps this factor through every leaf. [Shared Mersenne routines](mersenne_three_once.py)

Each node has the fixed ordinary Mersenne factors, a prefix of exceptional bases in increasing order, and a minimum exponent for each chosen base. An exponent is either fixed at its minimum or allowed to grow. Let \(m\) be the minimum product, \(S=\sigma(m)\), and \(U\) its upper index, allowing \(T\) and using \(p/(p-1)\) in place of any unsettled exponent. When \(S\ge2m\), any solution divisible by \(m\) would have to equal \(m\). The traversal checks the exact excess at this minimum whenever all four bases are present.

Suppose \(S<2m\) and \(r>0\) exceptional bases remain. For the next base \(q\), all remaining saturated factors are at most \(q/(q-1)\). In particular, \(U(q/(q-1))^r\le2\) excludes \(q\) and every larger choice. For \(U<2\), the inequality \((1-1/q)^r\ge1-r/q\) gives a finite interval
\[
q<\frac{2r}{2-U}.
\]
The replay bounds the interval by this expression and applies the stronger saturated-index inequality as it enumerates primes. If the next base could be any prime at least \(q_0\), the same inequality at \(q_0\) screens the whole node before the interval is constructed. When the branch still straddles two and no more exceptional bases remain, or when \(U\ge2\) prevents a finite interval, split an unsettled exponent by fixing its minimum or increasing it.

With at least two unknown bases, the product \(mq\) is a proper divisor, so \(q>S/(2m-S)\). The same lower bound applies to the final base when all prefix exponents are fixed, after separately checking the only possible solution equal to \(mq\), namely \(q=(S-2)/(2m-S)\). For the final base the replay also uses \((m/p)q\) as a deficient proper divisor for every prime \(p\mid m\). With \(V=\max_{p\mid m}I(m/p)\) this gives the additional lower bound \(q>V/(2-V)\).

When a base \(q\) is adjoined, an exact local divisor sum divisible by \(q\) excludes it. For each unsettled exponent, the minimum is raised over initial values whose divisor sum has a common prime with the updated product of bases. For a new exceptional Mersenne base the initial exponent is already at least two. Advancing an exponent uses \(\sigma(p^{a+1})=p\sigma(p^a)+1\). A coprime value always exists. For each other prime \(t\) among the chosen bases, taking \(a\) a multiple of \(t\) if \(p\equiv1\pmod t\), or a multiple of \(\operatorname{ord}_t(p)\) otherwise, gives \(\sigma(p^a)\equiv1\pmod t\). A common multiple of those conditions suffices.

## Replay result

The replay uses exact rational arithmetic. The largest integer endpoints before the stronger prime screens were 19, 23, 36, and 358 in the four base positions. The largest primes actually adjoined were 17, 19, 29, and 353, and the largest minimum exponent reached was ten. The replay visited 3,008 nodes, including 1,616 exceptional-base choices and 632 exponent splits. There were 820 deficient upper bounds and 652 nondeficient minimum tests, with no exact solution and no unresolved branch. The universal upper bound for the omitted Mersenne factors sufficed at every node. A separate traversal screened coprimality only at fixed divisor sums, omitted the prime-deletion lower bounds, and also closed, in 34,912 nodes.

Run `python3 research/erdos470/excess_two_four_no_five_once.py`. [Replay](excess_two_four_no_five_once.py)
