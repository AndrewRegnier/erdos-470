# Many primitive pseudoperfect multiples of any fixed nonpseudoperfect base

Let w≥1 be fixed and nonpseudoperfect. Let S=σ(w), let g be the least positive undershoot of w by a subset of its proper divisors, and put τ=1+g/S and F(w)=I(w)τ, where I(n)=σ(n)/n. For every sufficiently large X there are at least

    X exp(−O_w(√(log X log log X)))

distinct primitive pseudoperfect numbers n≤X of the form wh, h squarefree and coprime to w. All prime factors of h tend uniformly to infinity, and all these examples satisfy F(w)≤I(n)≤F(w)+O_w(exp(−√(log X log log X))).

In particular the count of odd squarefree primitive pseudoperfect numbers is X^(1−o(1)) by taking w=1. If there exists any odd weird w, a family of the same logarithmic size consists of odd primitive pseudoperfect numbers with abundancy bounded away from two. These are conditional implications for weird bases. The w=1 statement is unconditional. No novelty claim about earlier counting results is needed here.

## Preparing the threshold

Write y=√(log X log log X), Y=exp(y), B=(32y)^(1/τ), k=floor(log X/y)−100. Thus k→∞, k/y→0 and τ>1. Starting at the least prime ≥B take consecutive primes while their product has index strictly below

    U=τ exp(−k/Y).

Stop immediately before the first prime q which would give index at least U. For either fixed c=1/2 or c=2 the index from the primes in [B,c B^τ] is

    τ+log(c)/log B+o(1/log B).

This follows from the prime number theorem with classical remainder by partial summation, since the sum of reciprocal prime squares above B is O(1/B). Hence q is between B^τ/2 and 2 B^τ, and the log of the product taken so far is ≤65y eventually by the same prime number theorem.

Let d>0 denote log U minus the current log index. While d>4/Y take the least prime strictly above x=1/(exp(d)−1). Initially x≥q, and each step stays strictly below U. The [Baker–Harman–Pintz prime-gap theorem](https://doi.org/10.1112/plms/83.3.532) implies this prime r satisfies x<r≤x+x^0.6 for all large x. This weaker exponent follows also for real x by applying the short-interval result a little above x. The new d is positive and at most (r−x)/x²≤x^(−1.4) by the mean value theorem for log(1+1/x). Hence the next x is ≥x^1.3 for all large x. This proves strict increase past the last prime and termination. Every step has x<Y/4 and r<Y/2. Summing log r≤1.1 log x backwards as a geometric series costs <6y. The resulting prefix b has

    log b≤71y,     k/Y < log(τ/I(b)) ≤ (k+4)/Y.

## A direct interval certificate for the final step

Every product h used from now on contains b and is squarefree with all its additional primes below 2Y. Choose P=8y, so all primes in [P,2P) belong to b for large X. Let M be their product. The local [prime-band construction](../rough_pair_digits.md) applies to that interval: its proof uses only d>P^(15/16) primes in [P,2P), supplied by the prime number theorem. The product has log M=(8+o(1))y. Proper M digits cover [R,T(M)−R], where T(M)=σ(M)−M and R≤P^6, with maximum gap ≤4P². Moreover T(M)/M≥d/(2P)≫1/log P.

The initial width exceeds 2Y·4P². Thus proper M digits lift through all other primes of h with the same radius by the central-interval translation argument. For v=h/M the new length is T(M)σ(v)−2R+1≫h/log P. All omitted proper h digits are Ms with s a proper divisor of v, each ≤h/B, hence fit. This gives the full interval [R,T(h)−R]. Lift again through the fixed primes of w, allowing their actual exponents, to get [R,S T(h)−R] in the lower family of digits c z, c|w and z a proper divisor of h. The gap after the first lift is at most R+1 by the fringe lengths, more than sufficient for these fixed primes.

If wh is nonpseudoperfect then S T(h)−R<gh, since gh≥h≥M>R and attaining gh completes the scaled top undershoot. Consequently I(h)<τ+R/(Sh)≤τ+Y^(−5) eventually. Conversely I(h)<τ rules out pseudoperfectness by the lower-weight total. This proof uses no asymptotic bound for arbitrary thin bands.

## Choosing the free primes and proving primitivity

Choose any k distinct primes in [Y,Y(1+1/(2y))]. Append them in increasing order. Their combined log index is less than k/Y, so the resulting product remains below τ. Continue with consecutive primes in (Y(1+1/(2y)),Y(1+1/y)] until the first pseudoperfect extension. Each half-interval contains ≫Y/y² primes by the prime number theorem with classical remainder. Each appended prime contributes at least (1−2/y)/Y in log index, so k+7 such primes in total give log gain >(k+5)/Y. By the interval certificate success occurs by then.

Let q′ be the final appended prime. The multiplier just before q′ has index <τ+Y^(−5). Removing any other multiplier prime r instead reduces that preceding index by a factor

    (1+1/q′)/(1+1/r) = 1−(q′−r)/(q′(r+1)) ≤ 1−1/(4Y²).

Hence no such deletion leaves a pseudoperfect extension. Deleting q′ itself fails by choice. For any proper divisor u of w, nesting of reciprocal divisor sums gives g(u)/u≥g/w and I(u)<I(w), so 1+g(u)/σ(u)>τ. The full multiplier index is ≤(τ+Y^(−5))(1+1/Y), eventually below every one of these finitely many thresholds. Thus deleting any part of w fails as well. By persistence under multiplication this proves primitivity.

Finally log n≤log w+71y+(k+7)(y+1/y)<log X. Distinct choices are recoverable by intersecting the support with the first half-interval. With at least H≫Y/y² choices there the logarithm of the count is at least k log(H/k) ≥ log X−O_w(y), since k log y=O(y). This proves the estimate.

## A counting criterion for Erdős 470

Let A_η(X) count odd primitive pseudoperfect n≤X with I(n)≥2+η. Then the following dichotomy holds.

* If no odd weird number exists, A_η(X) is bounded in X for every fixed η>0.
* If an odd weird number exists, there is a fixed η>0 for which A_η(X)≥X exp(−O(√(log X log log X))) for all sufficiently large X.

For the first claim every proper divisor of an odd primitive pseudoperfect n must be deficient, since an abundant one would be weird. For each exact prime power p^a, the inequality I(n/p)<2 gives

    I(n) < 2 σ(p^a)/(σ(p^a)−1) ≤ 2+2/p^a.

Thus p^a<2/η for every prime factor, leaving only finitely many possible n. For the converse take w to be any odd weird base and set η=F(w)−2>0. The construction gives the claimed count since the multipliers are odd for large X.

In particular any fixed power saving A_η(X)=O_η(X^(1−δ(η))) with δ(η)>0 for every η>0 would suffice, even along an unbounded sequence of X for each η. Equivalently, in the positive-existence case the Dirichlet series ∑ n^(−s) restricted to this family for some η has abscissa of convergence one, by the lower bound for every real s<1 and comparison with the full series for s>1. This criterion does not prove the required counting upper bound.
