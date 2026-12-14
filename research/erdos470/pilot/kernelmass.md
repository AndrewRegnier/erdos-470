# Summing the squarefree parts of potential odd weird numbers

Write an odd positive integer as N=Kz² with K squarefree, so K is the product of precisely the primes occurring to odd exponent. Write E=σ(N)−2N. In the main application E=2. Every odd solution of this equation would be weird since 2 is not a sum of distinct odd positive integers.

**Result.** The sum of 1/K over distinct composite squarefree parts of all odd solutions of E=2 converges. There is no bound on the number of primes or their exponents. More strongly the same holds for the following explicit superset. Fix A>0. Let q be the largest prime of K, and use every odd squarefree composite K satisfying

    (−K/r)=1 for each odd prime r>(log q)^A dividing ∏_{p|K}(p+1).

Parentheses denote the Legendre symbol. For X sufficiently large the sum over q≥X is

    ≪_A (log log X)^C / √(log X)

for some constant C. In particular this simultaneously covers **all** E=2d² for which the prime factors of d are at most (log q)^A, with no bound on their multiplicities. Indeed each p+1 divides σ(N) by odd exponent. At such a tester prime r one has Kz²≡−d² and hence −K≡(Kz/d)²≠0. This is a bound on squarefree parts, counting each once regardless of how many square cofactors are possible. It leaves open existence, and the case K prime. In that case the displayed condition by itself always holds.

## A one-variable upper sieve

We give the details to make uniformity in the number of variables explicit. Throughout the proof j is a large integer, variables at scale i are in [exp(i),exp(i+1)), and 1≤i≤j. Write W=log j. Constants in powers of W may increase from line to line. Take an even integer k nearest to 1000 W, and set Y_i=exp(i/(100k)). At odd primes r≤Y_i forbid at most two residue classes, possibly depending on other parameters. Write ν(r) for their number. The count of survivors in the scale-i interval, restricted to any one progression modulo D≤exp(i/10) coprime to the testers, is

    ≪ exp(i)/D · (exp(−∑ ν(r)/r) + j^(−20))                  (1)

when i≥100 W. Indeed apply even Bonferroni through k intersections. Each main term is the interval length divided by D times the product of the local densities. By Mertens the sum μ of the individual densities is ≤2 log j+O(1). Thus the absolute truncation tail is bounded by ∑_{b>k} μ^b/b! ≪ j^(−20). The CRT errors total at most Y_i^(2k)=exp(0.02i), since each squarefree product m of testers is ≤Y_i^k and specifies at most 2^ω(m)≤m residue classes. This is ≪exp(i)j^(−20)/D. We will also average over independent random forbidden classes. In that use one can average the finite Bonferroni expansion directly, replacing individual densities by their expectations. This gives (1) with expected densities by the same argument.

## First sieve the largest prime

Set q at scale j, K=Mq, M>1 squarefree. It suffices to impose the condition at r>Z=(j+1)^A. Drop M with ω(M)>W². Even ignoring the condition, the discarded reciprocal mass at this scale is at most

    O(2^(−W²)) ∏_{p<exp(j+1)}(1+2/p) ≪ 2^(−W²) j².

Here and below primes include all possible smaller factors and Mertens is applied to the Euler product. For any integer U write w(U) for the number of distinct primes r in (Z,Y_j] dividing U. Set T=∏_{p|M}(p+1). If any counted r|T divides M, no q works. Otherwise choose min(w(T),k) of these primes and let D be their product. The imposed symbols allow exactly (r−1)/2 residues of q at each. In particular D≤exp(j/100), and the fraction of allowed classes is at most 2^(−min(w(T),k)).

For all remaining odd primes r≤Y_j forbid q=0 modulo r. For r>Z also forbid q=−1 when χ(r)=(M/r)=−1, since then (−Mq/r)=−1. Here χ is the nonprincipal quadratic character of discriminant M or 4M, since M is odd squarefree and >1. These tests give

    ∑ ν(r)/r ≥ (3/2) log j − (1/2) log log(4M) − O_A(log W).

Indeed for u=Y_j the unrestricted sum of 1/r is log log u+O(1)=log j−O(log W). At α=1+1/log u, the Euler product gives

    ∑_{r≤u} χ(r)/r = log L(α,χ)+O(1) ≤ log log(4M)+O(1).

The comparison error is absolute by Chebyshev's estimate applied to ∑_{r≤u}(log r)/r and ∑_{r>u}r^(−α). The L bound follows from summing to the conductor trivially and using periodic cancellation and partial summation thereafter. The loss from omitting primes ≤Z, primes of D and zeros of χ in the nonresidue count is O_A(log W). For D and M this follows by splitting the primes at j³, using log(DM)=O(jW²) and Mertens below j³.

