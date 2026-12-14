# A five-adic restriction on the near-dominant power

Suppose n=pm is odd, σ(n)=2n+2, p prime, p>m>1. Write
m=M q^(2k) with q prime, q∤M, k≥1 and 3q^(4k)≥2m.
Use (q+1)/2=d t² with d squarefree. Then

* k≡0 or 24 modulo 120. In particular k≡3 modulo 5 is impossible.
* If k≡0 modulo 120 then q≡1 or −1 modulo 5. If q≡−1,
  necessarily 5^10 divides q+1.
* If k≡24 modulo 120 then q≡1 modulo 5 and 5 divides M.
  Unless d is a quadratic nonresidue modulo 31, 5^10 divides M.
* The cases k=360 and k=384 are impossible. In particular **k≥480**
  and **n>10^34559** in this family.

This is a restriction on the stated dominant-prime construction only.
No such n is known. The argument is outside Lean.

## Reduction modulo five

By [oneprime](oneprime.md), [oddnew](oddnew.md) and
[excessfresh](excessfresh.md), q>10^9, q≡1 modulo 24, 24|k,
m is a square, p=2m−3 and

    2M=S+q,   S=1+q+⋯+q^(2k),   σ(M)=q^(2k)+q−1,
    G=(S+q)/(q+1)=1+q+q³+⋯+q^(2k−1)=d u².

Every prime of (k−1)(2k+1) is ±1 modulo 8. Thus k≢1,2 modulo 5.
In the remaining classes 0,3,4 the prime 5 divides respectively
k, 2k−1 or k+1. By the even-order test in oddnew, (d/5)=1.
Consequently both M and G are squares modulo 5.

Since q^(2k)≡1 modulo 5, if q≢1 then 2M≡1+q and p≡q−2.
The residue 2 makes p divisible by 5 and 3 makes M a nonsquare.
For q≡−1 we need G≡1−k square, forcing k≡0.
For q≡1 we have M≡G≡k+1 and p≡2k−1, ruling out k≡3.
Combining with 24|k proves the class restriction.

## A forced prime power

In the two cases with 5|M put e=v₅(M), positive even. For each
prime ℓ|e+1, W=(5^ℓ−1)/4 divides σ(M), hence divides 2m−1.
Every prime factor of W therefore sees 2 as a nonzero square and
is ±1 modulo 8. Now W≡1+6(ℓ−1)/2 modulo 8, so ℓ≡1 or 3 modulo 8.

If ℓ=3 then 31 divides q^(2k)+q−1. For k≡0 modulo 120 this
is impossible since 30|2k and q≠31. For k≡24 modulo 120 it
forces q≡28 modulo 31, the unique nonzero root of x^48+x−1
in that field. Thus d t²≡(q+1)/2≡−1 modulo 31, a nonsquare.
Outside that exception every ℓ is at least 11, proving e≥10.
When k≡0 and q≡−1 modulo 5, G≡1 modulo 5 so e=v₅(q+1).

There is also a uniform restriction on q in the k≡24 class.
Let F(x)=1+x+⋯+x^(2k)+x. Since F(1)=2(k+1) and
F′(1)=k(2k+1)+1≡2 modulo 5, the residue q≡1 has exactly one
lift to a root of F modulo each 5^j. Whenever the nonresidue
exception is absent, q therefore lies in just one class modulo
5^10. Moreover min(10,v₅(q−1))=min(10,v₅(k+1)) by subtracting
F(1), since (F(q)−F(1))/(q−1) is a unit at 5. The exception is
automatically absent when 31 divides k(k+1)(2k−1) by oddnew.

## Excluding k=384

Here k≡24 modulo 120. The earlier d>1 lower bound of 19224
forces d=1. If e<40, some prime ℓ|e+1 is in {3,11,17,19}.
For each row the listed prime r divides W. The last column gives
all nonzero roots of x^768+x−1 modulo r by exhaustive testing.

| ℓ | r | Roots |
|---:|---:|---|
| 3 | 31 | 28 |
| 11 | 12207031 | none |
| 17 | 409 | 148 |
| 19 | 6271 | none |

Each listed root makes 2(x+1) a nonsquare, contradicting d=1.
Therefore e≥40. Lifting S+q≡0 from q≡1 modulo 5 by testing
all five digits at every step gives just one residue modulo 5^40,

    5143632662383779125109667641 > 2^88.

But the [polynomial certificates](fiveadic/pade384.json) force
q<2^88. Here is the argument following [pade](pade.md). Each
pair A,B has integer coefficients, degrees at most 427 and 43,
and A≡B√G modulo x^428 with constant term 1 for the root.
For R=2^88 each satisfies

    |A|_R + 2^45 R^383 |B|_R < R^428,

where |·|_R sums absolute coefficients weighted by R to their
degree. Dividing by R^428 shows that the inequality persists
for larger R with 2^45 replaced by twice the square root of R.
For q≥2^88, u=√G(q)<2q^(383+1/2). The truncated formal root has
only powers of two in its denominators and equals ±u modulo q^428
by uniqueness up to sign of the square root of a unit at odd prime
powers. Thus one of A(q)±uB(q) vanishes modulo q^428 and has
absolute value below q^428, so it vanishes exactly. For each pair
q must divide the lowest nonzero coefficient of A²−GB². The odd
part of the gcd of those coefficients is 15, impossible.

## Completing the range below 480

The multiples of 24 below 480 with every prime factor of
(k−1)(2k+1) congruent to ±1 modulo 8 are exactly
24, 48, 120, 168, 264, 288, 360 and 384. All have d=1
if they arise, by [oddnew](oddnew.md). The first six were
excluded in [pade](pade.md). For 360 the same argument applies
with the [new pairs](fiveadic/low/pade360.json), k=360, L=484
and R=2^28. The checker verifies the same three conditions as
above with degrees at most 483 and 123, weight 2^15 R^359,
and odd gcd 5. This contradicts q>10^9. Together with the
separate 384 argument this proves k≥480. Since M>q^(2k)/2
we have n>m²>q^(8k)/4>10^(72k)/4, giving the claimed bound.

## Reproduction

Run python3 -B fiveadic.py from this directory. The [checker](fiveadic.py)
uses only standard-library integer arithmetic and the multiplication
routine from padecheck.py. It verifies all primes in the table by
trial division, tests their residue classes, lifts modulo 5^40,
and checks each lattice output from scratch. [Output](fiveadic.log).
The optional [generator](fiveadic/find.py) uses python-flint and
can be run with argument 384 in a scratch directory. The earlier
restrictions used at the start retain their own proof dependencies.

Run python3 -B fiveadic/low/check.py to check the eight candidate
indices by trial division and the seven lower-index polynomial
certificates, including 360. [Output](fiveadic/low/check.log).
The optional generator is padefind.py with argument 360 run in a
scratch directory. Both independent checkers require assertions on.
The checks concern these finite steps, without a formal verification
of the analytic or number-theoretic dependencies.
