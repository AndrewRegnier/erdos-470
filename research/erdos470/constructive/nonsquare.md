# Nine exclusions for rank seven

Assume the earlier reduction [through the square cases](squareclosure.md),
including its prerequisites. **An odd weird number with at most seven
distinct prime factors and divisible by 7 must start with 3,7,13,19 in
increasing prime order.** In the sector with second prime 5 the third
prime is now at most 29. There are no exponent or size cutoffs.
This is computer-assisted mathematics without a Lean certificate.

[The census and completed run counts](rankmap.csv) distinguish the
ten rows starting 3,5 from the ten starting 3,7 with E in {2,6}, plus
the separate E=18 row. All eight rows with third and fourth primes
(11,19), (11,23), (13,23), (17,19) at E=2 and 6 closed, as did
(3,5,31) at E=2. Every exclusion finished in both implementations.
The 12 remaining necessary conditions are

| Initial primes | Possible E = σ(N) − 2N |
|---|---|
|3,7,13,19|2,6,18|
|3,5,11|2,22|
|3,5,13 or 3,5,17 or 3,5,19|2|
|3,5,23 or 3,5,29|2,22|

## Search and checks

Use [the nonsquare argument](squareclosure.md) with the indicated target E.
In the 7 sector start with powers at least 9,7,p,r and allow all larger
exponents. In the 5 sector start with 9,25,31. The exponent on 5 is
even since otherwise 3 divides σ(N), impossible at E=2. Both sectors
use the earlier deficiency and support conclusions. For the nine closed
rows, every fresh prime exceeds E, so a fresh prime cannot divide the
product F of fixed local sums. For the census alone in the 5 sector at
E=22, fresh primes exceed 11 and therefore cannot divide 22 either.

With n the minimum product, gcd(2n,F) divides E. In particular at E=2
every local sum must be coprime to N. The extra test in [batch.cpp](batch.cpp)
and [fivebatch.cpp](fivebatch.cpp) uses all seven assigned primes.
Set j = min(10,v₂(F)). If j ≥ 3 then N ≡ −E/2 modulo 2^(j−1).
Starting with n modulo this modulus, close the residue set under
multiplication by p^step for every open exponent, retaining all prior
residues. This contains every possible N residue. The modulus is at
most 512 and there are at most 256 odd residues. This test rejected
407,800 boxes among 18,053,555 primary visits. A bounded modulus here
only weakens a necessary condition.

[auditbatch.cpp](auditbatch.cpp) and [fiveaudit.cpp](fiveaudit.cpp)
made 42,343,977 visits with different splitting thresholds, no stride
change, no extra residue test and no determinant shortcut. The replay
reuses the mathematical inequalities of the earlier replay6.cpp but
traverses the new inputs independently of the primary implementation.
All four programs use GMP. False positive primality answers can only add
branches. All claims require the final complete lines, verified by
[rankmap.py](rankmap.py).

## Cost and modular experiment

The census stops at pair enumeration and adds the entire integer width
before sieving. Spans count overlapping ranges with multiplicity. They
are specific to the splitting policy. For 3,7,13,19 they are about
2.225 trillion, 14.701 trillion and 21.014 trillion for E=2,6,18.
The largest span in the other sector is 1,079,433,638,458,809 at
3,5,17 and E=2. None of those counts is evidence for exclusion.

For E=18 [parityspan.py](parityspan.py) checks every five-prime box
at pair enumeration modulo 64,27,7,13,19. For each assigned prime the
state (power, geometric sum) evolves by (x,y) ↦ (px,y+px) modulo
the modulus. Walk each open stride until a state repeats, including
any preperiod. Multiply the sets componentwise. For the two unassigned
primes use all unit residues and lengths grouped as exponent one (L),
positive even (A), odd at least three (B). Those primes exceed 19.
The exponent class is included in detecting cycles. For each modulus
and class pair retain any match to the full equation. Different moduli
may use different witnesses, so this is only a necessary test.

[The output](parityspan.log) gives cumulative surviving span in order
LL, LA, LB, AA, AB, BB, union. At AA the span falls from
21,014,391,932,016 to 5,744,473,522,616 by modulus 64. At LL the
combined span is 18,970,385,378,599. **No whole pair interval falls
out across all classes.** A faster method must also handle mixed
parities or exploit the actual prime identities.

## Exact factorization at the widest E=18 prefix

Let M = 3⁹·7³·13⁶·19², S = σ(M), t = 1251247, m = M t^a,
s = σ(m), d = 2m−s. Write the final powers q^b and v^c with
t < q < v. For every a ≥ 1 the exponents b,c cannot both be even.
Indeed 64 divides S so N ≡ −9 ≡ 7 modulo 8. But M ≡ 5 and t ≡ 7
modulo 8, making M t^a either 5 or 3 modulo 8, unchanged by squares.

**Nor can b=c=1 at any a.** The key is a uniform upper bound on v
once the prime q is separated from the limiting index. Write
U = S t, V = M(t−1), G = 2V−U > 0. For a ≥ 3, the floor of 2m/d
is constant at 139119874886 by comparison at a=3 and at 2V/G.
The proper divisor mq is deficient, so q > 2m/d−1. Since the floor
is even, q ≥ Q = 139119874887. Telescoping and saturation imply

    q ≤ 1 + floor((2U−1)/G) = 278239749771,
    v ≤ floor((U(Q+1)−1)/(2VQ−U(Q+1))) = 12096306644545241845422.

The second bound uses the decreasing linear factor (q+1)/q and
the positive denominator. Put F=S(q+1)(v+1). Multiplying by t−1
gives t^a | F+18(t−1). The dividend is even and t is odd, so
2t^a ≤ F+18(t−1). For a≥2, t^a≥18t implies t^a ≤ F−18.
The latter difference is positive and below t^9,
so only a=1 through 8 need testing. The gcd condition rejects 2,5,8.
For each remaining a use

    (dq−s)(dv−s) = 2ms − 18d.

Both factors are positive and ordered. [jump18.py](jump18.py)
verifies the prime factorizations and tests all 672 divisors in total.
None gives the two required residues modulo d. See [jump18.log](jump18.log).
This eliminates the linear pair without scanning the interval. Higher
mixed powers and pairs of odd exponents with at least one repeated
power remain unresolved.

## Reproduction

Use the GMP tree, compiler and assertion settings in squareclosure.md,
and Python with python-flint. From this directory run

~~~sh
python3 maprows.py
python3 batch.py
python3 -c "from batch import build,run; names=['fivebatch','fiveaudit']; [build(n) for n in names]; [run((n,(31,0,2))) for n in names]"
python3 rankmap.py
python3 parityspan.py
python3 jump18.py
~~~

The logs live under maps/ with the fourth-prime field 0 denoting the
3,5 sector. The original checksums are in nonsquare.sha256. CPU times
may vary on replay.
