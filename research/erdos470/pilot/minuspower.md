# A restriction on the deficiency-two construction

An odd m with σ(m)=2m−2 and m−2 prime gives an odd weird integer
N=m(m−2), since σ(N)=2(m−1)²=2N+2 and 2 is missing from the
distinct divisor sums. See [factor design](../factor_design.md).
Here are restrictions on m **without requiring m−2 prime**.

* If p^a exactly divides m, a≥2 and p^a>m/p^a, then p>10^10,
  p≡1 modulo 24 and 16 divides a+1. In particular m>10^300/2
  and the resulting N, if constructed, exceeds 10^599.
* Even without dominance, among m whose squarefree kernel is a
  prime p, the possible distinct p≤X number O(X/(log X)^(3/2)).
  In the dominant higher-power case this becomes O(X/(log X)^3).

The first assertion uses a finite modular computation with no
exponent bound. The second uses an ordinary sieve argument. Neither
settles existence. No Lean verification is claimed.

## Dominant powers

Put m=p^a u with p∤u and S=1+p+⋯+p^a. Multiplying S|2m−2 by p
shows S|2(u−p). Suppose a≥2 and p^a>u. The multiple cannot
vanish. It cannot be negative since 2(p−u)<S, and it is smaller
than 2S. Thus

    2u=S+2p,     σ(u)=p^a+2p−2.

The latter follows by substitution using (p−1)S=p^(a+1)−1.
Consequently a is odd, u is an odd square by parity of σ(u),
and 2u≡1 modulo p forces p≡±1 modulo 8. If p≡−1 then
p+1 divides S so u≡−1 modulo 4, impossible. Thus p≡1 modulo 8,
and S=2(u−p) is divisible by 16. Since p≡1 modulo 4,
v₂(S)=v₂(a+1) by splitting the even length repeatedly into
halves, each factor 1+p^j contributing one two. Modulo 3, p=3
would force u≡2, and p≡−1 would force S≡0 and u≡−1.
Hence p≡1 modulo 24. The size claim follows from u>p^a/2 and a≥15.

At a=1 and p>u instead, (p+1)(2u−σ(u))=2(u+1) gives p=2u+1
and σ(u)=2u−1. Thus u is an odd square and 3 divides u unless
p=3, giving m=3 and no prime neighbor. This linear case remains open.

## Exact checks of the square condition

Write a+1=16h, h positive. [minuscheck.cpp](minuscheck.cpp) visits
all 416,666,666 integers from 25 through 10^10 congruent to 1
modulo 24. For each odd tester prime r≤2003 or r≤5041 with
r−1 dividing 5040, put z=p mod r. For z not 0 or 1 use the test
only if z^5040=1. Then S=(z^(16h)−1)/(z−1) modulo r depends
only on h modulo 315. For z=1 use S=16h when r divides 315,
otherwise skip the test. For z=0 use S=1 for every positive h.
The 315-bit mask retains precisely the classes where (S+2z)/2
is square, including zero, at the applied testers. All computations
inside each mask use residues and products well within signed 32 bits.
The base loop and primality argument use 64 bits.

After intersection 14,205 integers retain a class. Trial division
leaves [three primes](minuscheck.rows). For each, [minuslift.py](minuslift.py)
restarts with every class modulo 45,045, using testers r≤313 with
r−1 dividing 16·45,045 and p not 0 or 1 modulo r. The recurrence
S(h+1)=p^16 S(h)+S(1) starts at S(0)=0. The replay verifies the
wrap and checks against an explicit set of twice-squares. No classes
remain, with last testers 157, 313 and 157 respectively.
[First pass](minuscheck.log) · [Lift](minuslift.log)

The [separate prime-first run](minuspower.cpp), adapted from
[oneprime.cpp](oneprime.cpp), also excluded all bases through 10^9.
It uses the period of the pair (S,p^(2k)) for k=(a+1)/2, starting
with 8|k, and expanding residue sets by successive multiples.
Its [stage counts](minuspower.log) show no survivors by period 2520.
The 10^10 proof does not depend on this smaller run.

    clang++ -std=c++17 -O3 minuscheck.cpp -o /tmp/470minuscheck
    /tmp/470minuscheck >minuscheck.rows 2>minuscheck.log
    python3 -B minuslift.py
    clang++ -std=c++17 -O3 minuspower.cpp -o /tmp/470minuspower
    /tmp/470minuspower 1000000000

## Counting possible kernel primes without dominance

Suppose m=p y² with p prime and a=v_p(m) odd. For every odd
r|σ(m) prime we have p y²≡1 modulo r, so p is a nonzero square
there. Fix any even D dividing a+1 and write D=2^v b with b odd.
For each even divisor j of D, any tester prime r≡1+j modulo 2j
forbids all φ(j) classes of exact order j for p. Such a class
would force r|S and p^((r−1)/2)=−1, a contradiction. These classes
are disjoint for different orders. Each progression has density
1/φ(2j)=1/(2φ(j)) among primes, hence contributes 1/2 to the
sieve dimension. Including the zero class for primality gives

    κ=1+v τ(b)/2,      count ≪_D X/(log X)^κ.

In detail, omit finitely many small testers so the forbidden count
ν(r) is less than r. Mertens' theorem in fixed arithmetic progressions
gives ∑_{r≤z}ν(r)/r=κ log log z+O_D(1). Apply the [Selberg weight
calculation](../split_tail_sieve.md) with z=X^(1/8). Its truncated
Euler product is ≫_D (log z)^κ by that sum and the boundedness of
ν, and its error O(z⁴+z) is negligible. This counts distinct bases,
regardless of how many exponents or cofactors they allow. Taking
D=2 always works, and D=16 works in the dominant higher-power
case. In particular the possible kernel primes have convergent
reciprocal sum. A general deficiency-two integer may have several
odd-exponent primes, so this last conclusion need not apply to it.
