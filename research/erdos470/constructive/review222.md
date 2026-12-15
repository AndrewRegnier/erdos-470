# Run 222 — Review of the square-input reduction and a corrected smooth cutoff

**Scope.** The original hyperbola calculation with conductor P^3.3 and
inner length P^0.435 fails the Burgess threshold. In fact
3.3·41/160=0.845625. The following version works. It uses a smaller
conductor cap P^3.07, longer twisted sum and a separate smooth-number
step. The proof below also handles inert primes dividing the conductor.
The conclusion covers all odd weird numbers whose positive exponents
are 2 modulo 6, including squares of squarefree integers.

## Reduction to a small signed error

Let P be the least prime and suppose P tends to infinity. Pass to a
divisibility-minimal abundant subproduct of **full prime powers**.
A proper full-power subproduct cannot be perfect, since scaling a
representation makes the original number pseudoperfect. The minimal
subproduct is itself weird, and the least prime can only increase.
Rename that subproduct N, its least prime P and n=ω(N). A lower
rank bound here suffices for the original input. There is no need
to claim primitivity under deletion of one copy of a prime.

If n>P^2.01 the desired assertion already holds for any c<0.01.
Otherwise primes above P^2.02 contribute O(P^(−0.01)) to log I(N),
where I=σ/id. Those in (P^1.05,P^2.02] contribute at most
log(2.02/1.05)+o(1), by Mertens and
log I(q^a)=1/q+O(1/q²) uniformly for positive a. Thus through
P^1.05 the log index exceeds 0.01 for large P. By the [restart
audit](audit222.md), using this cutoff in place of log E, there
is a covered proper prefix with log index bounded below and radius
B≤P^1.05. Only the fixed positive index supply is needed for this
construction. The actual E=σ(N)−2N need not exceed B.

If E<B take V=N. Otherwise propagate the proper window across full
prime powers. A failure must occur since E≥B. At the first failure,
take V to be the current prefix and p the next prime. Then p≫V/B
and 0<2V−σ(V)<2Vn/p≪nB by saturation. As B=V^o(1) and
V exceeds every fixed power of P by the rich descent block, this
gives I(V)=2−o(1). Thus in either branch I(V)≥2−o(1) and

    F=σ(V)−2V is odd,    0<|F|≪P^3.06.

In particular the primitive quadratic character χ of −2F has
conductor ≤8|F|≤P^3.07 for sufficiently large P. Its squarefree
part is even, so neither χ nor χψ is principal, with ψ the
nonprincipal character modulo 3.

## Smooth cutoff proof

Set X=P^1.56 and Z=P^0.98. Let r=1*ψ and initially sum over
integers coprime to 6. The untwisted sum to Y is cY+O(√Y), c>0,
by the elementary hyperbola proof in [the character note](tiny222.md).
For fixed d≥1 the twisted sum to Y=X/d² is o(Y), uniformly in χ
with implied dependence on d. Indeed the factors χ and χψ in
the convolution have primitive conductors ≤3P^3.07, with at most
the prime 3 cancelled on passage to the primitive character.
On integers coprime to 6 no cancelled Euler factor intervenes.
The hyperbola inner lengths are at least √Y=P^0.78/d. Burgess
with parameter 100 works since 3.07·101/400=0.775175<0.78.
Choose the epsilon in the conductor exponent small enough to retain
a power saving after the harmonic sum over outer variables. Restriction
to integers coprime to 6 costs only inclusion-exclusion. A quadratic
conductor has squarefree odd part and bounded 2-part, handled by
splitting into progressions modulo the 2-part and translating the
odd character. Bounded conductors are handled by periodicity.

Now set s(n)=r(n) on integers supported only on primes 1 modulo 3
and zero otherwise. In either sum insert the factor

    ∑_{d²|n, d supported on primes 2 mod 3} μ(d).

This gives exactly s in place of r, because r vanishes at odd
inert valuations and the initial domain excludes 2 and 3.
For inert-supported d coprime to 6, r(d²m)=r(m). Consequently

    ∑_{n≤Y} s(n) = c'Y + O(√Y log(2Y)),
    c' = c ∏_{ℓ≥5 prime, ℓ≡2 mod 3} (1−1/ℓ²)>0,
    ∑_{n≤X} s(n)χ(n) = o(X).

For the last line, each fixed d contributes χ(d²) times a twisted
sum to X/d², and the tail d>D costs O(X/D) uniformly. Take D
arbitrarily large after the limit. This also works when χ(d²)=0.

The s-weight of n≤X divisible by a prime ℓ>Z is at most

    2∑_{Z<ℓ≤X, ℓ prime, ℓ≡1 mod 3} ∑_{m≤X/ℓ} s(m)
      ≤ (log(1.56/0.98)+o(1)) c'X.

Indeed s(ℓm)≤2s(m), and Mertens in the fixed progression gives
half the logarithmic ratio. To justify uniformity, truncate at
ℓ≤X/log²X, where the relative error in the inner sum tends
uniformly to zero. The discarded upper range costs o(X) using
the linear bound and its o(1) reciprocal mass.

The nonnegative sum of s(n)(1−χ(n)) is c'X+o(X). Discarding the
large-prime portion costs at most twice the last bound. Since
2 log(1.56/0.98)<1, a positive constant times X remains. Each
remaining contributing n has a prime factor ℓ≤Z with ℓ≡1 modulo
3 and χ(ℓ)≠1. Each such prime can account for only O(X/ℓ) by the
same inequality for s. Their total reciprocal mass is therefore
bounded below uniformly.

## Prime sources and rank

No such ℓ divides σ(V), since otherwise −2F≡(2√V)² modulo ℓ
is a nonzero square as ℓ<P. Every q in V would contribute Φ₃(q)
to σ(V) by its exponent. Restrict the forbidden prime set to
reciprocal mass between positive absolute constants. Each ℓ
gives two reduced classes of forbidden q. For any dyad (x/2,x]
inside [P^1.98,P²], Bombieri–Vinogradov applies to ℓ≤P^0.98,
and Brun–Titchmarsh to products of distinct moduli ≤P^1.96.
Both ranges have fixed power margins. Thus the number of hits
counted with multiplicity is ≫x/log x and the sum of squared
multiplicities is O(x/log x), using four reduced classes for each
pair. Cauchy–Schwarz supplies ≫x/log x distinct omitted primes
per dyad. Summing over disjoint full dyads yields a positive
absolute omitted reciprocal mass μ.

Choose 0<c<0.01 with log(1+c/2)<μ/2. Mertens then forces positive
reciprocal mass in V above P^(2+c), so n≥ω(V)≫P^(2+c).
This establishes the stated restricted-exponent conclusion. The
argument does not apply directly to unrestricted cubefree inputs
because the square class in the character can have large conductor,
and a linear prime need not contribute Φ₃(q).

## Check of the revised character note

The revised [tiny222](tiny222.md) with exponents 3.07, 1.56,
0.98 and 1.98 passes review as well. Its alternate inert-prime
treatment fixes M to include all primes through 101. All constants
depending on M remain absolute. The excluded inert squares cost at
most 2/101 of the main term, and the smooth cutoff costs at most
2 log(1.56/0.98)+o(1), leaving positive mass. The error from summing
the square-root remainder at the large split primes is O(X/log X)
by partial summation. The character restrictions and prime-counting
margins are as above. For V=L s² the square class becomes −2FL.
The stated tiny positive F and L≤P^2.06 give conductor ≤8P^3.06
and any prime of L survives when L>1, so the stated bounded-kernel
corollary also passes.
