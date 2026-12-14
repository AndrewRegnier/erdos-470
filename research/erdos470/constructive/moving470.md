# Simultaneous escape from every divisor gcd test and growing excess moduli

**Ordinary analytic proof for review.** This is a limitation of proposed nonexistence arguments for Erdős 470(i). It does not construct an odd weird number. The finite certificate below has a separate integer-only verifier.

Fix any positive integers C and A and any lower bound B. For every sufficiently large **even** r there exists an odd squarefree primitive abundant N with r prime factors, least prime 3 and all other primes above B. Write E=σ(N)−2N. Then

* For **every** divisor m>1 of N, gcd(2m,σ(m))=2.
* E>2 and E/N tends to zero. The target 2 is missing from the divisor subset sums of every such odd N.
* Let U be the product of the first floor(log r) primes of N, using natural logs. Then

      E ≡ 2  mod (6C)^(Ar) σ(U)^floor(√r).

* At each prime dividing 6C, σ(N) and 2(N+1) have identical valuations. In fact v₂(σ(N))=r+1, v₃(σ(N))=0, and vₗ(σ(N))=r−2 for every prime l≥5 dividing C.

Thus even full valuation matching at arbitrarily many specified primes, exponential precision in the actual rank, and a growing actual prefix modulus can coexist with failure of the gcd-growth strategy on the entire divisor lattice. The rank threshold depends on C,A,B. This does not treat an arbitrary modulus depending on the last primes or exact equality.

### Analytic inputs

Use the prime number theorem in a fixed reduced residue class, including on intervals of length comparable to Y^(9/10) near Y (the classical short-interval PNT for fixed progressions, well inside the exponent range above 7/12). Also use Siegel–Walfisz on intervals of length comparable to Y for moduli ≤(log Y)^D with fixed D, and the interval Brun–Titchmarsh upper bound 2H/(φ(d) log(H/d)) for length H>d in one reduced class modulo d. These are external analytic inputs. The thinning argument uses the elementary exponential moment bound for independent Bernoulli variables.

### Preparing a squarefree prefix with room for further choices

Use the fixed progression modulo W=12 times the product of l² over primes l≥5 dividing C. Require p≡1 mod 12 and p≡l−1 mod l² for each such l. Start with 3. All new primes exceed max(B, C, 1000). Never allow an earlier prime to divide a later prime plus one. The reverse divisibility is impossible by oddness and ordering. Write M for the current product, S=σ(M). While deficient,

    ∏_{p|M, p>3}(1+1/p) < 3/2,
    ∑_{p|M, p>3} 1/(p−1) < 0.41.

Indeed log(1+1/p)≥1/(p+1). At no step is there equality S=2M since gcd(M,S)=1 and M>1.

We first obtain a deficient M with threshold P=S/(2M−S) at least as large as an unused prime exceeding all its factors. We need a little extra uniformity to ensure that the next steps really are possible, even though the prefix may contain many primes of comparable size.

Take successive blocks [X,X²), X integral, as large as needed each time, with all earlier primes <X^.01. Exclude the class −1 at every earlier prime other than 3. With the prior primes held fixed, the limiting reciprocal mass by the PNT and partial summation is

    log(2)/φ(W) times ∏_{old p>3}(1−1/(p−1)) ≥ 0.59 log(2)/φ(W).

Here and below X may be chosen beyond any threshold depending on the previous finite block history. Connect two primes in this block if the smaller divides the larger plus one. Each prime has at most one earlier neighbor, since their product would be ≥X² whereas the odd part of the successor is smaller. Greedy two-coloring gives an independent class with at least half the reciprocal mass.

**Thinning lemma.** There is a subset of that class with at least 1/20000 of its mass such that on every interval [Y+Y^.90,Y+2Y^.90], X≤Y≤X^200, at most 1/20 of the primes in the W progression are lost to divisibility of their successor by a selected prime.

To see this, keep each member independently with probability 1/10000. The reciprocal mass has variance at most X^(-1) times its original mass, so the mass condition holds with probability tending to one. For each interval round the endpoints to integers. There are only polynomially many possible integer intervals in X. Write J for its number of progression primes and c_p for the fraction of them with successor divisible by block member p. The fixed-progression short-interval PNT gives J asymptotic to Y^.90/(φ(W) log Y), uniformly as X grows. Thus

    max c_p ≤ (Y^.90/X+2)/J = O_W(log X / X^.90),
    ∑ c_p ≤ 201,

since a successor is ≤3X^200. If b=max c_p>0 and ξ_p is the retention indicator, the exponential moment of ∑ c_p ξ_p/b is at most exp((exp(1)−1)·201/(10000 b)), by convexity on [0,1]. The probability of exceeding 1/(20b) is therefore at most exp(−0.015/b). A union bound over all the intervals proves simultaneous existence. The case b=0 is immediate.

Append the thinned subset in increasing order until the next prime would cross. This must occur in finitely many blocks since each complete block contributes uniformly positive reciprocal mass and log(1+1/p)≥1/(p+1). Stop **before** the crossing prime. It is ≤P and ≥X for the last block. Every previous prime is smaller than P. Retain the thinning guarantee for that block.

