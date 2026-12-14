# Excess two: cofactor compatibility at 105

Suppose an odd integer N satisfies σ(N)=2N+2 and 105 divides N. Write

\[N=MK,\quad M=3\cdot5^b7^c,\quad (K,105)=1.\]

The checked 315 exclusion gives v₃(N)=1. Since gcd(N,σ(N))=1, the factor σ(5ᵇ) cannot be divisible by 3; hence b is even. The following restrictions hold for **all** such hypothetical N, with no bound on K, b, c, or the number of prime factors:

* K is not a square.
* If c is even, K≡1 (mod 4). In the subcase K≡1 (mod 8), exactly one prime divisor q of K has odd exponent e; it satisfies q≡1 (mod 4) and e≡1 (mod 4).
* If c is odd, K≡3 (mod 8), and
  \[N\equiv-1\pmod {2^{5+v_2(c+1)}}.\]
  In particular 64 divides N+1. Also, the number of primes q≡3 (mod 4) occurring to odd exponent in K is odd.

These exclude infinite families of cofactor square classes and congruence classes, but do not exclude every cofactor or settle existence.

## Proof

For odd x, σ(x) is odd exactly when x is a square. As b is even, σ(5ᵇ) is odd. If c is even, σ(7ᶜ) is odd too, so v₂(σ(M))=2. If K≡3 (mod 4), then M≡3 (mod 4), N≡1 (mod 4), and v₂(2N+2)=2. Thus σ(K) is odd, forcing K to be a square, contrary to K≡3 (mod 4). Hence K≡1 (mod 4). If K were a square, K≡1 (mod 8), and since M≡3 (mod 8), N≡3 (mod 8). Then v₂(2N+2)=3, so v₂(σ(K))=1, contradicting σ(K) odd. For K≡1 (mod 8) the same valuation is exactly one. For an odd prime q and odd e, the standard geometric-sum valuation is
\[v_2(σ(q^e))=v_2(q+1)+v_2(e+1)-1.\]
Even exponents contribute no factor of 2. Thus exactly one odd exponent occurs, and its valuation equals one, giving the stated congruences for q and e.

Now take c odd. The geometric-sum formula gives v₂(σ(7ᶜ))=2+v₂(c+1)≥3, so 32 divides σ(M). Consequently 16 divides N+1. Modulo 8, M≡5 and hence K≡3. An odd square is 1 modulo 8, proving K nonsquare. In the prime factorization of K, an odd number of primes q≡3 (mod 4) have odd exponent. Any one of their local divisor sums is divisible by 4, so 4 divides σ(K). Therefore
\[v_2(N+1)=v_2(σ(M))+v_2(σ(K))-1
\ge (4+v_2(c+1))+2-1=5+v_2(c+1).\]

## Full cofactor congruences and obstruction

Put S=σ(M) and L=S/2. Multiplicativity and gcd(N,σ(N))=1 give gcd(M,S)=1 and
\[MK\equiv-1\pmod L,\qquad Sσ(K)\equiv2\pmod M,\qquad (K,S)=1.\]
Thus K has a fixed residue modulo L, while its divisor sum has a fixed residue modulo M. Prime divisors of S cannot divide K. The local order test also gives 3∤(c+1), and 4∤(c+1) because 7 has order 4 modulo 5. These congruences are necessary, not sufficient: σ(K) must be the divisor sum of the *same* K, and the complete equality Sσ(K)=2(MK+1) must hold.

For the first even-c prefix in [excess.md](excess.md), (b,c)=(2,4), M=180075, S=347324, L=173662. The two constraints become K≡6797 (mod 173662) and σ(K)≡7048 (mod 180075), in addition to K≡1 (mod 4) and (K,105S)=1. No argument here controls all K satisfying these simultaneous conditions.

## Exact bounded check

Run `python3 research/erdos470/pilot/cofactor.py` from the workspace root. The script independently constructs σ(K) by a divisor sieve, enumerates b,c≤12 with deficient and coprime-sum prefixes, and checks odd K≤100000 coprime to 105. Of 822852 prefix/cofactor pairs, 761 satisfy the full equation modulo 4096, and all 761 satisfy the above square and 2-adic restrictions. None of these 761 also satisfy both cofactor congruences modulo L and M. This finite observation excludes only the stated box; it is not an unbounded proof. The machine-readable dashboard output is [cofactor.json](cofactor.json).
