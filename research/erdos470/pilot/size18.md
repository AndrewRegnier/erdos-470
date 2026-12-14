# Seven distinct primes and excess 18 through 10³⁶

The standalone check concerns every N with seven distinct prime factors whose four smallest are 3, 7, 13, 19. The target is σ(N)=2N+18 with N≤10³⁶. No exponent floor beyond one is used, and the solver does not assume weirdness or use the earlier DFS logs. Applying this to *all* seven-prime odd weird numbers of excess 18 requires the earlier [support reduction](rankseven.md).

## Prefixes

Every proper divisor is deficient for any such solution. Otherwise N/p is nondeficient for some prime p|N, by monotonicity of σ(n)/n under divisibility. Writing p^i exactly dividing N, we have

    σ(N)−2N = p(σ(N/p)−2N/p)+σ(N/p^i).

The second term exceeds 18 because six other primes remain. This also proves the same primitivity implication at any positive excess smaller than the smallest of these complementary sums.

Use prefixes n consisting of full prime powers, s=σ(n), d=2n−s. We must have gcd(2n,s)|18. If k primes remain, starting with t, deficiency of nt when k≥2 gives t>s/d. Saturating the remaining powers gives

    2 < (s/n)(1−1/t)^(−k) ≤ (s/n)/(1−k/t),

so td<2kn. All uses have k<t. The first four exponents are enumerated with n·23³≤10³⁶, as even the least possible new prime is ≥23. For k=3 enumerate t and then w=t^i with nw t²≤10³⁶. Deficiency failure persists as an exponent increases. The ratio s/d increases with index, so the lower bound on the next prime can only increase.

## The last two primes

Write a=nw, b=σ(a), D=2a−b, g=gcd(2a,b), B=floor(10³⁶/a). The remaining product P=u^j v^k has u<v primes with u≥lo=max(t+2,floor(b/D)+1), Du<4a and P≤B.

* If B<6b/g, enumerate P≥lo² with 2aP≡−18 modulo b. There is a single class modulo b/g. For odd P coprime to a verify its factorization, then test the divisor sum directly for two eligible primes.
* Otherwise separate j=k=1. For H=u+v the equation reads DP=b(H+1)−18. Thus H occupies one class modulo D/g. We have u≤min(floor((4a−1)/D),floor(√B)), and v≤min(B/lo,b(lo+1)/(Dlo−b)) by solving for v and using the decreasing rational function. Test the discriminant H²−4P and the resulting roots.
* If j+k≥3, enumerate u with u³≤B and all w'=u^j≤B/u. Write S=bσ(w'), d'=2aw'−S>0. For k=1 and j≥2 we require v=(S−18)/d'. For k≥2, deficiency of aw'v and saturation give S/d'<v<1+S/d'. Test the sole possible integer floor(S/d')+1, using v|S−18 and then all powers v^k≤B/w'. Every step uses integer arithmetic.

## Reproduction

Use Python with python-flint and assertions enabled. Run size18.py 36, size18audit.py and testsize18.py from this directory. The independent Cartesian product over the first four exponents gives the same 6,179 eligible prefixes. The synthetic checks choose artificial a,b satisfying the terminal equation and require the solver to flag them. They cover 21 direct products, four linear prime pairs, three cases with only the last exponent one and 16 with the last exponent at least two. They test the solver logic and do not assert that b=σ(a) for these artificial inputs.

The [full run](size18.log) completed with no hits. It covered 826,037 five-prime prefixes, enumerated 15,405 possible products and 977,874 candidate sums, and tested 26,717,062 penultimate prime choices for the repeated-power case. This supersedes the earlier run using the [recovered frontier](sevencont.md) within this size range. The standalone exclusion for these four smallest primes is independent of that frontier.
