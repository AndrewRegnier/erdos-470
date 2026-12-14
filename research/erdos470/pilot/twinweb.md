# At least 200 distinct primes in the twin Pell index

Consider the [twin-prime construction](../twin_pell_excess_two.md)
N=(q−2)q x², with q−2 and q twin primes above 5, x coprime to
them and σ(N)=2N+2. Restrict to its parameter k=1. Then the
positive odd Pell index n has **at least 200 distinct prime divisors**
and n>7·10^533. In particular N>10^(10^533). The previous index
bound was [27](../twin_index_support.md). This result places no
restriction on the multiplicities, but concerns only this construction.
It is a computer-assisted argument without Lean verification.

Use α=√3+√2, β=α²=5+2√6 and α^n=y√3+x√2.
The [parametrization](../twin_prime_index.md) and twin identities give

    q=3y−2,    3y²−2x²=1,    S=σ(x²)=3y²−2y−2,
    σ(x²)/x² > 97/50.

Indeed q≡1 mod 24 and q≥73 by the twin conditions. For odd indices
starting at 1 the pair (y,x) starts at (1,1) and steps by
(5y+4x,6y+5x). The cycles modulo 35 and 13 verify 7∤S and 7∤n.
In the former cycle 7|S forces one twin divisible by 5 or 7, and
in the latter 7|n forces 13|q−2.

## A test that forces an index prime

For any odd divisor t of S the [quartic identity](../twin_divisor_quartic.md)
gives (6x²−5)²≡28 mod t. Hence (7/t)=1 by Jacobi, and for prime
t>3 other than 7 at least one of 6(5±2√7) must be square modulo t,
allowing zero. A failing divisor t of r²+r+1 therefore rules out
v_r(x)=1 because otherwise r²+r+1 divides S.

For r prime above 3 the order d₀ of β modulo r divides n exactly
when r|x. This follows from β^n−1=α^n·2√2 x. The same equality
detects divisibility by r², since α and 2√2 are units there and
the basis 1,√6 embeds in the algebra adjoining √2 and √3.
If β^d=1 modulo r but not modulo r², the order modulo r² is
r d₀ by the binomial theorem. Thus if d|n and t fails as above,
we must have r|n.

Each of 3,5,11,13,17,19,23,31 as a divisor of n now forces a
product of 200 distinct primes dividing n. Each product exceeds
10^534. For each starting prime, the [certificate](twinweb.cert)
lists 199 triples (d,r,t). In sequence the checker verifies d divides
the accumulated product, r is a new prime, both modular powers and
the obstruction at t. The [explorer](twinweb.py) suggests triples
by trying ranks formed from products of previously forced primes
and r=2jd±1. The proof needs only the saved triples, independently
verified using β²=10β−1 and FLINT is_prime, including for large r.

## No starting prime and at most 199 index primes

Assume none of those eight primes divides n, and ω(n)≤199. We bound
log I(x²) by summing 1/(r−1) over the primes r|x. These satisfy
r≡±1 mod 12 by the norm equation, and d₀>1 divides r−(2/r)
by Frobenius, as in the earlier rank bound. Put B=10^7.

For each such prime candidate r≤B strip 2,7 and the eight forbidden
primes completely out of r−(2/r) to get d. Necessarily β^d=1 mod r.
If β^d≠1 mod r², and the quartic test fails for r²+r+1 or a tested
factor, r must divide n. This time we only need d₀|n, already known
for any r|x. Of 84128 candidates, 70185 have this extra requirement.
Use all the remaining candidates and only the first 199 of those
70185, in increasing order. The sum rounded up termwise in units of
10^(−10) is at most 0.1060325474.

## Tail estimate for arbitrarily large primes

For d>1 an exact order dividing n, let T_d sum 1/(r−1) over all
r>B of that order with the necessary congruences. They divide
x_d<α^d, so their count M≤d/14 since α^14<B. In r=2jd±1 the
sign must equal (2/r). As 3∤d, checking d mod 12 leaves exactly
one sign for each allowed j, whose classes in a period of twelve
are either {1,5,6,12} or {6,7,11,12}. Thus each of four lists
has r−1 values spaced by at least c=24d−2.

For d≥10, integrate the decreasing reciprocal from B in each list
after the first entry. Concavity of log and log(1+t²)≤5t/6 give

    T_d ≤ 4/B + (4/c) log(1+cM/(4B))
        ≤ 4/B + (5/6)√(4M/(cB)) < 32·10^(−6),

using c≥23d. The elementary logarithm inequality is checked at
the positive local minimum of the difference using rational bounds.
For d<10 use M/B directly.

For d>D=70000 we also have M≤d/8. As r−1≥2j(d−1), bound the
sum of 1/j by using the earliest M admissible positions. The first
four cost at most 1+1/5+1/6+1/12=1.45. In subsequent periods
numbered i≥1, the cost is at most 4/(12i), with at most ⌊M/4⌋
such periods. Thus

    T_d ≤ [1.45+(1+log(d/32))/3]/[2(d−1)]
        ≤ (log d+2)/[6(d−1)].

Here log 32>3.35. This decreasing bound at D is below the uniform cap.

Take the first 199 primes excluding 2,7 and the eight starting primes.
Their ordered values b_i are lower bounds for the ordered index
primes. Each exponent vector of a rank produces a distinct lower
bound d'=∏ b_i^e_i≤d, padding with zeros. Allow all vectors.
Use the uniform cap for the 3995 vectors with 1<d'≤D. For d'>D use
D/(6(D−1)) times (log d'+2)/d'. The sum of the latter fractions over
all vectors before removing d'≤D is

    ∏ b_i/(b_i−1) · (2 + ∑ log b_i/(b_i−1)).

As in the previous argument the same rational upper logarithms
are used in both the full sum and the subtraction, leaving only
positive tail terms. The large-prime total is at most 0.5011279079.
Together the bounds give 0.6071604553 < 33/50 < log(97/50),
a contradiction.

Consequently the index has at least 200 prime factors without
multiplicity. With none of the eight starts the product of the
first 200 allowed primes exceeds 7·10^533. With a start the
certificate gives the stronger bound directly. Finally x grows
by more than 5 each step of two indices, so x²>5^(n−1) for n>1,
giving the asserted size of N.

Run ~/.cache/lefttosolve470/python/bin/python -B twincheck.py from
this directory with python-flint and assertions enabled. [Exact output](twincheck.log).
