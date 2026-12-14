# The first return to deficiency h requires at least three factors with multiplicity

Use the core m and h from rank.md. This argument concerns a deficient prefix M=m u, gcd(m,u)=1 with 2M−σ(M)=h. The prefix result is independent of the interval arguments. Put

    a=2m/h=5148592760360956827901
    b=σ(m)/h=5148592760360953446400
    d=a−b=3381501.

Then a u − b σ(u)=1. Every prime p dividing u satisfies dp−b>0 by monotonicity of the divisor-sum index applied to mp. Hence p is at least the first odd integer above b/d, namely P=1522576146025377.

There must be at least two distinct primes in u. Indeed u=1 gives d>1. For u=p^j the normalized deficiencies obey F₀=d and Fᵢ₊₁=pFᵢ−b. Since Pd−b>d, they increase strictly.

If u=pq for distinct primes, rearrangement yields

    (dp−b)(dq−b)=ab+d
      =1259·1543·1460629·39870071·234314140859582403046747.

None of its 32 positive divisors is −b modulo d. The replay proves primality of the displayed factors by trial division or by finding an element of order exactly N−1 modulo N, recursively checking the prime factors of N−1. Thus u has at least three prime factors counted with multiplicity and M≥mP³>4·10^88.

## Consequences under the earlier layer arguments

For an odd weird multiple of m with at most 0.9h distinct fresh primes, second.md gives this prefix M, more than g=h/2 distinct fresh primes between M and B, and at least two more after B. Therefore at least g+5=2213198634604210070396 distinct fresh primes are required. This last statement holds also above the cap.

Under the cap the adjacent ratio s/P_last in second.md exceeds M−h>10^88, even for a single prime power group. Moreover E>.998B≥(.998M)^(g+2)>10^(88(g+2)). For a group with at least two distinct primes, relay.md further gives an adjacent ratio above 2(M−1)B/h²>B, hence above the same power of ten. All adjacency here is among the prime factors of the proposed integer.

Run python3 -B firstreturn.py from this directory. The replay verifies the numerical certificates. The ordinary proofs of the layer arguments and these deductions are not formalized in Lean.