Sum (1) over the allowed progressions, divide by exp(j), and use 2^(−k)≪j^(−20). The reciprocal contribution of possible q for this M is

    ≪_A W^C j^(−3/2) √log(4M) · 2^(−w(T)) + O(j^(−19)).    (2)

For retained M with a local contradiction the same bound holds trivially. The additive error costs O(j^(−18)) after summing with weights 1/M.

## Averaging the successor factors

For 1≤i≤j, and any positive integer B≤exp(3(j+1)), we have

    ∑_{p at scale i} 1/p · 2^(−#{Z<r≤Y_j : r prime, r|p+1, r∤B})
        ≪_A W^C i^(−3/2).                                    (3)

Below 100 W this follows trivially by enlarging C. Otherwise keep only testers up to Y_i. Forbid zero for primality and independently forbid −1 with probability 1/2 at each r>Z not dividing B. The survival probability for a prime is the weight with this smaller tester set, at least its original weight. In (1) the sum of expected densities is at least (3/2)log i−O_A(log W), since log log Y_i=log i−log(100k) and the lost reciprocal sum from primes ≤Z and primes of B is O_A(log W) as before. This proves (3).

For M with at least three prime factors write its three largest as p>s>t of scales i≥h≥l. Write R=M/(pst). We can bound √log(4M) by O(W√i) before relaxing the cutoff on ω(M). Ignore the successor factors of R. Count primes in p+1 only if absent from (s+1)(t+1), those in s+1 only if absent from t+1, then all those in t+1. These three counts sum to at most w(T). Apply (3) successively to p,s,t in that order. The remaining reciprocal mass for R is at most ∏_{r<exp(l+1)}(1+1/r)≪l. Thus the sum of √log(4M) 2^(−w(T))/M costs at most

    W^C ∑_{i≤j} i^(−1) ∑_{h≤i} h^(−3/2) ∑_{l≤h} l^(−1/2) ≪ W^(C+2).

For exactly two factors omit the l sum altogether, with no R. For one factor use only the i sum. Combining with (2) and summing j≥floor(log X) proves the stated estimate.

## Other square classes and scope

For fixed positive squarefree b, replace E by 2bd². Use (−bK/r) in the condition, ignoring r|b, and replace χ by the character of the squarefree part of bM. Its conductor is at most 4bM. The proof works unchanged with constants depending on b **except when M=b**, the principal-character case. This also covers any fixed positive even excess after removing its square factor. For odd E an odd N is already square. None of these estimates supplies an emptiness test. For example the sum of reciprocals of a finite nonempty list would also converge.

This ordinary analytic argument uses the same splitting observation as [the fixed-kernel tail argument](../split_tail_sieve.md). Here K itself varies. No claim is made of a formal proof or of priority.

## Allowing the excess to vary

For any fixed δ∈(0,1/2) we may even let b vary over squarefree positive integers ≤(log q)^(1/2−δ). The reciprocal sum still converges if we exclude K=bq for the b used. On scale j there are O(j^(1/2−δ)) choices. All prime factors of b are below (j+1)^(A+1), so use this as Z. The character cost √log(4bM) is at most O(W√i) because M has largest scale i≥1 and ω(M)≤W². All other constants are uniform. Consequently the bound at scale j is O_A(W^C j^(−1−δ)). This gives convergence for the union, even without requiring a common square class. For E=2 this exception amounts exactly to K prime. For the varying-b union count K if at least one qualifying b differs from K/q.

For a finite check [kernelmass.py](kernelmass.py) compares the two parts of the sieve with the full residue test for all odd squarefree K up to 250,000, b in {1,3,5,7}, and lower tester cutoffs 2 and 13. It enumerates roots directly for K≤3000. In the b=1 test all 22,043 prime kernels passed. Of 79,274 composite kernels, 9,776 passed at cutoff 2 and 43,111 passed at cutoff 13. These tests do not address the asymptotic estimates or require the divisor-sum equation to hold. [Saved counts](kernelmass.log)

## A weighted consequence in terms of K itself

For the original b=1 composite family and any 0≤θ<1/2,

    ∑ (log K)^θ / K < ∞.

On the retained part log K≤(j+1)(1+W²), so the estimate at scale j still sums. On the discarded part use log K≤(j+1)(1+ω(M)) and (1+ω(M))^θ≤O(2^(ω(M)/2)). The previous exponential-moment bound still gains 2^(−W²/2). Thus the harmonic mass above K≥U is o((log U)^(−θ)), without assuming any lower bound on the largest prime in terms of K.