### Growing the threshold

At each step choose a new progression prime p in [P+P^.90,P+2P^.90] avoiding all forbidden successors. This preserves deficiency and changes the threshold to

    P' = P(p+1)/(p−P)  ≍  P^1.10.

In particular P'>p for sufficiently large starting X. After i steps log P grows between two fixed positive multiples of 1.10^i. To verify availability, put Y=P. For earlier primes l≤Y^.01 other than 3, apply Brun–Titchmarsh with modulus Wl on this interval. Relative to the progression count their total cost is at most

    (2/.89 + o(1)) · 0.41 < 0.922.

All blocks before the last have already been covered by this estimate. The last block costs at most another 0.05 by thinning when Y≤X^200, and otherwise all its primes are ≤Y^.01. Of the primes added during geometric growth only O(log log Y) can be larger than Y^.01. Even counting all integers, these cost O((Y^.89+1) log log Y), a negligible fraction. The estimates are uniform from a sufficiently large first X. The sequence can therefore continue indefinitely. Fix one such infinite sequence before varying r.

### Closing with a moving congruence

Stop with k=r−2 primes after 3, so k is even. Set

    J = (6C)^((A+2)r) σ(U)^floor(√r),    H=S/2.

The product U exists inside M for large r. After the fixed preparation phase, the log of σ(U) is O(1.10^floor(log r))=O(r^0.096). Hence log J=O(r) and J≤(log P)^D for a fixed D. This is where rapid growth of the threshold matters.

Choose a final prime x in [.90P,.95P] with

    x ≡ (H−1)/(M−H)  mod J.

At every prime of J except 3, H vanishes modulo that prime and M is a unit, by the progression, σ(U)|S, gcd(M,S)=1 and the factor 4 from 3. At 3 we have M≡0, H≡2, so x≡1. Thus division is legitimate and the class is reduced. At 4, H≡0 and M≡3, giving x≡1. At each l≥5 dividing C, M≡3 because k is even, hence x≡−1/3 and l does not divide x+1.

Siegel–Walfisz supplies the progression count asymptotic to .05P/(φ(J) log P). No earlier prime other than 3 divides J. For those ≤P^.01 other than 3, Brun–Titchmarsh with modulus Jl costs at most (2/.99+o(1))·0.41 of the progression count. For large r all initial blocks are below P^.01. The O(log log P) remaining large primes cost O((P^.99+1) log log P) integers, negligible even with the polylogarithmic modulus. Thus x can avoid all forbidden classes. It exceeds the preceding prime by threshold growth.

Now N=Mx and E=S−(2M−S)x lies between .05S and .10S. The congruence gives 2J dividing E−2. In particular the advertised valuations follow by the progression and the extra precision in J. The index of M is below two, and deleting any smaller prime decreases the index by more than deleting x. Hence every proper divisor is deficient. Squarefreeness implies σ(m)|σ(N) for every m|N. The forbidden-successor condition gives gcd(N,σ(N))=1, proving the simultaneous gcd claim.

**Parity check.** For an odd number every proper divisor is odd and only one can be 1, so 2 is missing. Both 70 and 6071999710 have 2 as a proper divisor and gcd(2N,σ(N)) equal to 4 and 28 respectively. This argument concerns escaping necessary tests for the odd missing target. It does not claim nonexistence of weird numbers of either parity.

### Finite control and limits

[Generator](moving470.py), [explicit factors](moving470.json), [independent verifier](verifyMoving470.py). The control illustrates the mechanism with a different prime progression for efficient primality certificates. It makes no claim to realize the full asymptotic precision for every prime in C. Its 74 primes give 7,889 bits, a 5,219-bit positive excess, E/N<2^−2669 and E≡2 modulo a 925-bit integer divisible by 10^74 and by σ of the first 56 primes. The exact valuations of E−2 at 2,3,5 are 358,1,114. The corresponding valuations of σ(N) and 2(N+1) are both 160,0,21.

The standalone verifier needs only Python. For large proposed primes p it proves the order modulo every prime divisor contains the full 3-part of p−1, larger than √p. This rules out a composite p. Run `python3 -B verifyMoving470.py` with assertions enabled. The generator additionally uses python-flint for preliminary screening.

**The finite control is pseudoperfect.** The proper divisors of its first five factors have total T=369253. Direct bitset computation gives coverage of [50,T−50], hence consecutive differences at most 50 by the two endpoints 0 and T. At each subsequent prime p with current product m, the verifier checks T−99≥50p and (p+1)T−99≥m. Appending p times the old proper divisors therefore joins the translates of the interval. Adding m then joins the remaining translate. The proper total becomes (p+1)T+m, with radius 50 retained. At the end E lies in this interval, so complementation gives a representation of N. This classification is for the explicit control only.

The most important remaining obstruction is the exact size of the final modulus. For a linear last prime, requiring E≡2 modulo **all** of S already forces E=2 when 0<E<S. The construction matches the divisor sum of a growing prefix but does not reach that scale.
